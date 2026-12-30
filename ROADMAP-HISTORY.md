# Feuille de route

[English version](ROADMAP-HISTORY.en.md).

**Archive des plans datés, révisée le 30 décembre 2026.** Les titres, leur ordre et le texte des tâches sont conservés.
Les corrections de cochage et notes de remplacement renvoient au [registre de révision](docs/roadmap/TASK-REVIEW.md).
Utiliser la [feuille active](ROADMAP.md) pour choisir la suite. Un ancien arrêt reste un bilan daté.
L’[instantané avant R37](https://github.com/steveprudhomme/gnu-astrophotography-recycle/blob/20ea4b5efbbee9cd7d774d738d57fed5a196e51b/ROADMAP.md) reste accessible.


Les phases sont ordonnées par dépendances et critères de sortie, sans échéance inventée.

## R37 — réviser la feuille de route selon le guide de projet

Mandat du 30 décembre 2026 : organiser les deux feuilles de route, réconcilier les tâches réalisées et expliquer les prochaines étapes.
Références consultées : guide privé du mainteneur « Démarrer un projet libre », éditions FR/EN, et son PDF français sur Google Drive.
Appliquer objectif, livrable, critère de réussite, étapes, responsable et niveau de preuve par jalon.
Le guide fournit des modèles à adapter ; son exemple de formulaire LaTeX ne remplace pas la chaîne DITA du manuel logiciel.
Cette mission est documentaire : aucun FITS, USB, D:, nouveau calcul scientifique, requête astronomique ou changement de seuil.

- [x] R37-01 — Coordinateur : publier ce plan avant la réorganisation ; conserver les deux états de départ et les références privées consultées.
- [x] R37-02 — Coordinateur : remplacer le long journal par une vue opérationnelle, objectifs, blocage T1, jalons dépendants et critères vérifiables.
- [x] R37-03 — Agents moteur/vérification : rapprocher les 69 cases historiquement ouvertes des bilans, sources et livraisons ; séparer réalisé, partiel, bloqué, remplacé, à faire et à vérifier.
- [x] R37-04 — Coordinateur : archiver les plans dans `ROADMAP-HISTORY.md` et `ROADMAP-HISTORY.en.md`, en conservant titres, ordre, textes et liens ; seules corrections de cochage documentées, liens de langue et note d’archive sont admis.
- [x] R37-05 — Agent documentaire : `docs/REVISION-ROADMAP.md`, miroir EN, chapitre 106 et schéma `docs/images/roadmap-prochaines-etapes.svg` ; coordinateur pour registre des décisions FR/EN sous `docs/roadmap/`.
- [x] R37-06 — Coordinateur : maintenir les anciennes ancres depuis la vue active, contrôler les liens et la parité, publier SemVer alpha.41 / 0.17.0a41, Markdown et GitHub à jour.

Règle de cochage : une tâche livrée avec un refus documenté peut être réalisée ; une qualification scientifique refusée ne devient pas réussie.
Une tâche remplacée quitte le travail actif, avec son lien de remplacement, sans être présentée comme réalisée sous son ancien contrat.
Le registre doit justifier chaque correction par une preuve publique ou indiquer la limite de la preuve privée, sans publier d’observations.
Ne pas annoncer une nouvelle validation de chaque coche ancienne : distinguer la preuve documentaire retrouvée d’un essai rejoué.
Aucun pourcentage global d’avancement tiré des cases hétérogènes.
Conserver le périmètre initial : inventaire, recalage/astrométrie, mobiles, galerie/identification, photométrie/variables et exports scientifiques à qualifier.
Priorité suivante : proposer un contrat distinct de recalage sur champ peu étoilé, puis démontrer la récupération de la comète avant séance complète et fouille générale.
Ces futurs jalons restent proposés, non exécutés ni autorisés par la présente révision ; ne pas inventer leurs commandes ou leur réussite.
La documentation bilingue, l’accessibilité, la gouvernance et la distribution restent suivies sans conformité globale inventée.
Préserver le préfixe des 105 chapitres du tutoriel, les données, les preuves et les sources scientifiques ; seule la métadonnée de version peut évoluer.
Fin : feuilles courantes lisibles, historique accessible, registre complet des 69 cases, aucune tâche perdue, liens résolus et prochaines étapes expliquées.
Publier par PR et vérifier le distant et les copies locales ; aucun tag/release, aucun guide Drive redistribué ou modifié.

## T1-S2D-36 — clore les deux refus puis essayer la comète locale

Mandat du 30 décembre 2026 : clore le diagnostic puis tester la comète sur les copies FITS locales, sans USB, seuils inchangés.
Publier ce plan avant code et les sources avant les calculs sélectionnés. Une livraison comporte les deux volets, pas une nouvelle série ouverte de diagnostics.
Préserver tous les moteurs, paramètres, seuils, scores, candidats et anciens essais, dont les arrêts S32–S34 et les preuves S35.

### A. Clôture arithmétique, sans nouvel ajustement

Depuis le rapport original et les preuves S35 épinglés, suivre les quatre cas exacts : deux refus et deux témoins admis.
Vérifier dimensions, valeurs finies, identité du bloc centre avec le bloc de la covariance complète et symétrie enregistrée.
Retrouver seulement le scalaire d’erreur depuis le bloc centre déjà enregistré, avec la formule analytique de la plus grande valeur propre 2×2.
Utiliser le triangle inférieur comme la routine historique, sans symétrisation ou correction silencieuse.
Tolérances comptables fixées avant calcul : relative `1e-10`, absolue `1e-12` ; elles ne changent aucun seuil scientifique.
Comparer à l’erreur enregistrée et à la règle historique explicitement sourcée `error > .5` ; conserver chaque décision originale.
Lire le code historique comme texte/AST : ordre des neuf colonnes, unités natives et normalisation restent des descriptions statiques.
Aucun nouveau Jacobien, SVD, inversion, covariance, profil ou fit ; aucun calcul original rejoué.
Clore par une fiche « établi / cohérent / non retrouvé / non démontré ». Une cohérence comptable ne valide ni covariance, optimum ou cause physique.
Options réellement utilisées et diagnostics d’arrêt non enregistrés restent inconnus ; aucune réadmission.

### B. Essai exploratoire automatique borné, sur huit copies déjà choisies

Reprendre les huit époques T1-S1 fixées avant leurs images : indices 0,19,39,58,78,97,117,136 du manifeste historique C:.
Ces huit copies diffèrent des huit poses CP28 ; ne pas substituer les dates de l’ancien cache Horizons. Aucun catalogue ou réseau astronomique.
Sceller chemins locaux, SHA, identifiants et heures déclarées depuis les seuls JSON existants avant nouveaux pixels. Aucun autre FITS ni parcours d’archives.
Autoriser une lecture native de chaque pose sélectionnée, contrôles d’intégrité avant/après, et sorties nouvelles uniquement dans `local/`.
Utiliser `gar.archive_processing.process_window_exploratory` existant, sans modifier son code ou ses constantes : profils point et diffus, traînées conservées, shift-and-stack désactivé.
Ce mode conserve les critères stricts de recalage et permet sa branche faible déjà existante. Ne pas présenter cette branche comme un contrôle strict réussi.
Les sept refus stricts T1-S1 sont déjà documentés ; le nouvel essai ne les remplace pas et ne réadmet pas les anciens profils PRF.
Fixer tous les paramètres avant l’essai ; aucune baisse de seuil, nouveau profil, injection réelle, essai de variantes ou choix du meilleur résultat.
Ne fournir au moteur ni nom, position attendue, région, éphéméride ou en-tête de cible ; seulement pixels, identifiants et secondes déclarées.
Sauvegarder les propositions non guidées avant rapprochement. Le jeu déjà vu reste exploratoire, pas une validation aveugle.
La région historique de la première pose (plan S2A, rayon natif 160) sert seulement à une comparaison après recherche.
Pour un trajet couvrant la première pose, comparer son centre natif à cette région. Pour un autre trajet, toute extrapolation au temps initial est prédite, pas mesurée.
Lister distances, recouvrements et ambiguïtés sans réduire ce rayon après résultat ; une compatibilité de région ne confirme aucune identité ou récupération naturelle qualifiée.
Ne pas inventer huit vérités de position indépendantes depuis cette seule région ; aucune vitesse angulaire, UTC, astrométrie ou précision physique qualifiée.
Produire une planche et un GIF bruts pour les huit époques, et les vues recalées seulement lorsque le modèle existant l’autorise, avec son statut strict/faible.
Affichage fixé : percentiles 5 et 99.5 par pose pour la lisibilité, cadence artificielle 700 ms ; ces rendus ne modifient pas les pixels fournis au moteur.
Conserver candidats hors région, faux positifs possibles, profils indisponibles et tous les plafonds ; indisponible ne devient jamais zéro détection.
Un refus de recalage reste un résultat : montrer les vues brutes et sa raison, sans forcer un mouvement ni réajuster les seuils.

### Attribution et fin

- [x] TS2D36-01 — Coordinateur : plan publié, manifestes et empreintes historiques scellés avant pixels.
- [x] TS2D36-02 — Agent moteur : nouveaux `examples/close_stellar_diagnosis.py` et `examples/run_local_comet_trial.py`, schémas distincts, CLI FR/EN et GPL.
- [x] TS2D36-03 — Agent vérification : `tests/test_close_stellar_diagnosis.py`, `tests/test_local_comet_trial.py`, jeux fictifs et revues internes séparées.
- [x] TS2D36-04 — Agent documentaire : guides `CLORE-DIAGNOSTIC-ESSAYER-COMETE.md` FR/EN, chapitre 105 et schéma décrit.
- [x] TS2D36-05 — Coordinateur : alpha.40 / 0.17.0a40, sources publiées, tests propres, clôture réelle puis essai réel sous surveillance.
- [x] TS2D36-06 — Coordinateur : bilan fini, médias privés accessibles, MD bilingues, PR, GitHub et copies locales vérifiés.

Les recettes doivent fournir une fabrique fictive séparée, une clôture vérifiable et un essai complet, avec réponses de mouvement séparées du moteur.
Vérifier sur du fictif : arithmétique et unités, matrices incohérentes, seuil historique inchangé, refus conservés, intégrité/chemins, lecture seule, aucune fuite de région au moteur, sorties partielles et vues des refus.
Les contrôles figés distinguent récupération proposée, compatibilité avec une région et qualification scientifique. Aucun nouveau candidat garanti.
Fin : fiche de clôture, rapport de l’essai, planche/GIF ou refus expliqué et preuves de ressources/intégrité ; aucun nouvel ajustement après résultat.
Préserver les 104 chapitres existants. Documentation FR/EN accessible, illustrations publiques entièrement fictives, nouveaux détails réels privés.
Budget par lancement : 600 s, pic <4 Gio, RAM libre >1 Gio, disque C: >3 Gio plus provision 512 Mio ; estimation des huit plans float64 <=256 Mio avant pixels.
C: uniquement, huit copies nommées en lecture seule ; aucun USB, D:, autre FITS, réseau d’analyse ou publication de nouvelle donnée réelle.
Aucun tag/release. Contrôler le quota entre étapes et arrêt sûr à 50 % restant, sans consommation artificielle.

**Bilan S36, 30 décembre 2026 :** sources publiées à `ccb0b3a` ; 55 tests propres et parcours fictifs réussis. Le diagnostic comptable est clos, avec refus originaux et inconnues scientifiques conservés. L’essai réel de huit poses termine sous garde, mais les recherches ponctuelle et diffuse restent indisponibles faute de contrôle du recalage. Les médias bruts privés gardent toutes les époques ; cet essai ne mesure pas l’aptitude de ces profils à retrouver la comète. Aucune récupération naturelle qualifiée. Le chapitre illustré 105 préserve les 104 chapitres précédents. Entrées, moteurs historiques et seuils inchangés ; aucune relance ou adaptation après résultat.

## T1-S2D-35 — lire un document historique à la fois

Mandat du 30 décembre 2026 : récupération moins gourmande en mémoire, sans nouveaux ajustements, FITS ou USB.
Le journal garde trois associations plausibles de satellites connus et une trace faible non identifiée ; aucune découverte supplémentaire établie.
Préserver S32, S33 et S34, leurs sources, tests, erreurs et arrêt mémoire.
Publier le plan avant code et les sources avant toute lecture sélectionnée.
Ajouter un lecteur v4 distinct, schéma `gar-original-fit-evidence-recovery-v4-1`, mêmes arguments et sélections S24/index S32.
Remplacer la file de documents complets par une file de descriptions compactes des liens déclarés.
Examiner un enfant à la fois, extraire ses liens et déclarations de sources, puis libérer son corps JSON.
Libérer les rapports initiaux après extraction des quatre cas et de leurs descriptions compactes.
Calculer les SHA en blocs ; lire le JSON sans conserver une copie brute supplémentaire, puis recontrôler son empreinte.
Le parseur standard conserve un document entier : la mémoire dépend encore du plus grand document, pas seulement d’un petit bloc.
Ne pas promettre une mémoire constante pour un JSON individuel arbitraire.
Préserver clés répétées refusées, nombres non finis refusés, types natifs, SHA, chemins autorisés et contrôle final.
Conserver sélection exacte, clé de mesure distincte de recette, ambiguïtés refusées, preuve par champ et AST des règles sans exécution.
Conserver l’ordre des liens et déclarations lorsque possible ; toute différence de représentation doit être explicitée, pas confondue avec un résultat scientifique.
Tester l’équivalence complète sur des données fictives avec v3, hors schéma et SHA du lecteur.
Mesurer une arborescence fictive ramifiée identique avec tracemalloc : cible de pic v4 au plus 65 % du pic v3.
Ce test compare des allocations Python, pas la mémoire globale de Windows ; mesurer séparément le vrai processus sélectionné.
Tester les cycles, liens dupliqués, liens hors périmètre, SHA contradictoires, fichiers manquants et modification pendant lecture.
Le coordinateur conserve la garde mémoire, les budgets et une distinction claire entre interruption de ressources et échec du lecteur.
Les journaux peuvent être incomplets si le processus est tué ; ne pas inventer leur reçu final.
Lire fictif, obtenir une revue interne séparée, puis lire le réel une seule fois après vérification des ressources.
Arrêter au premier incident de ce parcours ; aucune correction ou reprise de v4 après sélection.

- [x] TS2D35-01 — Coordinateur : plan publié, empreintes historiques et journal inchangés.
- [x] TS2D35-02 — Agent moteur : `examples/recover_original_fit_evidence_v4.py`, commentaires/docstrings utiles FR/EN et GPL.
- [x] TS2D35-03 — Agent vérification : `tests/test_original_fit_evidence_v4.py`, équivalence, allocation Python et revue privée.
- [x] TS2D35-04 — Agent documentaire : guides `LECTURE-MEMOIRE-T1.md` FR/EN, chapitre 104 et schéma décrit.
- [x] TS2D35-05 — Coordinateur : alpha.39 / 0.17.0a39, source publiée, copie propre, budgets et lectures surveillées.
- [x] TS2D35-06 — Coordinateur : bilan scientifique prudent, MD FR/EN, GitHub et copies locales vérifiés.

Préserver les 103 chapitres précédents. Budget par lecture : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
Une mémoire initialement insuffisante bloque le lancement ; une réserve respectée au départ ne garantit pas toute l’exécution.
C: uniquement ; JSON et instantanés explicitement déclarés en lecture seule, sans parcours d’archives, FITS, chemins d’image, USB, D: ou réseau d’analyse.
Aucun moteur historique exécuté, modèle, fit, gradient, Hessienne, inversion, covariance, seuil, score ou candidat nouveau.
Un lecteur ancien peut servir d’oracle uniquement sur de petites données fictives ; aucun calcul scientifique ancien n’est lancé.
Nouveaux détails réels privés ; exemples publics fictifs et statut réel général seulement.
Une règle statique ne prouve pas les options réellement utilisées ; les lacunes et refus restent conservés.
Règles de rédaction FR/EN maintenues ; aucun tag/release. Arrêt sûr à 50 % restant, sans consommation artificielle.

**Bilan S35, 30 décembre 2026 :** sources publiées à `5f205c6` ; 88 tests propres réussis. Récupération fictive et cible d’allocations respectées : 29,64 % du pic Python de v3, sous 65 %. La récupération JSON réelle termine avec reçus finaux des gardes et revues internes séparées ; nouveaux détails réels privés. Les lacunes d’exécution et refus historiques restent inchangés. Aucun nouveau candidat ou validation scientifique. Le chapitre illustré 104 préserve les 103 chapitres précédents. Le parseur conserve encore un document entier ; aucune mémoire constante garantie.

## T1-S2D-34 — distinguer clé de mesure et identifiant de recette

Suite du mandat de récupération, sans calcul scientifique supplémentaire.
Préserver S32, S33, leurs sources, tests, erreurs et résultats.
Publier ce plan avant code, puis les sources avant toute lecture sélectionnée.
La clé de `profiles` désigne la mesure ; `profile_id` désigne la recette, pas cette clé.
Sélectionner toujours exactement époque, clé déclarée, groupe et cas `primary`.
Ne pas utiliser `profile_id` pour choisir une mesure, ni l’inférer depuis ses valeurs.
Un identifiant de recette présent doit être une chaîne non vide ; conserver ses octets dans le rapport original épinglé.
Ne pas inventer de valeur si ce champ est absent ; séparer cette métadonnée de l’identité du cas.
Conserver les refus des schémas croisés, SHA invalides, ambiguïtés et extraits différents.
Ajouter un lecteur v3 distinct, schéma `gar-original-fit-evidence-recovery-v3-1`.
Aucun autre changement aux preuves, liens JSON ou analyse statique des règles.
Les instantanés et index S32 restent inchangés ; mêmes protocoles S24 et sélections.
Tester une recette commune à plusieurs mesures, ses formes présente/absente, les types invalides et toutes les ambiguïtés.
Comparer l’AST des fonctions de preuves et règles à S33 ; revue des seuls changements d’identité.
46 tests S33 et leurs résultats restent historiques ; les nouveaux tests ont leurs propres preuves.
Lire d’abord le fictif, revue indépendante, puis le réel. Arrêt au premier incident sans patch ou reprise de v3.

- [x] TS2D34-01 — Coordinateur : plan publié et empreintes préservées.
- [x] TS2D34-02 — Agent moteur : `examples/recover_original_fit_evidence_v3.py`, GPL et commentaires FR/EN.
- [x] TS2D34-03 — Agent vérification : `tests/test_original_fit_evidence_v3.py`, preuves et revue indépendante privée.
- [x] TS2D34-04 — Agent documentaire : guides `IDENTIFIANTS-HISTORIQUES-T1.md` FR/EN, chapitre 103 et schéma décrit.
- [x] TS2D34-05 — Coordinateur : alpha.38 / 0.17.0a38, source publiée, tests propres et lectures surveillées.
- [x] TS2D34-06 — Coordinateur : bilan, MD bilingues, GitHub et copies locales vérifiés.

Préserver les 102 chapitres antérieurs. Budget par lecture : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
C: uniquement, fichiers explicitement liés en lecture seule ; aucun FITS ou chemin d’image, USB, D: ou réseau d’analyse.
Aucun ancien moteur exécuté, nouveau modèle, ajustement, gradient, Hessienne, matrice, covariance, seuil ou score.
Nouveaux détails réels privés ; exemples publics fictifs et statut réel général uniquement.
Règles statiques distinctes des preuves d’exécution ; aucune réadmission, découverte ou validité scientifique déduite.
Normes documentaires FR/EN maintenues ; aucun tag/release. Arrêt sûr à 50 % restant, sans consommation artificielle.

**Bilan S34, 30 décembre 2026 :** source publiée à `b90c5cd` ; 63 tests propres et récupération fictive réussis. La garde de mémoire libre inchangée interrompt la lecture réelle avant rapport. Interruption conservée sans relance ; aucune récupération réelle complète ou validation scientifique. Le chapitre illustré 103 préserve les 102 chapitres précédents.

## T1-S2D-33 — compatibilité des deux historiques natifs

Continuation du mandat du 30 décembre 2026, sans nouveau fit ou accès image.
Préserver le lecteur S32, ses tests, son erreur et son arrêt publié PR 78.
Publier le contrat avant code et les nouvelles sources avant lecture sélectionnée.
Ajouter `examples/recover_original_fit_evidence_v2.py` et `tests/test_original_fit_evidence_v2.py` uniquement.
Le préparateur d’index S32 et les instantanés exacts restent inchangés.
Reconnaître strictement synthetic avec gar-accepted-witness-synthetic-receipt-1 et private_local_copy avec gar-stellar-parity-fits-measurement-1.
Refuser tout couple croisé ou schéma inconnu ; conserver les contrôles de complétude, SHA, identité et égalité des extraits.
Le reçu synthétique reste un exercice fictif, jamais une preuve d’exécution historique réelle.
Conserver l’extraction statique des règles et les trois catégories S32, sans nouveau seuil, cause, gradient ou validité scientifique.
Les défauts et appels identifiés statiquement ne deviennent pas une preuve des options utilisées à l’exécution.
Schéma de sortie distinct gar-original-fit-evidence-recovery-v2-1 ; mêmes arguments, recovery.json et report.md.
Tester les deux structures natives, les combinaisons croisées et le refus S32 conservé avant gel.
Vérifier par AST que sélection des cas, preuves originales et extraction des règles gardent leur logique.
Lire les mêmes protocoles et index figés, fictif puis réel ; arrêt au premier incident de ce nouveau parcours, sans retouche après sélection.

- [x] TS2D33-01 — Coordinateur : plan publié et empreintes des originaux préservées.
- [x] TS2D33-02 — Agent scientifique : seul nouveau lecteur compatible, GPL et commentaires FR/EN.
- [x] TS2D33-03 — Agent vérification : nouveaux tests natifs, contrôles AST et revues JSON indépendantes.
- [x] TS2D33-04 — Agent documentaire : guide HISTORIQUES-NATIFS-T1 FR/EN, chapitre 102 et schéma décrit.
- [x] TS2D33-05 — Coordinateur : SemVer alpha.37 / 0.17.0a37, source publiée, tests propres et lectures surveillées.
- [x] TS2D33-06 — Coordinateur : bilans, audits, tutoriel illustré FR/EN et GitHub vérifiés.

Préserver les 101 chapitres précédents. Budget par lecture : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
Copies C: uniquement ; aucun FITS ou chemin d’image inspecté, USB, D:, réseau d’analyse ou parcours d’archives.
Aucun ancien moteur, modèle, ajustement, matrice, covariance, inversion, Hessienne ou gradient exécuté/recalculé.
Nouveaux détails réels privés ; exemples publics fictifs et statut réel général uniquement.
Normes FR/EN maintenues, aucun tag/release, règle nouvelle, réadmission ou candidature.
Arrêt au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan S33, 30 décembre 2026 :** sources publiées à `d341593`, 46 tests propres réussis. La récupération fictive retrouve quatre cas et quatorze instantanés. La lecture réelle s’arrête au contrôle d’identité avant production du rapport. Source et erreur conservées ; aucune relance, réadmission historique ou validation scientifique. Le chapitre illustré 102 préserve les 101 chapitres précédents.

## T1-S2D-32 — retrouver les rapports originaux et les règles historiques

Mandat du 30 décembre 2026. Publier le plan avant code et les sources avant lecture sélectionnée.
Ajouter `examples/recover_original_fit_evidence.py`, lecteur JSON et texte Python avec bibliothèque standard uniquement.
Préserver les rapports, sources, règles, seuils et décisions historiques S27–S31, sans rien exécuter des anciens moteurs.
Suivre seulement les chemins et empreintes explicitement déclarés par la filiation locale ; aucun parcours des disques ou archives.
Partir des protocoles S24 et des quatre références conservées, puis de source_manifest.history et des liens JSON déclarés.
Chercher les dossiers du calcul original complet par identifiants, étiquettes et groupes explicites ; refuser toute correspondance ambiguë.
Ne pas rapprocher des mesures par proximité numérique ou choisir un résultat favorable.
Relier les extraits à leur enregistrement complet et vérifier leurs valeurs propres, sans recalcul du fit.

**Contrat de preuve.** Trois catégories : enregistré à l’exécution / défini dans une source historique identifiée / non retrouvé dans le périmètre.
Chaque constat cite fichier, SHA et pointeur JSON ou lignes de source, avec sa portée et sa raison.
Rechercher statut, message d’arrêt, succès, optimalité, tolérances, bornes, masque actif, paramètres et compteurs originaux.
Rechercher la définition exacte de centre_uncertainty_exceeded et les conditions associées dans les sources identifiées par SHA.
Lire les sources comme texte/AST uniquement : aucun import, exec, eval ou ancien module lancé.
Un défaut de fonction ou une constante dans le code n’est pas une preuve de l’option réellement utilisée à l’exécution.
Conserver séparément les règles statiques, les arguments explicites de l’appel s’ils sont documentés et les résultats originaux enregistrés.
Ne pas reconstruire un seuil à partir des nombres des quatre références.
Les champs non enregistrés restent non retrouvés ; ne pas les remplacer par les diagnostics des nuisances à centre fixé.
Un constat non retrouvé décrit seulement le périmètre examiné, pas une absence partout dans les archives.
Ne pas affirmer de stationnarité, covariance valide ou cause nouvelle sur la seule base d’une règle ou d’un succès enregistré.

**Sources autorisées.** Un index local explicite liste les instantanés de sources historiques, leurs chemins d’origine et leurs SHA.
Le coordinateur peut extraire les seuls fichiers projet déclarés depuis la copie de travail ou les objets Git locaux, après contrôle du SHA.
Les fichiers manquants ou hors périmètre restent signalés ; aucun téléchargement ou source actuelle substituée.
Le lecteur sélectionné ne lance ni Git ni processus secondaire ; il lit les instantanés figés de l’index.
Les nouveaux rapports et instantanés restent sous local/ ; aucune écriture dans les fichiers d’origine.

**Préparation reproductible.** Le coordinateur ajoute `scripts/prepare-original-source-index.py`.
Cette commande séparée peut lire Git local pour les seuls chemins déclarés, sans réseau ni source exécutée.
Elle écrit index.json et les instantanés exacts dans un dossier neuf, avec un journal de périmètre ; les manquants restent signalés.
La commande d’analyse reste sans Git ni processus secondaire. Les tests couvrent les refus de chemins et la séparation des étapes.

**Interface.** `analyze PROTOCOL --expected-protocol-sha HEX --source-index INDEX --expected-source-index-sha HEX --output OUT`.
Sorties recovery.json et report.md FR/EN, dossier neuf ; code 2 pour preuve invalide, incohérente ou ambiguë.
Une information réellement non enregistrée n’est pas une erreur logicielle : la couverture peut être complète avec des lacunes explicitement signalées.
Tester les JSON synthétiques et les règles statiques avant gel ; lecture fictive puis réelle, arrêt au premier incident sans retouche du parcours.

- [x] TS2D32-01 — Coordinateur : plan publié, sélection JSON et index explicite des sources historiques.
- [x] TS2D32-02 — Agent scientifique : seul lecteur de filiation et de règles, GPL et commentaires FR/EN.
- [x] TS2D32-03 — Agent vérification : tests/test_original_fit_evidence.py, identités, catégories, sources exactes, ambiguïtés et intégrité.
- [x] TS2D32-04 — Agent documentaire : guide RETROUVER-CALCUL-ORIGINAL-T1 FR/EN, chapitre 101 et schéma décrit.
- [x] TS2D32-05 — Coordinateur : SemVer alpha.36 / 0.17.0a36, sources publiées, tests propres et lectures surveillées.
- [x] TS2D32-06 — Coordinateur : revues, audit, bilan, tutoriel illustré FR/EN et GitHub vérifiés.

Préserver les 100 chapitres précédents. Budget par lecture : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
Lecture seule des données et sources originales : aucun FITS, chemin d’image inspecté, USB, D:, réseau d’analyse ou fouille générale.
Aucun ajustement, modèle, gradient, covariance, matrice, inversion, Hessienne ou seuil recalculé.
Nouveaux détails réels privés ; exemples publics synthétiques et statut réel générique seulement.
Normes de rédaction FR/EN maintenues, aucune conformité ou validation externe inventée.
Manuel DITA et commande gar inchangés ; aucun tag/release, candidat, règle nouvelle ou réadmission.
Surveiller le quota ; arrêt au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan S32, 30 décembre 2026 : bloqué.** Sources publiées et gelées `60d4e2f4` avant sélection ; 39 tests propres réussis.
Le témoin utilise un schéma de reçu synthétique distinct du rapport réel ; lecteur et fixtures avaient supposé le même schéma.
Le refus code 2 intervient avant association des cas et lecture des règles ; aucun résultat de récupération produit.
La préparation séparée des instantanés exacts est conservée ; aucun ajustement, FITS ou lecteur réel lancé.
Sources, erreur et preuves restent dans `local/s2d32-control/`, sans correctif ou rejeu du lecteur figé.
Le [guide illustré](docs/RETROUVER-CALCUL-ORIGINAL-T1.md) et le chapitre 101 décrivent cet arrêt ; 100 chapitres restent intacts.
Une continuation distincte doit reconnaître strictement les deux couples type/schéma natifs, sans changer règles ou seuils.

## T1-S2D-31 — auditer les preuves des conditions d’incertitude

Mandat du 29 décembre 2026. Publier le plan avant code, puis les sources avant les analyses sélectionnées.
Ajouter `examples/audit_uncertainty_evidence.py`, bibliothèque standard et JSON uniquement.
Préserver les sources, résultats, seuils, références et décisions S27–S30 ; aucun ancien moteur exécuté.
Valider la filiation des résumés S27, protocoles S24, autorisations, analyses S29 et suivis S30 conservés.
Même couverture : quatre références, 48 suivis de quatre niveaux, 384 cellules signées et seize zéros séparés.
Aucun FITS ou chemin d’image inspecté, pixel, modèle, paquet numérique, nouvel ajustement, gradient ou covariance calculé.
Aucune inversion, Hessienne, matrice recalculée, pente ajustée, correction du zéro ou réadmission.

**Contrat de preuve.** Relier chaque valeur citée à un fichier JSON, son SHA et un pointeur de champ.
Conserver séparément les déclarations historiques « met/not_met/unknown » et les preuves effectivement disponibles.
Employer les états documenté / non établi / inconnu, avec raison et portée explicites ; aucun état ne certifie une covariance.
Une valeur et sa source peuvent être documentées sans que la validité scientifique soit établie.
Ne jamais transformer le drapeau historique « met » ou success=true en preuve de stationnarité ou précision.
Conserver les paramètres originaux et finaux, les masques natifs et les diagnostics d’arrêt enregistrés.
Lire les bornes et tolérances dans adapter_records[0].original_options ; aucune nouvelle borne ou tolérance.
Donner les distances signées aux bornes dans les coordonnées d’optimisation enregistrées.
Pour les deux largeurs seulement, exp des bornes log enregistrées fournit une conversion d’unité explicite ; conserver aussi les valeurs natives.
Donner les distances physiques des largeurs et de rho sans seuil de proximité ou nouveau test d’admission.
Garder distincts proximité numérique, masque actif et validité d’une interprétation intérieure régulière.
Comparer l’optimalité enregistrée au gtol enregistré, sans nouveau gradient ; un arrêt ftol reste son propre constat.
Conserver rang et nombre de paramètres enregistrés ; une égalité numérique n’est pas une nouvelle estimation de rang.
Conserver conditionnement, échelle et matrices historiques sans nouvelle décomposition ou recalcul de covariance.
Si le critère ou sa justification manque dans les JSON, l’indiquer inconnu ou non établi, sans inventer de seuil.
La table couvre toutes les directions, côtés, niveaux et zéros ; ne sélectionner aucun cas ou extrême favorable.
Un audit logiciel complet et intègre ne constitue pas une nouvelle qualification instrumentale ou une cause démontrée.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --asymmetry ANALYSIS --expected-asymmetry-sha HEX --tracks TRACKS --expected-tracks-sha HEX --output OUT`.
Sorties audit.json et report.md FR/EN dans un dossier neuf ; code 2 si incomplet ou preuves invalides.
Sources/tests gelés avant analyse fictive puis réelle ; arrêt au premier incident sans retouche du parcours sélectionné.

- [x] TS2D31-01 — Coordinateur : plan publié, sélection et empreintes historiques.
- [x] TS2D31-02 — Agent scientifique : seul nouveau lecteur et table de provenance, GPL et commentaires FR/EN.
- [x] TS2D31-03 — Agent vérification : tests/test_uncertainty_evidence.py, statuts, bornes log/physiques, preuves manquantes et intégrité.
- [x] TS2D31-04 — Agent documentaire : guide AUDITER-INCERTITUDES-T1 FR/EN, chapitre 100 et schéma décrit.
- [x] TS2D31-05 — Coordinateur : SemVer alpha.35 / 0.17.0a35, sources publiées, tests propres et analyses surveillées.
- [x] TS2D31-06 — Coordinateur : revues, audit, bilan, tutoriel illustré FR/EN et GitHub vérifiés.

Préserver les 99 chapitres précédents. Budget par analyse : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
Suivi réel du processus ; gardes Python distinctes d’une isolation du système.
Copies C: uniquement, sans USB, D:, réseau d’analyse ou fouille générale ; nouveaux détails réels privés.
Exemples publics synthétiques et statut réel générique seulement ; aucune conformité ou validation externe inventée.
Manuel DITA et commande gar inchangés ; aucun tag/release, candidat, seuil ou réadmission nouveau.
Contrôler le quota entre étapes ; arrêt sûr à 50 % restant sans consommation artificielle.

**Bilan S31, 29 décembre 2026.** Plan publié `2726f0a8` ; sources gelées et publiées `89e0eb35` avant analyse sélectionnée.
Les 90 tests propres passent ; l’audit fictif couvre quatre références, 400 cellules, 48 suivis et seize zéros séparés.
Les valeurs brutes ont des pointeurs JSON et empreintes ; les dérivés conservent leur formule et leurs sources.
L’audit réel est terminé ; nouveaux constats, nombres et interprétations restent privés dans `local/s2d31-control/`.
Les déclarations historiques sont conservées, sans validation nouvelle de covariance ou de stationnarité.
Les paramètres du fit original sont distingués des diagnostics des nuisances à centre fixé et de leurs bornes enregistrées.
Aucun FITS inspecté, ancien moteur scientifique exécuté, nouvel ajustement, gradient, covariance, inversion ou Hessienne calculé.
Les revues internes vérifient les preuves ; elles ne sont pas une validation scientifique externe.
Le [guide illustré FR/EN](docs/AUDITER-INCERTITUDES-T1.md) et le chapitre 100 accompagnent cette livraison ; 99 chapitres restent intacts.

**Suite.** Examiner les lacunes de provenance identifiées avant toute nouvelle expérience distincte ou réinterprétation des incertitudes.
Aucune règle d’admission, cause, candidature ou fouille générale n’est déduite de cet audit.

## T1-S2D-30 — suivre les directions et les paramètres conservés

Mandat du 29 décembre 2026. Publier le plan avant code et les sources avant analyse sélectionnée.
Ajouter `examples/trace_recorded_directions.py`, bibliothèque standard et JSON uniquement.
Préserver S27/S28/S29, leurs sources, erreurs, résultats, seuils et décisions historiques.
Lire les mêmes résumés S27, protocoles S24 et autorisations, avec les analyses S29 conservées.
Valider leurs schémas, empreintes, filiation, cellules, paires et zéros avant les comparaisons.
Aucun ancien module exécuté, FITS inspecté, pixel, modèle, paquet numérique, gradient, covariance ou nouvel ajustement.

**Contrat fixé.** Suivre les douze directions nominales positives de la grille, pour chaque rôle et groupe, aux quatre niveaux.
L’identifiant nominal est le déplacement positif divisé par le facteur S24 exact ; ne pas fusionner les directions colinéaires.
Conserver 48 suivis de quatre niveaux, soit 192 paires et 384 cellules non nulles ; seize zéros séparés.
Associer les signes + et − exacts, sans sélectionner une direction ou un extrême après lecture.
Reprendre les O/E/D et rapports conditionnels S29, vérifiés par les mêmes formules, sans pente ajustée ou nouveau gradient.
Conserver les formes finales sigma_x/sigma_y/rho, les quatre coefficients et leurs valeurs initiales propres.
Les coefficients restent les paramètres du modèle historique ; ne pas les transformer en photométrie calibrée.
Conserver les indicateurs de contraintes natifs int/float exacts, diagnostics d’arrêt, optimalité et compteurs enregistrés.
Décrire les différences signées entre côtés, avec la référence propre et entre niveaux d’un même suivi.
Ne définir aucun seuil de saut, score, changement de branche ou classification causale.
Retenir les occurrences des positions répétées, avec comparaison exacte des valeurs enregistrées par problème et déplacement.
Une différence entre répétitions est un constat conservé, pas un motif de rejet ou une nouvelle observation indépendante.
Conserver les zéros bruts : aucune soustraction, correction ou recentrage du coût.
Les champs absents ou divisions impossibles gardent une raison ; ne pas inventer zéro ou remplacer une donnée.
Une comparaison de paramètres peut orienter une hypothèse ; elle ne démontre pas une cause ou une précision instrumentale.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --asymmetry ANALYSIS --expected-asymmetry-sha HEX --output OUT`.
Rapport JSON et Markdown FR/EN dans un dossier neuf ; code 2 si incomplet ou preuves invalides.
Analyser d’abord le fictif existant, puis le réel, avec sources/tests gelés ; arrêt au premier incident sans retouche du parcours.

- [x] TS2D30-01 — Coordinateur : plan publié, sélection exacte et preuves historiques.
- [x] TS2D30-02 — Agent scientifique : seul nouveau lecteur, GPL et commentaires FR/EN, même arithmétique conservée.
- [x] TS2D30-03 — Agent vérification : tests/test_recorded_directions.py, directions nominales, signes, répétitions, paramètres et intégrité.
- [x] TS2D30-04 — Agent documentaire : guide SUIVRE-DIRECTIONS-T1 FR/EN, chapitre 99 et schéma décrit.
- [x] TS2D30-05 — Coordinateur : SemVer alpha.34 / 0.17.0a34, sources publiées, tests propres et analyses surveillées.
- [x] TS2D30-06 — Coordinateur : revues, audit, bilan, tutoriel illustré FR/EN et GitHub vérifiés.

Préserver les 98 chapitres précédents. Budget par analyse : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio.
Surveiller le processus réel ; les gardes Python ne constituent pas une isolation du système.
Copies C: seulement, sans USB, D:, réseau d’analyse ou fouille générale ; nouveaux détails réels privés.
Publier les exemples synthétiques et le seul statut réel général ; aucune conformité ou validation externe inventée.
Manuel DITA et commande gar inchangés ; aucun tag/release, candidat, réadmission ou seuil nouveau.
Contrôler le quota entre étapes ; arrêt sûr à 50 % restant sans consommation artificielle.

**Bilan S30, 29 décembre 2026.** Plan publié `ec5a67d3` ; sources gelées et publiées `fe944f7f` avant analyse sélectionnée.
Les 69 tests propres passent ; le témoin JSON décrit 48 suivis de quatre niveaux, 192 paires et seize zéros séparés.
Les douze vecteurs nominaux par rôle et groupe restent distincts, même lorsqu’ils sont colinéaires.
Les suivis réels sont terminés ; nouveaux paramètres comparés, nombres et interprétations restent privés.
Les différences sont signées, les répétitions descriptives et les valeurs inconnues explicites.
Les formules S29, références, masques, seuils et résultats historiques restent conservés.
Aucun FITS inspecté, ancien moteur scientifique exécuté, nouveau modèle, ajustement, gradient ou covariance.
Les revues internes contrôlent les preuves ; elles ne constituent pas une validation scientifique indépendante.
Le [guide illustré FR/EN](docs/SUIVRE-DIRECTIONS-T1.md) et le chapitre 99 accompagnent cette livraison ; 98 chapitres restent intacts.
Preuves privées dans `local/s2d30-control/` ; aucune cause, branche, direction préférable ou nouvelle admission déduite.

**Suite.** Utiliser les observations descriptives pour proposer un diagnostic distinct, sans nouvelle expérience implicite.

## T1-S2D-29 — compatibilité des indicateurs numériques natifs

Continuation du mandat d’asymétrie JSON du 29 décembre 2026, sans nouvel ajustement ou lecture d’image.
Préserver intégralement le lecteur S28, ses tests, son erreur et son arrêt publié dans PR 74.
Publier ce contrat distinct avant code, puis les nouvelles sources avant toute analyse sélectionnée.
Ajouter seulement `examples/inspect_cost_asymmetry_v2.py` et `tests/test_cost_asymmetry_v2.py`.
Conserver les formules et l’association des paires S28 ; vérifier séparément leur identité AST.
Le seul changement de domaine concerne la représentation des indicateurs de bornes, pas les bornes physiques.
Pour chaque liste de taille historique, accepter uniquement int ou float finis, exactement égaux à -1, 0 ou 1.
Refuser booléens, chaînes, non-finis et valeurs proches mais non égales ; ne convertir, arrondir ou réécrire aucun indicateur.
Le lecteur historique reste strict et bloqué ; aucun ancien module ou seuil n’est modifié.
Tester les deux représentations natives, le refus historique conservé et tous les cas négatifs avant gel.
Schéma distinct `gar-cost-asymmetry-v2-analysis-1` ; interface et sorties analysis.json/report.md inchangées.
Lire les mêmes JSON S27 sélectionnés : fictifs puis réels, sources et 143 empreintes liées contrôlées.
Même analyse fixée S28 : 192 paires, seize zéros séparés, composantes brutes O/E et quotient directionnel.
Ne soustraire aucun zéro, ajuster aucune pente ou covariance, choisir aucune direction ou nouvelle limite.
Aucun FITS, inspection de chemin d’image, paquet numérique, ancien module, modèle, gradient ou nouvel ajustement.
Arrêter ce nouveau parcours au premier incident, sans retouche après sa sélection ; garder les inconnues et raisons.

- [x] TS2D29-01 — Coordinateur : contrat publié et empreintes préservées avant code.
- [x] TS2D29-02 — Agent scientifique : seul nouveau lecteur, même arithmétique et validation native exacte.
- [x] TS2D29-03 — Agent vérification : nouveaux tests natifs, preuve AST et revue JSON indépendante.
- [x] TS2D29-04 — Agent documentaire : guide ASYMETRIE-NATIVE-T1 FR/EN, chapitre 98 et schéma décrit.
- [x] TS2D29-05 — Coordinateur : SemVer alpha.33 / 0.17.0a33, sources publiées, tests propres et analyses surveillées.
- [x] TS2D29-06 — Coordinateur : bilans, audit, documentation bilingue et GitHub vérifiés.

Budget par analyse : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio ; suivi réel du processus.
Préserver les 97 chapitres précédents. Copies C: uniquement, sans USB, D:, réseau d’analyse ou fouille générale.
Nouveaux détails réels privés ; exemples publics synthétiques et statut réel générique uniquement.
Appliquer les normes de rédaction FR/EN ; aucune conformité globale, essai débutant, découverte ou réadmission déduit.
Manuel DITA et commande gar inchangés ; pas de tag/release. Arrêt sûr à 50 % restant, sans consommation artificielle.

**Bilan S29, 29 décembre 2026.** Plan publié `2299d712` ; sources gelées et publiées `ac7b97e6` avant analyse sélectionnée.
Les 52 tests propres passent, y compris les représentations natives et le refus historique S28 conservé.
L’analyse fictive vérifie 192 paires et seize zéros séparés ; l’analyse réelle JSON est terminée avec détails privés.
Les formules et l’association des paires gardent leur identité AST ; aucun coût zéro ou journal n’est corrigé.
Aucun nouvel ajustement, FITS inspecté, gradient mesuré, covariance ou seuil modifié.
Les revues internes contrôlent les calculs arithmétiques et les empreintes, sans validation scientifique externe.
Les preuves restent dans `local/s2d29-control/` ; les images utiles au [guide bilingue](docs/ASYMETRIE-NATIVE-T1.md) sont synthétiques.
Les 97 chapitres précédents sont conservés ; le chapitre 98 explique la compatibilité et les limites.

**Suite.** Examiner la portée des composantes conservées avant de proposer un autre diagnostic distinct.
Aucune réadmission, cause physique, nouvelle candidature ou fouille générale n’est déduite de cette analyse.

## T1-S2D-28 — examiner l’asymétrie des coûts enregistrés

Mandat du 29 décembre 2026. Publier le plan avant code et les sources avant l’analyse sélectionnée.
Lire uniquement les JSON S27 conservés, fictifs puis réels, avec leurs protocoles et reçus.
Ajouter `examples/inspect_cost_asymmetry.py`, avec bibliothèque standard uniquement.
Aucun FITS, pixel, ancien module, import numérique, modèle, gradient, covariance ou nouvel ajustement.
Conserver les seuils, références, coûts, zéros, nuisances, statuts et sources historiques.

**Contrat mathématique fixé.** Pour chaque niveau, rôle et groupe, associer les déplacements exactement opposés.
Choisir le côté positif par dx>0, ou dx=0 et dy>0 ; conserver les douze paires par problème.
Les 192 paires couvrent les 384 cellules non nulles ; les seize zéros restent séparés.
Conserver les positions répétées entre niveaux et leur filiation ; ne pas les traiter comme observations indépendantes.
Utiliser les variations de coût brutes enregistrées, relatives à leur propre référence Qref.
Composante impaire O=(ΔQ(+h)−ΔQ(−h))/2 ; composante paire E=(ΔQ(+h)+ΔQ(−h))/2.
Conserver les coûts des zéros séparément ; ne pas les soustraire ou recentrer les résultats.
Donner le quotient directionnel O/||h||, sans le nommer gradient mesuré ou ajuster une pente.
Comparer E à la prévision quadratique conservée si disponible et symétrique ; conserver sinon la raison.
Donner |O|/|E| si E non nul ; une division impossible reste inconnue, jamais zéro inventé.
La tolérance 1e-10 relative sert seulement au contrôle de cohérence numérique des preuves, pas à une admission scientifique.
Ne fixer aucun seuil d’asymétrie, meilleure direction, domaine de localité ou nouvelle qualification.
Une composante impaire peut motiver une hypothèse ; elle ne démontre pas une cause physique ou numérique.

**Interface.** `analyze SUMMARY --expected-summary-sha HEX --protocol PROTOCOL --expected-protocol-sha HEX --authorization AUTH --expected-authorization-sha HEX --output OUT`.
Valider schémas, clôture des empreintes, autorisation, identités, quatre grilles et références propres avant les quotients.
Refuser les paires absentes, doublons, valeurs non finies ou preuves modifiées ; conserver les raisons sans résultat favorable forcé.
Écrire un rapport JSON et Markdown FR/EN dans un dossier neuf ; code 2 pour une analyse incomplète.
Les comparaisons portent sur chaque problème séparé ; aucun coût absolu de références différentes n’est soustrait.

- [x] TS2D28-01 — Coordinateur : plan publié, sélection JSON exacte, empreintes et budget.
- [x] TS2D28-02 — Agent scientifique : seul nouveau lecteur Python, GPL et commentaires FR/EN.
- [x] TS2D28-03 — Agent vérification : tests/test_cost_asymmetry.py, preuves algébriques synthétiques et revue JSON indépendante.
- [x] TS2D28-04 — Agent documentaire : guide ASYMETRIE-COUTS-T1 FR/EN, chapitre 97 et schéma conceptuel décrit.
- [x] TS2D28-05 — Coordinateur : SemVer alpha.32 / 0.17.0a32, sources publiées, tests propres et arrêt fictif conservé ; analyse réelle non lancée.
- [x] TS2D28-06 — Coordinateur : interprétation bornée, audit, documentation FR/EN, PR et GitHub vérifiés.

Préserver les 96 chapitres précédents. Sources/tests gelés avant les analyses sélectionnées, arrêt au premier incident sans retouche scientifique.
Budget par analyse : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio ; suivi du vrai processus.
Copies C: seulement, sans USB, D:, réseau d’analyse ou traitement général.
Nouveaux rapports et détails réels privés dans local/ ; publications illustrées synthétiques et statut réel générique seulement.
Appliquer les règles de rédaction FR/EN sans conformité globale ou essai débutant inventé.
Manuel DITA et commande gar inchangés ; aucun tag, release, candidat ou réadmission implicite.
Contrôler le quota entre étapes ; arrêter au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan S28, 29 décembre 2026 : bloqué.** Plan publié `f9d2cfe0` ; gel final publié `40c19961` avant analyse sélectionnée.
Les 26 tests propres passent ; le témoin JSON fictif retourne le code 2 avant toute paire et avant création du rapport.
Le lecteur impose un type entier aux indicateurs linéaires de bornes ; S27 les sérialise légitimement aussi en flottants.
Les fixtures utilisaient des entiers ; les tests n’avaient pas couvert cette représentation native.
Ce blocage logiciel ne constitue pas un échec instrumental ni un résultat d’asymétrie.
Aucune paire sélectionnée calculée, aucun rapport réel analysé, aucun FITS inspecté ou nouvel ajustement.
Les sources, l’erreur et les preuves restent conservées dans `local/s2d28-control/` ; aucun correctif ou rejeu après sélection.
Le [guide illustré](docs/ASYMETRIE-COUTS-T1.md) et le chapitre 97 décrivent ce bilan et les limites des tests.

- [x] TS2D28-07 — Préparer un lecteur distinct compatible avec les catégories numériques natives, sans changer les bornes historiques.

## T1-S2D-27 — essai limité sur une copie Seestar

Mandat du 29 décembre 2026. Publier le plan avant code et les sources avant sélection.
Conserver S16, S25, S26, leurs seuils, grilles, erreurs et résultats.
Ajouter un exécuteur distinct `examples/run_real_small_displacement_trial.py`.
Réutiliser sans modification la primitive S26 et le contrat des quatre grilles S24.
Reprendre exclusivement le protocole réel S24 existant, sa copie unique et ses quatre références conservées.
Ne créer aucune référence, image, covariance, injection, association ou meilleure cellule.
Un reçu local distinct lie le mandat au SHA du protocole, au chemin et au SHA de la copie sélectionnée.
Ce reçu ne change pas `execution_authorized=false` dans S24 ni les refus S25/S26.
Vérifier reçu, filiation JSON et sources avant empreinte FITS, en-tête ou pixels.
Mêmes contextes, centres, masques, poids, départs, adaptateur rho S19, TRF/BVLS et tolérances.
Niveaux 1 à 4, reference puis witness, deux zéros bilatéraux puis 48 cellules par couple.
Garder le contrôle Q0 et le repère bilatéral 1e-6, baisse et égalité comprises.
Maximum 400 ajustements et 16 décodages réels ; premier incident arrête toute phase dépendante.
Avant le réel, tests synthétiques et parcours complet sur l'unique image fictive déjà locale.
Ce témoin séparé a ses propres plafonds de 400 ajustements et 16 décodages.
Aucune retouche après sélection, reprise scientifique ou nouveau témoin pour obtenir une réussite.
Chaque phase : 600 s, pic <4 Gio, RAM libre >1 Gio, C: libre >3 Gio ; suivi du vrai processus.
Synthèse JSON seule, 400 états et raisons conservés même après arrêt ; code 2 si incomplet.
Copies C: existantes seulement ; aucun USB, D:, réseau d'analyse ou fouille générale.
Nouveaux rapports, reçus et médias réels privés dans local/ ; exemples publics synthétiques seulement.

- [x] TS2D27-01 — Coordinateur : plan publié, empreintes historiques, sélection JSON et budget.
- [x] TS2D27-02 — Agent scientifique : seul nouvel exécuteur, GPL et commentaires FR/EN ; contrat d'autorisation distinct.
- [x] TS2D27-03 — Agent vérification : tests/test_real_small_displacement_trial.py ; revue des gardes et reçus, sans pixels.
- [x] TS2D27-04 — Agent documentaire : guide ESSAI-SEESTAR-PETITS-PAS-T1 FR/EN, chapitre 96 et schéma décrit.
- [x] TS2D27-05 — Coordinateur : SemVer alpha.31 / 0.17.0a31, sources publiées, témoin puis essai réel surveillé.
- [x] TS2D27-06 — Coordinateur : bilan honnête, audit, documentation FR/EN, PR et GitHub vérifiés.

Préserver les 95 chapitres précédents. Manuel DITA et commande gar inchangés.
Appliquer les normes de rédaction du projet sans conformité ou essai débutant inventé.
Les revues internes ne constituent pas une validation scientifique indépendante.
Un échec conservé est un résultat ; ne pas réadmettre une ancienne mesure ou annoncer un nouveau candidat.
Pas de tag ou release automatique. Contrôler le quota entre étapes ; arrêt sûr à 50 % restant.

**Bilan S27, 29 décembre 2026.** Sources gelées et publiées `7f251684` avant sélection.
Les 87 tests propres et le témoin fictif complet passent : 400 cellules, seize portes zéro et seize décodages.
Essai réel borné terminé ; nouvelles mesures, reçus et détails restent privés dans `local/s2d27-control/`.
Les revues internes contrôlent les journaux conservés, sans nouveau calcul ou validation scientifique externe.
Les seuils, sources historiques et 95 chapitres restent conservés ; le chapitre 96 accompagne cette livraison.
Le [guide illustré](docs/ESSAI-SEESTAR-PETITS-PAS-T1.md) explique la reproduction fictive et les limites.
La surveillance Python suit le vrai processus ; elle ne constitue pas une isolation du système.
Aucune ancienne mesure réadmise, incertitude instrumentale qualifiée ou candidature nouvelle.

**Suite.** Examiner les preuves privées avant de proposer une nouvelle expérience distincte.
Aucune reprise scientifique, modification de seuil ou fouille générale implicite.

## T1-S2D-26 — ajouter une fonction distincte pour les petits déplacements

**Mandat du 26 décembre 2026.** Réaliser TS2D25-07 ; préserver le source, les erreurs et l’arrêt S25.
Publier et vérifier ce plan avant code, puis les sources avant le nouveau parcours sélectionné.

**Contrat distinct.** Ajouter `examples/small_displacement_profile.py` et `examples/run_small_displacement_trial_v2.py`.
La nouvelle primitive valide uniquement les quatre grilles S24, par niveau 1 à 4, avec facteurs 1/2, 1/4, 1/8, 1/16.
Les pas sont 0.125, 0.0625, 0.03125 et 0.015625 pixel ; aucune valeur arbitraire admise.
Ne pas modifier S16, sa constante GRID, sa garde, S25 ou les anciens résultats.
Reprendre le corps numérique S16 après validation du domaine, avec les mêmes opérations, paramètres et contrôles.
Les alias de primitives historiques restent locaux au nouveau module ; aucun global ancien n’est remplacé.
Vérifier séparément l’identité AST de ce corps et le vrai domaine des anciennes et nouvelles fonctions.
Conserver le résidu S16, l’adaptateur rho S19, TRF/BVLS, tolérances, bornes, budgets et départs originaux.
Le nouvel exécuteur dérive du parcours S25, avec reçus, source et primitive distincts, sans appeler l’ancien parcours bloqué.
Vérifier protocole S24, filiation S23/S22, contextes et empreintes avant pixels ; ne pas contourner une porte de version.
Seule la version 26 → 30 peut être expliquée en mémoire ; aucun octet normalisé n’est écrit ou exécuté.

**Essai fictif seulement.** Reprendre le protocole S24 fictif et son unique image déjà locale, sans nouvelle image ou référence initiale.
Le protocole conserve son autorisation fausse ; les reçus S26 autorisent seulement le fictif, jamais les photos réelles.
Refuser le réel avant empreinte/en-tête FITS, lecture de pixels ou import numérique.
Niveaux 1 à 4, rôle reference puis witness, groupes 00 puis 01, dx extérieur et dy intérieur croissants.
Deux zéros bilatéraux avant 48 cellules pour chaque niveau/rôle ; repère 1e-6 inchangé, égalité et baisse incluses.
Maximum 400 ajustements et 16 décodages fictifs ; mêmes masques, fonds, poids, guides, centres et covariances.
Arrêter au premier incident ou échec ; aucune retouche ou reprise du parcours sélectionné pour obtenir une réussite.
Conserver les appels partiels et les inconnues ; aucune meilleure cellule, covariance ou limite de localité nouvelle.

**Interface.**
`zero PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --output OUT`.
`profile PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --zero ZERO --output OUT`.
`summarize PROTOCOL --expected-protocol-sha HEX --runs RUNS --output OUT`.
Dossiers neufs `RUNS/level-N/ROLE/zero` et `profile` ; synthèse JSON seule, sans image, modèle ou import numérique.
Sceaux liés aux sources, niveau, rôle, protocole, zéros et prédécesseurs exacts ; invalider les changements tardifs.
Garder les 400 états calculés, interrompus, non traités ou bloqués, avec raisons ; code 2 pour tout parcours incomplet.
Le code 0 décrit un registre complet vérifié, pas une précision instrumentale ou une découverte.

**Attributions et critères.**

- [x] TS2D26-01 — Coordinateur : plan publié, sélection fictive, empreintes, ressources et preuves historiques.
- [x] TS2D26-02 — Agent scientifique : seuls les deux nouveaux fichiers Python, GPL, commentaires et docstrings FR/EN.
- [x] TS2D26-03 — Agent vérification : `tests/test_distinct_small_domain.py`, vrai domaine, AST numérique, orchestration et revue des reçus.
- [x] TS2D26-04 — Agent documentaire : `docs/ESSAYER-FONCTION-PETITS-PAS-T1.md`, miroir anglais, chapitre 95 FR/EN et SVG décrit.
- [x] TS2D26-05 — Coordinateur : SemVer 0.17.0-alpha.30 / 0.17.0a30, tests propres, code publié et parcours fictif surveillé.
- [x] TS2D26-06 — Coordinateur : bilans positifs ou négatifs, MD/tutoriel illustré FR/EN, confidentialité, GitHub et PR vérifiés.

Préserver 94 chapitres. Aucun nouveau candidat, essai réel, catalogue, grande fouille, commande `gar`, tag ou release implicite.
Copies C: seulement, sans USB ou D: ; nouveaux détails réels privés. Manuel DITA inchangé si CLI installée inchangée.
Chaque phase : 600 secondes, pic < 4 Gio, RAM libre > 1 Gio, C: libre > 3 Gio ; surveiller le processus réel.
Attendre chaque fin avant la phase dépendante ; appliquer les normes de rédaction sans conformité ou essai débutant inventé.
Contrôler le quota entre étapes, arrêt au premier point sûr à 50 % restant sans consommation artificielle.

**Bilan S26, 29 décembre 2026.** Plan publié `4b52a808` ; sources gelées et publiées `2d44b1ef` avant sélection.
Les 65 tests propres passent ; les seize phases et la synthèse terminent avec le code 0.
Le registre conserve 400 cellules calculées, dont seize zéros et 384 autres cellules, avec seize décodages fictifs.
Aucune cellule interrompue, bloquée ou non traitée ; aucun nouvel ajustement initial ou essai réel.
Le corps numérique conserve son identité AST avec S16 ; la grille et l’arrêt historiques restent intacts.
Le [guide illustré](docs/ESSAYER-FONCTION-PETITS-PAS-T1.md) et le chapitre 95 accompagnent cette étape.
Les revues internes contrôlent les reçus ; elles ne constituent pas une validation scientifique indépendante.
Les preuves restent dans `local/s2d26-control/` ; la surveillance Python ne constitue pas une isolation du système.

**Suite proposée.** Planifier un essai réel borné distinct ; conserver les refus historiques et les seuils.
Ne pas lancer la fouille générale ni annoncer de nouveau candidat sur la base de cet essai fictif.

## T1-S2D-25 — préparer l’exécuteur sur une image fictive

**Mandat du 23 décembre 2026.** Continuer la préparation de l’essai, sans refaire S24 ni lancer la fouille des archives.
Le protocole existe dans PR #70 ; préparer maintenant un exécuteur distinct et vérifier son parcours fictif.
Publier ce plan avant code, puis les sources avant les essais sélectionnés.

**Périmètre.** Cette étape autorise seulement les calculs sur l’unique image fictive locale déjà créée pour S22.
Utiliser son protocole S24 conservé, ses deux zones, quatre références initiales et quatre niveaux fixés.
Ne générer aucune image supplémentaire, fausse preuve historique ou décision forcée.
Refuser tout protocole réel avant empreinte, en-tête, lecture de pixels ou import numérique.
Le protocole S24 conserve `execution_authorized=false` ; ne jamais le modifier pour le transformer en autorisation.
Un reçu S25 distinct décrit le mandat fictif et maintient `real_execution_authorized=false`.
L’exécution future sur les photos privées demandera un mandat et un contrat distincts ; aucun accès USB.

**Nouveau pilote.** `examples/run_small_displacement_trial.py`, séparé de tous les moteurs et anciennes portes de version.
Vérifier les sources S24 et S21, le protocole, sa filiation S23/S22 et la fermeture JSON avant les pixels.
Recomposer les propositions et vérifier contextes, répétitions, prévisions et inconnues, sans exécuter un ancien parcours applicatif.
Les lecteurs de métadonnées et primitives numériques épinglés peuvent être réutilisés ; aucune ancienne porte de version n’est contournée.
Vérifier les sources fonctionnelles et Pillow ; expliquer le seul littéral de version 26 → 29 uniquement en mémoire.
Ne jamais écrire ou exécuter les octets normalisés ; contrôler les chemins des modules chargés.

**Calcul gelé.** Même résidu S16, adaptateur rho S19, TRF/BVLS, pas, bornes, tolérances et budgets historiques.
Repartir des nuisances originales de chaque référence pour chaque cellule, jamais d’une voisine ou d’un zéro réoptimisé.
Niveaux 1 à 4, rôle reference puis witness, groupes 00 puis 01 ; ordre dx extérieur, dy intérieur croissants.
Pour chaque niveau et rôle : deux zéros bilatéraux, puis 48 cellules après les deux contrôles réussis.
Reconstruire Q0 et comparer les coûts zéro au repère historique 1e-6, égalité incluse et baisse comprise.
Conserver les répétitions identifiées par S24 ; elles ne sont pas de nouvelles observations indépendantes.
Maximum 400 ajustements fictifs et 16 décodages natifs, un par phase ; aucun fit initial ou réel supplémentaire.
Le lecteur S1 natif reste inchangé, sans dématriçage, retournement, interpolation ou modification de pixels.
Conserver fonds, poids, masques, guides, centres, paramètres, covariances et décisions historiques.
Aucune nouvelle covariance, meilleure cellule choisie, corrélation ou limite de localité ajustée.

**Interface fixée.**
`zero PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --output OUT`.
`profile PROTOCOL --expected-protocol-sha HEX --level 1|2|3|4 --role reference|witness --zero ZERO --output OUT`.
`summarize PROTOCOL --expected-protocol-sha HEX --runs RUNS --output OUT`.
Les phases utilisent des dossiers neufs `RUNS/level-N/ROLE/zero` puis `profile`.
Les produits et sceaux JSON relient niveau, rôle, protocole, sources, zéros et cellules exactes.
La synthèse utilise seulement les JSON, sans paquet numérique, image ou nouveau modèle.
Elle conserve les 400 états : calculés, bloqués, interrompus ou non traités avec leur raison ; jamais zéro inventé.
Au premier échec de porte ou incident, arrêter le parcours sélectionné ; ne pas lancer les phases suivantes.
Code 0 signifie sortie vérifiée et complète ; code 2 signale frontière ou sortie incomplète, sans qualification scientifique implicite.
Conserver les appels partiels, inconnues et erreurs ; invalider toute sortie après un changement tardif des entrées ou sources.
Ne pas modifier les sources ou la recette après le début du parcours sélectionné pour obtenir une réussite.

**Attributions et critères de fin.**

- [x] TS2D25-01 — Coordinateur : plan bilingue publié, sélection fictive et ressources mesurées, empreintes et protocole inchangés.
- [x] TS2D25-02 — Agent scientifique : seul `examples/run_small_displacement_trial.py`, GPL et commentaires/docstrings FR/EN.
- [x] TS2D25-03 — Agent vérification : seul `tests/test_small_displacement_executor.py`, tests fictifs, barrières réelles et revues JSON privées.
- [x] TS2D25-04 — Agent documentaire : `docs/VERIFIER-EXECUTEUR-PETITS-PAS-T1.md`, miroir anglais, chapitre 94 FR/EN, SVG décrit.
- [x] TS2D25-05 — Coordinateur : version 0.17.0-alpha.29 / 0.17.0a29, source publié, copie propre et phases fictives surveillées.
- [x] TS2D25-06 — Coordinateur : bilan vérifié, réponse sur les candidats, MD FR/EN illustrés, confidentialité, publication et PR.

**Situation scientifique.** Le journal conserve trois associations plausibles de satellites connus, non confirmées ; aucune nouvelle découverte annoncée.
S23/S24 n’ont recherché aucun nouveau passage ; ces diagnostics ne créent pas de candidats supplémentaires.
Cette étape rapproche d’un essai limité sur les photos, sans garantir de nouveaux astéroïdes, comètes ou satellites.
Une fouille complète exige encore ses propres critères de passage, résultats vérifiables et qualification des mesures.

Copies locales C: seulement ; sans USB, D:, catalogue ou réseau d’analyse ; protocoles et nouveaux détails réels privés.
Préserver 93 chapitres et toutes les sources, seuils, résultats et refus historiques.
Chaque phase : 600 secondes, pic < 4 Gio, RAM libre > 1 Gio et C: libre > 3 Gio, surveillés sur le processus réel.
Collecter chaque fin avant sa dépendante ; ne pas modifier un rapport historique ou un tag, ne pas créer de release.
La commande reste expérimentale hors `gar` ; manuel DITA inchangé si l’interface installée reste identique.
Appliquer les normes de rédaction sans conformité, compréhension ou essai débutant inventés.
Contrôler le quota entre étapes ; arrêt au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan du 23 décembre 2026 — S25 BLOQUÉ, `0.17.0-alpha.29`.**
Plans `d36dcf4` / `528ef29`, puis sources `b0a404f`, publiés et vérifiés avant leurs étapes dépendantes.
La copie propre contient 857 fichiers Git ; 16 FITS publics sont exclus avant lecture de leur contenu.
Les 44 tests avec doubles passent ; ils n’avaient pas exercé le domaine natif de la grille S16.
Les deux zéros du premier rôle passent ; le premier profil s’arrête sur un décalage non prévu par cette primitive.
Le registre vérifié conserve 400 états : trois calculés, un interrompu, 46 non traités et 350 bloqués.
Quatre appels d’ajustement sont tentés ; un est refusé avant résidu et optimiseur. Deux décodages fictifs sont conservés.
Le sous-total connu est 62 appels de résidu ; le total du producteur reste inconnu, jamais remplacé par zéro.
Le code 2 du profil et de la synthèse reste conservé ; la synthèse complète ne rend pas l’exécution complète.
Le domaine S16 est fixé à [-0.5,-0.25,0,0.25,0.5] ; la nouvelle valeur -0.125 est refusée.
C’est une incompatibilité d’intégration, sans preuve d’échec physique du Seestar S50 ou des petits déplacements.
Aucune phase suivante, retouche du source, reprise, modification de GRID ou contournement de porte n’a eu lieu.
Les deux revues internes confirment l’arrêt et les limites ; aucune validation scientifique externe n’est revendiquée.
L’exécuteur n’est pas prêt pour les photos ; le parcours fictif de 400 ajustements n’est pas validé.
Le guide et le chapitre 94 sont illustrés FR/EN ; les 93 chapitres antérieurs sont préservés.
Les seuils, anciens moteurs, références, protocole et refus historiques restent inchangés ; aucun nouveau candidat n’est produit.
Le journal conserve ses trois associations plausibles de satellites connus, non confirmées.

- [x] TS2D25-07 — Futur lot : définir une primitive au domaine des petits déplacements, avec les mêmes mathématiques et un nouveau contrat.
  Révision R37 : [R37-H001 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h001).
  Publier son plan avant code ; ajouter un test du vrai domaine et préserver les fichiers et l’arrêt S25.
  Ne pas modifier la grille ou la porte historique S16 ; ne lancer aucune photo réelle sans mandat distinct.

## T1-S2D-24 — préparer un essai à déplacements plus petits

**Mandat du 23 décembre 2026.** Préparer le protocole depuis les rapports locaux, sans exécuter un nouvel essai d’image.
Publier et vérifier ce plan avant code ; publier les sources avant les préparations sélectionnées.

**Hypothèse vérifiable.** Examiner ultérieurement comment les profils se rapprochent, ou non, de leur référence locale lorsque les décalages diminuent.
Une différence descriptive ne démontre ni cause des refus, covariance correcte ou précision instrumentale.
Garder les quatre problèmes S22/S23, leurs groupes, références, centres, fonds, poids, masques, bornes et décisions historiques.

**Grilles fixées avant nouveaux coûts.** Réduire tous les décalages S22 par 1/2, 1/4, 1/8 et 1/16, dans cet ordre.
Les pas deviennent 0.125, 0.0625, 0.03125 et 0.015625 pixel ; conserver cinq positions par axe et tous les signes.
Chaque niveau contient 100 états : deux rôles, deux groupes et 25 cellules chacun.
Le protocole décrit 400 états futurs, dont 16 zéros et 384 non-zéros ; aucun n’est exécuté maintenant.
Les positions répétées entre niveaux restent explicitement identifiées, sans être déclarées indépendantes ou nouvelles observations.
Ne choisir aucune direction ou valeur d’après sa concordance avec GN.

**Préparation JSON seulement.** Nouveau lecteur standard-library `examples/prepare_small_displacement_trial.py`.
Commande `prepare ANALYSIS --expected-analysis-sha HEX --output OUT` depuis l’analyse S23 complète et ses JSON pinés.
Valider schéma, intégrité, provenance, 100 états, rôles, groupes, grille et classes ; lire les références JSON, jamais leurs images.
Ne charger aucun ancien pilote, moteur, lecteur FITS ou bibliothèque numérique.
Conserver les inconnues et les prérequis historiques ; refuser les substitutions et registres incomplets.
Calculer seulement les décalages proposés et leurs descriptions héritées, multipliées par le facteur déclaré.
La prédiction GN est multipliée par le carré du facteur ; c’est une prévision algébrique, pas une nouvelle mesure.
Toutes les nouvelles valeurs observées et tous les rapports observé/prédit restent inconnus avec raison `not_executed`.
Aucune inversion de covariance, optimisation, évaluation PRF, gradient, corrélation ou seuil de localité nouveau.

**Contrat d’un futur essai distinct, non autorisé par cette préparation.**
Repartir des nuisances originales à chaque cellule, sans départ voisin ou zéro réoptimisé.
Conserver le résidu S16, l’adaptateur rho S19, TRF/BVLS, tolérances, budgets et paramètres historiques.
Prévoir pour chaque niveau et rôle une phase zéro de deux groupes, puis 48 autres cellules après réussite.
Reconstruire Q0 et vérifier bilatéralement les deux zéros au repère historique 1e-6, égalité incluse.
Une baisse hors repère bloque aussi la suite ; conserver les raisons sans réglage, autre témoin ou reprise scientifique.
Prévoir au maximum 400 nouveaux ajustements et 16 décodages natifs, un par phase, si un futur mandat les autorise.
Ce budget conserve les répétitions pour vérifier le déroulement ; il ne revendique pas 400 positions distinctes.
Les anciens pilotes gardent leurs restrictions ; un futur exécuteur distinct exige un nouveau plan publié avant code.
Les prévisions ne suffisent pas à annoncer la qualification d’une mesure ou la réussite de cet essai futur.

**Produits et limites.** `protocol.json`, `report.md` FR/EN et `grids.svg`, dans un dossier neuf.
`execution_authorized` reste faux ; tous les compteurs de fit, décodage, PRF et gradient restent à zéro.
Code 0 signifie protocole complet vérifié ; code 2 signale erreur ou sortie incomplète.
Vérifier les entrées et le source après publication ; invalider une sortie après modification tardive.
Tout futur bilan conservera l’ensemble des états, coûts relatifs propres, prérequis, arrêts et bornes, sans meilleure cellule choisie.
Un rapport inconnu reste inconnu ; aucun nouveau domaine quadratique ou seuil d’admission n’est fixé dans S24.

**Attributions et critères de fin.**

- [x] TS2D24-01 — Coordinateur : plan FR/EN publié, sélection JSON et empreintes privées fixées.
- [x] TS2D24-02 — Agent scientifique : seul `examples/prepare_small_displacement_trial.py`, GPL et commentaires/docstrings FR/EN.
- [x] TS2D24-03 — Agent vérification : seul `tests/test_small_displacement_trial.py`, cas fictifs, inconnues, doublons, intégrité tardive et revues privées.
- [x] TS2D24-04 — Agent documentaire : `docs/PREPARER-PETITS-DEPLACEMENTS-T1.md`, miroir anglais, chapitre 93 FR/EN, `docs/images/petits-deplacements-t1.svg` décrit.
- [x] TS2D24-05 — Coordinateur : tests propres, source publié, préparation fictive puis réelle surveillées, bilan et SemVer 0.17.0-alpha.28 / 0.17.0a28.
- [x] TS2D24-06 — Coordinateur : revues, confidentialité, MD et tutoriel illustré FR/EN, publication et intégration par PR.

Préserver 92 chapitres et toutes les sources/mesures historiques ; aucune nouvelle donnée réelle publique.
Copies locales C: seulement ; sans USB, D:, catalogue ou réseau d’analyse ; nouveaux détails et protocoles réels privés.
Budget par phase : 600 secondes, pic < 4 Gio, RAM libre > 1 Gio, C: libre > 3 Gio ; surveiller le processus réel.
Collecter chaque fin avant sa dépendante. Aucune image analysée, grande fouille, nouvelle commande `gar`, tag ou release.
Respecter les règles de rédaction ; ne prétendre ni conformité globale, compréhension mesurée ou essai débutant.
Contrôler le quota entre étapes ; arrêter au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan vérifié du 23 décembre 2026 — `0.17.0-alpha.28`.**
Plan `e8c70c1`, puis sources `bf079a7`, publiés et vérifiés avant leurs étapes dépendantes.
La copie propre contient 852 fichiers Git ; 16 FITS publics sont exclus avant lecture de leur contenu.
Les 36 tests propres réussissent, après renforcement de la couverture et des contrôles avant toute préparation sélectionnée.
La lecture ne conserve pas tous les grands JSON simultanément ; les empreintes restent vérifiées.
Le cas fictif propose 400 états futurs : 16 zéros et 384 autres cellules.
Il contient 292 clés distinctes (rôle, groupe, dx, dy), soit 73 par problème, et 108 occurrences répétées.
Ce ne sont ni 292 positions célestes observées ni des observations indépendantes.
Les nouvelles valeurs observées et leurs rapports restent inconnus avec raison `not_executed`.
Les protocoles fictif et réel sont préparés ; leurs futures exécutions restent non autorisées.
Les nouveaux protocoles, prévisions et détails réels restent privés ; les revues internes ne signalent aucun blocage.
Ces revues ne constituent pas une validation scientifique externe.
Aucun fit, décodage, PRF, gradient ou covariance nouveau ; aucune image ou bibliothèque numérique chargée.
Le guide et le chapitre 93 sont illustrés FR/EN ; les 92 chapitres antérieurs gardent leurs octets.
Les sources, seuils, centres, références et refus historiques sont préservés.
Un prochain mandat et un nouvel exécuteur distinct seraient nécessaires pour réaliser l’essai préparé.

## T1-S2D-23 — décrire l’échelle des déplacements depuis les rapports

**Mandat de continuation du 23 décembre 2026.** Préparer l’hypothèse de localité après S22, sans nouvelle lecture d’image.
Publier ce plan avant code, puis publier et vérifier les sources avant l’analyse sélectionnée.

**Question.** La grille fixe représente-t-elle les mêmes distances relativement aux références propres des quatre problèmes ?
La comparaison est exploratoire et connue ; elle ne démontre pas une cause des refus.

**Contrat JSON seulement.** Lire les plans et comparaisons S22 fictif puis réel, avec empreintes attendues explicites.
Vérifier leurs schémas, états, rôles, groupes, grille, sources communes et empreintes JSON conservées avant calcul.
Vérifier les résumés cités et leurs cellules par rapport aux paires ; refuser une substitution ou une sortie incomplète.
Ne charger aucun ancien pilote ou moteur ; ne pas contourner leurs portes de version.
Conserver les 50 paires et les 100 états de chaque comparaison, sans classement ou sélection favorable.
Pour chaque état, conserver le décalage, le coût relatif propre, les bornes, diagnostics et prérequis historiques.
Décrire trois échelles : distance native ; déplacement relatif aux largeurs par axe ; distance formelle sqrt(prediction_GN/I).
Cette dernière reprend uniquement la prédiction et l’inflation I déjà enregistrées ; aucune covariance n’est calculée ou inversée.
Si une valeur manque ou si ses prérequis échouent, conserver une inconnue avec sa raison, jamais zéro inventé.
Le rapport observé/prédit reste inconnu au centre ou si la prédiction n’est pas strictement positive.
Comparer descriptivement les mêmes rayons carrés fixés par la grille : 0, 0.0625, 0.125, 0.25, 0.3125, 0.5 pixels carrés.
Aucun seuil nouveau de localité, corrélation ajustée, nouvelle grille, centre choisi, fit, gradient ou évaluation PRF.
Une distance formelle n’est ni une probabilité ni une incertitude instrumentale validée.

**Sorties.** `analysis.json`, `report.md` FR/EN et `scales.svg`, produits dans un dossier neuf.
Une commande distincte `analyze PLAN --expected-plan-sha HEX --comparison FILE --expected-comparison-sha HEX --output OUT`.
Code 0 : registre complet et vérifié ; code 2 : erreur ou sortie incomplète, jamais succès scientifique implicite.
Recontrôler les entrées et le pilote après publication ; invalider une sortie après une modification tardive.

**Attributions et critères.**

- [x] TS2D23-01 — Coordinateur : plan bilingue, publication vérifiée et empreintes privées avant analyse.
- [x] TS2D23-02 — Agent scientifique : `examples/describe_stellar_locality.py`, bibliothèque standard, avis GPL et commentaires FR/EN.
- [x] TS2D23-03 — Agent vérification : `tests/test_stellar_locality.py`, entrées fictives, erreurs, inconnues, intégrité tardive et revue JSON privée.
- [x] TS2D23-04 — Agent documentaire : guide `docs/DECRIRE-ECHELLES-T1.md`, miroir anglais, chapitre 92 FR/EN, schéma SVG décrit.
- [x] TS2D23-05 — Coordinateur : tests propres, sources publiées avant analyses fictive et réelle, aucune lecture FITS ou import numérique.
- [x] TS2D23-06 — Coordinateur : bilan privé, statut public générique, SemVer 0.17.0-alpha.27 / 0.17.0a27, MD et PR vérifiés.

Préserver les 91 chapitres précédents, les moteurs, paramètres, seuils, résultats, covariances et refus historiques.
Copies locales C: seulement ; aucun USB, D:, catalogue ou réseau d’analyse. Nouveaux résultats réels privés.
Surveiller chaque processus : 600 secondes, pic inférieur à 4 Gio, RAM libre supérieure à 1 Gio, C: libre supérieur à 3 Gio.
Collecter la fin de chaque phase avant sa dépendante. Aucune nouvelle analyse d’image ou grande fouille autorisée par cette préparation.
Limiter la publication aux exemples fictifs, au statut général réel et aux limites ; aucune conformité ou expérience débutante inventée.
Contrôler le quota entre étapes ; arrêt au premier point sûr à 50 % restant, sans consommation artificielle.

**Bilan vérifié du 23 décembre 2026 — `0.17.0-alpha.27`.**
Plan `13bbdc8`, puis sources `d4e573d`, publiés et vérifiés avant leurs étapes dépendantes.
La copie propre contient 847 fichiers Git ; 16 FITS publics sont exclus avant lecture de leur contenu.
Les 43 tests passent dès la première exécution et sur la copie propre.
L’exemple fictif conserve 100 états, 50 paires et 24 classes prédéfinies.
Il conserve 96 rapports connus et quatre rapports centraux inconnus, avec raisons explicites.
Les analyses fictive et réelle sont complètes ; les nouveaux détails réels restent privés.
Les revues internes ne signalent aucun blocage logiciel ; elles ne constituent pas une validation scientifique externe.
Aucun ajustement, pixel, gradient, PRF ou covariance nouveau ; aucun ancien moteur ou import numérique exécuté.
Le guide et le chapitre 92 sont illustrés FR/EN ; les 91 chapitres antérieurs sont préservés.
Les sources, paramètres, seuils, covariances et décisions historiques restent inchangés.
Cette préparation descriptive ne démontre aucune cause unique ou précision instrumentale.
Tout essai à déplacements plus petits exige un protocole préalable distinct ; aucun traitement général n’est lancé.

## T1-S2D-22 — comparer les refus à un témoin historique accepté

**Mandat du 22 décembre 2026.** Comparer dans la même copie locale, sans USB ; publier et vérifier ce plan avant code.
Départ : PR #67, version 0.17.0-alpha.25 ; les refus et les résultats S21 sont conservés.

**Choix avant calcul.** Parcourir les profils D10 dans leur ordre enregistré, sans classement nouveau par luminosité ou résultat.
Choisir le premier dont les primaires sont `accepted=True` / `status accepted` dans les groupes 00 et 01.
Le manifeste privé fixe ce témoin, son guide et ses deux baselines avant toute nouvelle lecture FITS ou optimisation.
Garder les deux refus S21 comme références, sans les refaire ni les renommer acceptés.
Même pose, même copie, mêmes groupes, même grille ; chaque source garde ses propres pixels, guide, masque, fond et poids historiques.
Le choix admis signifie accepté par les anciennes règles, pas une position vraie ou une qualification instrumentale.

**Nouveau contrat.** Ajouter `examples/compare_accepted_stellar_witness.py`, sans modifier S15/S16/S19/S20/S21 ou `gar` fonctionnel.
Réutiliser seulement les primitives numériques et lecteurs de métadonnées compatibles ; ne pas contourner les portes S21 réservées aux refusés.
Ni changement de global, statut historique, seuil, borne, pas, covariance, pondération ou sélection de pixels.
Preuve fonctionnelle actuelle 26 et versions historiques 15 / 25 expliquées uniquement en mémoire par `S15._version_proof`.
Ne jamais écrire ou exécuter les octets normalisés ; vérifier les chemins `gar` / Pillow réellement chargés.
Vérifier les sources et JSON S21, l’inventaire D10, la référence de copie et la sélection du témoin avant pixels.
Les reçus anciens restent datés et non requalifiés ; les sources à version figée ne sont pas modifiées.

**Essai réel borné.** Deux zéros bilatéraux, puis 48 cellules témoin : 50 nouveaux ajustements maximum.
Grille 5 × 5 : [-0.5,-0.25,0,0.25,0.5] pixels, ordre 00 puis 01, dx extérieur puis dy intérieur croissants.
Repartir des nuisances originales de chaque baseline ; aucun départ voisin, zéro réoptimisé ou meilleure position choisie.
Même résidu S16 et adaptateur rho S19 : pas absolu rho 1e-4, règles log historiques, signe/bornes SciPy et six appels réels/Jacobien.
TRF/BVLS, tolérances, budgets, modèle et degrés de liberté historiques restent inchangés.
Reconstruire Q0, puis vérifier le coût zéro : abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6, égalité incluse, dans les deux sens.
Une baisse hors repère bloque aussi 48 cellules ; garder la frontière, les diagnostics et les raisons sans nouveau réglage ou retry.
Un seul décodage natif de la copie par phase réelle, deux au total ; aucun autre FITS, archive, requête ou écriture D:.

**Vues explicatives privées.** Dans le décodage du zéro témoin, conserver les valeurs natives des quatre baselines : deux refus et deux témoins.
Produire données/modèle fixe/résidu à partir de ces baselines, avec quatre évaluations PRF fixes supplémentaires maximum, sans nouvel ajustement.
Employer les primitives PRF/design historiques, mêmes fonds/proxies propres à chaque source ; conserver parité, masque et coordonnées natives.
Aucun dématriçage, retournement, interpolation ou modification des pixels d’analyse.
Rendre seulement ces valeurs conservées, sans relire le FITS ; mêmes échelles d’affichage déterministes entre cas comparés.
Distinguer ces transformations d’affichage du calcul scientifique ; toute information non disponible reste explicite.
Les vues, nombres et rapports réels restent privés ; aucune nouvelle image réelle publiée.

**Comparer sans conclure trop tôt.** Réutiliser les cinquante états S21 rejetés et les nouveaux états du témoin, appariés par groupe/décalage.
Garder Q0 et Cc propres à chaque baseline ; séparer Q fixe, projection initiale et forme réajustée.
Comparer profils, résidus, bornes actives, diagnostics et GN local seulement quand ses prérequis existent.
Ne pas comparer directement les coûts absolus comme si luminosités, fonds et bruits étaient identiques.
Un comportement partagé orienterait vers une limite commune ; une différence orienterait vers ces sources, sans établir une cause unique.
Aucune nouvelle covariance, précision absolue, probabilité, identité, réadmission ou généralisation de performance.
Une porte échouée conserve des paires inconnues, jamais des zéros inventés ou une validation partielle masquée.

**Démonstration et phases.** Générer une image fictive distincte contenant deux zones, quatre baselines réellement calculées et un reçu propre.
Ne pas fabriquer de reçu historique D10/S21 ou forcer une décision acceptée/refusée dans la démonstration.
Comparer deux zones fictives sans prétendre reproduire les refus réels ; 100 cellules fictives maximum, plus quatre fits initiaux.
Préparation JSON seule ; phases zero/profile/summarize séparées par rôle, puis comparaison purement JSON.
Sur données réelles, le rôle référence ne lance aucun fit : il exige les reçus S21 déjà conservés.
Pour un résultat incomplet ou une frontière, code `2` et états calculés/restants/bloqués ; code `0` signifie registre complet, pas qualification.
Tests fictifs hors sélection : choix déterministe, absence de vrai FITS avant portes, provenance 26 → 15 / 25, rôles et statuts inchangés.
Tester sceaux, frontières améliorées, diagnostics absents, publication tardive invalidée, deux décodages maximum et vues sans nouveau fit.
Publier/sceller source, tests et environnement avant les essais ; aucune adaptation après le début du réservé.

**Attributions.**

- [x] TS2D22-01 — Coordinateur : sélection privée, plan FR/EN, empreintes, ressources et publication vérifiée.
- [x] TS2D22-02 — Agent scientifique : seul `examples/compare_accepted_stellar_witness.py`, avis GPL et explications utiles FR/EN.
- [x] TS2D22-03 — Agent vérification : seul `tests/test_accepted_stellar_witness.py`, fixtures fictives, revues et preuves privées.
- [x] TS2D22-04 — Agent documentaire : `docs/COMPARER-TEMOIN-ACCEPTE-T1.md`, miroir anglais, chapitre 91 FR/EN, `docs/images/temoin-accepte-t1.svg` décrit.
- [x] TS2D22-05 — Coordinateur : SemVer `0.17.0-alpha.26` / `0.17.0a26`, copie propre sans FITS, démonstration puis essai réel surveillés séquentiellement.
- [x] TS2D22-06 — Coordinateur : bilan privé comparatif, statut public générique, MD/tutoriel illustré FR/EN, publication et PR après revue.

Préserver 90 chapitres ; appliquer les règles de rédaction et garder les exemples publics entièrement fictifs.
Surveiller le PID réel : 600 secondes par phase, avec un pic < 4 Gio.
Garder une RAM libre > 1 Gio et C: libre > 3 Gio ; préparer les parents avant lancement.
Seul le statut général et les limites de la comparaison réelle sont publiables ; aucun nombre ou média réel nouveau.
Pas de nouvelle commande gar, tag ou release ; manuel DITA inchangé si CLI gar inchangée.
Contrôler le quota entre étapes et arrêter au point sûr à 50 % restant, sans consommation artificielle.

**Interface prévue avant code.**
`demo --output OUT`.
`prepare MANIFEST --expected-manifest-sha HEX [--s21-plan PLAN --expected-s21-plan-sha HEX --s21-summary SUMMARY --expected-s21-summary-sha HEX] --output OUT`.
Les quatre options S21 sont obligatoires pour le réel et absentes pour la démonstration.
`zero PLAN --expected-plan-sha HEX --role reference|witness --output OUT`.
`profile PLAN --expected-plan-sha HEX --role reference|witness --zero ZERO --output OUT`.
`summarize PLAN --expected-plan-sha HEX --role reference|witness --zero ZERO [--profile PROFILE] --output OUT`.
`compare PLAN --expected-plan-sha HEX --reference SUMMARY --witness SUMMARY --output OUT`.
Sur réel, zero/profile avec rôle reference sont refusés avant pixels ; summarize reference relit seulement les reçus S21 existants.
La comparaison vérifie les empreintes, plans, rôles, références et phases scellées des deux résumés avant toute comparaison.
Aucun nouveau nom d’option ou réglage n’est choisi d’après les résultats.

**Bilan vérifié du 22 décembre 2026 — `0.17.0-alpha.26`.**
Le plan `461981e` et les sources `ac17aee` ont été publiés et vérifiés avant leurs étapes dépendantes.
La copie propre contient 842 fichiers Git ; 16 FITS publics ont été exclus avant lecture de leur contenu.
Les 28 tests propres réussissent ; les trois erreurs initiales des exemples de tests et leurs corrections antérieures aux essais sont conservées.
La démonstration calcule quatre références initiales et cent cellules fictives, appariées en cinquante couples.
Ses quatre références sont acceptées sans statut forcé ; elle ne reproduit pas les refus réels.
Ses quatre portes passent, sans borne active ; les 96 écarts non nuls sont positifs.
Un résumé fictif a été lancé avant collecte finale du profil ; les deux sorties sont valides et leurs sceaux revérifiés.
Le journal conserve cet incident ; aucun ajustement, décodage ou essai scientifique supplémentaire n’a été lancé.
La comparaison réelle bornée est terminée ; les anciens refus et les nouveaux détails réels restent préservés et privés.
Deux revues internes des reçus ne trouvent aucun blocage logiciel ; elles ne constituent pas une validation scientifique indépendante.
Les phases respectent les budgets observés ; les gardes Python ne constituent pas une isolation complète du système.
Le guide FR/EN et le chapitre 91 sont illustrés ; les 90 chapitres antérieurs gardent leurs octets.
Aucune précision absolue, cause unique, admission réelle ou performance générale n’est qualifiée.
La prochaine étape demande une hypothèse vérifiable et un nouveau plan ; aucun traitement général n’est lancé.

## T1-S2D-21 — essai H2 limité aux deux primaires réels historiques

**Mandat du 21 décembre 2026.** Essai explicitement autorisé sur les seules copies locales, sans USB.
Publier et vérifier ce plan avant tout code ; départ PR #66, version 0.17.0-alpha.24.

**Sélection.** Reprendre exactement le manifeste privé S15 et ses deux primaires, leurs baselines D10 et leur unique copie FITS locale.
Aucun autre fichier, groupe, variante, guide ou séance ; aucun parcours d’archives, catalogue, réseau astronomique ou écriture D:.
Vérifier manifeste, rapport S15, histoire D10, copie et sources par empreintes ; garder les chemins et nombres réels privés.
La préparation lit seulement les JSON ; ni ouverture ni empreinte FITS avant ses portes.
Conserver les moteurs, seuils, résultats, centres, poids, masques, médianes, proxies et covariances historiques.

**Calcul.** Nouveau pilote `examples/profile_real_stellar_rho.py`, sans modifier S15/S16/S19/S20, D7 ou PRF.
Réutiliser exactement le résidu S16 et l’adaptateur rho S19 épinglés, dans un espace moteur copié.
Même pas nominal rho 1e-4, règles log historiques, signe et ajustements SciPy, six vrais résidus par Jacobien.
Départ original de baseline pour chaque cellule ; jamais un zéro ajusté ou une cellule voisine.
Deux zéros bilatéraux avant 48 cellules.
Chaque primaire utilise la grille 5 × 5 [-0.5,-0.25,0,0.25,0.5] pixels ; 50 ajustements réels maximum.
Comparer Q reconstruit et Q zéro à Q0 historique : abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6, égalité incluse.
Une baisse hors repère bloque aussi les 48 cellules ; conserver coûts signés, diagnostics, raisons et non-traités.
Ne pas remplacer Q0, Cc ou I=max(1,Q0/(N-9)), ni réadmettre les anciennes mesures refusées.
Un échec de porte clôt cet essai sans correction scientifique, nouveau pas ou répétition des ajustements.
Conserver les échecs numériques ordinaires ; un incident de données, source, cache ou ressources arrête la phase.
Reprendre GN seulement si ses prérequis historiques sont établis ; sinon inconnu, sans zéro ou covariance inventés.
Ces surfaces exploratoires ne certifient pas un minimum, une position exacte, un déplacement ou une cause physique.

**Lecteur et version.** Réutiliser les primitives natives S1 intactes et le contexte S15 : BSCALE/BZERO une fois, coordonnées natives globales.
Aucun dématriçage, retournement ou rééchantillonnage. Une décompression/décodage FITS maximum par phase réelle, deux au total.
Ne pas appeler les portes historiques D10 ou S15 figées sur une ancienne version en les contournant.
Construire une preuve actuelle de provenance fonctionnelle ; expliquer uniquement le littéral de version par la fonction pure S15.
Ne jamais écrire ou exécuter les octets normalisés ; vérifier chemins effectifs des modules, bibliothèques et imports supplémentaires épinglés.
Les anciens reçus restent datés et non requalifiés ; tout autre changement fonctionnel bloque avant pixels.

**Phases.** `prepare` fixe les deux problèmes et vérifie les preuves S15/S20 et leurs filiations depuis JSON.
`zero` lit une copie autorisée, exécute et scelle les deux reproductions. `profile` exige ce sceau avant 48 autres cellules.
`summarize` lit les reçus uniquement en bibliothèque standard ; conserver les cinquante états ou la frontière de blocage.
Une sortie incomplète rend `2` et conserve ses raisons ; code `0` signifie registre complet, pas qualification scientifique.
`demo` fournit une expérience fictive distincte avec véritables baselines calculées, sans faux reçu D10 ou vraie image publique.
Tests et démonstration fictifs avant l’essai réel : lecteur, provenance/version, sceaux, porte bilatérale et ordre avant pixels.
Tests couvrant échecs/diagnostics absents, zéro amélioré hors repère, 48 blocages, sorties incomplètes et synthèse sans moteur.
Publier/sceller le code et les tests avant tout essai sélectionné ; aucune adaptation après son début.

**Attributions.**

- [x] TS2D21-01 — Coordinateur : plan, sélection JSON privée, pins, ressources et publication vérifiée.
- [x] TS2D21-02 — Agent scientifique : seul `examples/profile_real_stellar_rho.py`, GPL et commentaires/docstrings FR/EN utiles.
- [x] TS2D21-03 — Agent vérification : seul `tests/test_real_stellar_rho.py`, fixtures fictives et preuves privées.
- [x] TS2D21-04 — Agent documentaire : `docs/ESSAYER-PROFIL-RHO-REEL-T1.md`, miroir anglais, chapitre 90 FR/EN, `docs/images/profil-rho-reel-t1.svg` conceptuel décrit.
- [x] TS2D21-05 — Coordinateur : SemVer `0.17.0-alpha.25` / `0.17.0a25`, environnement et sources scellés, copie propre, phases surveillées séquentielles.
- [x] TS2D21-06 — Coordinateur : revue, bilan privé, MD/tutoriel illustré FR/EN, publication et PR ; ni tag ni release automatique.

Réserver 600 secondes par phase, avec un pic inférieur à 4 Gio.
Garder une RAM libre supérieure à 1 Gio et C: libre supérieur à 3 Gio ; surveiller le vrai PID.
Préparer les parents de sortie avant le processus protégé, sans élargir les droits du calcul.
Conserver les 89 chapitres ; règles de rédaction du projet et limites explicites. Seuls tests et illustrations fictifs publics.
Aucun nouveau résultat numérique ou média réel public ; le bilan public indique seulement l’état et les limites de l’essai.
Le manuel DITA reste inchangé si aucune commande publique gar ne change. Suivre le quota entre phases, arrêt sûr à 50 % restant.

**Précisions avant code.** Imposer l’ordre historique exact des deux groupes 00 puis 01, y compris dans la démonstration fictive.
Le contexte S15 conserve ses deux fonds dans cet ordre ; aucun fond n’est recalculé ou associé à un autre groupe.
La synthèse accepte aussi une porte zéro échouée, avec cellules calculées, zéro restant et 48 cellules bloquées distingués.

**Interface prévue.**
`prepare MANIFEST --expected-manifest-sha HEX --s15 REPORT --expected-s15-sha HEX --s20-plan PLAN --expected-s20-plan-sha HEX --s20-summary SUMMARY --expected-s20-summary-sha HEX --output OUT`.
`demo --output OUT` ; `zero PLAN --expected-plan-sha HEX --output OUT` ; `profile PLAN --expected-plan-sha HEX --zero ZERO --output OUT`.
`summarize PLAN --expected-plan-sha HEX --zero ZERO --profile PROFILE --output OUT`.
Le profil peut rester absent si la porte échoue ; aucune sortie calculée ou convergence inventée.

**Précision de génération fictive.** La commande demo crée uniquement le FITS fictif, son reçu, son manifeste et deux baselines calculées. Les cinquante cellules fictives sont exécutées ensuite, une seule fois, par les phases prepare, zero, profile et summarize surveillées séparément. La génération ne lit aucun JSON sélectionné S20.

**Bilan du 21 décembre 2026.** Plan publié `dbd16e0`, précision `0390b79`, puis code et tests gelés `de6b7ed` avant les essais.
La copie propre passe 28 tests après corrections d’une fixture et des producteurs JSON, avant toute lecture réelle sélectionnée.
La démonstration fictive conserve 50 cellules calculées, 50 diagnostics complets, 1 487 résidus et 198 Jacobiennes.
Ses deux références sont réellement ajustées ; aucun faux rapport D10 ou centre vrai n’est utilisé comme réponse.
L’essai réel limité est complet après ses portes préalables ; les nouveaux rapports, nombres, images et chemins restent privés.
Les phases respectent les gardes et budgets ; sources, seuils, centres, coefficients initiaux et anciens résultats sont conservés.
Ce diagnostic ne réadmet aucune mesure et ne qualifie ni minimum global, covariance, mouvement, identité ou précision instrumentale.
Tutoriel90 illustré FR/EN, 89 chapitres préservés ; version 0.17.0-alpha.25 / 0.17.0a25, revue et intégration par PR.
Aucun USB, catalogue, nouvelle commande gar, tag ou release. Les limites et données fictives publiques restent explicitement distinguées.

## T1-S2D-20 — cartographier le centre fictif avec le profil rho séparé

**Bilan du 21 décembre 2026 — calculs complets.** Les quatre lots et la synthèse terminent avec code 0.
Les 16 zéros conservés et les 384 autres cellules donnent 400 états calculés, 400 diagnostics complets et 14 548 résidus.
Les nouvelles phases utilisent le lanceur v2 sans déclencher de garde ; le premier arrêt historique reste conservé séparément.
Comparaison appariée à S16 : 19 coûts plus faibles au-delà du repère, 381 accords, aucune hausse ou défaillance.
Les 384 différences non nulles Q−Q0 restent positives ; les seize écarts centraux restent sous le repère bilatéral.
Les 400 prédictions Gauss–Newton sont disponibles comme références locales, sans Hessien exact ou nouveau minimum certifié.
Les 14 tests propres restent ceux du code gelé, après complément d’une fixture ; aucun seuil ou moteur ancien modifié.
Le tutoriel FR/EN illustré est actualisé ; revue puis intégration de la PR #66, sans tag ou release.
Ce domaine fictif connu ne qualifie pas les mesures réelles ; aucun FITS, USB, vérité ou catalogue consulté.

Départ : PR #65, commit `eeaa38d`, version `0.17.0-alpha.23`.
**But.** Examiner les seize surfaces H2 fictives avec la règle rho S19, sans autre réglage.
S19 montre que dix-neuf anciennes solutions ne sont pas globales dans ce modèle.
Les avertissements historiques restent conservés ; les nouvelles solutions ne sont pas certifiées minimales.
Ce lot reprend le domaine connu S16. Il ne constitue pas un banc nouveau ou une généralisation.
Priorité : comprendre les limites H2 avant une éventuelle préparation réelle ; aucune donnée réelle ici.

**Sélection figée.** Reprendre le plan et la comparaison S16, leur filiation H14 et les reçus S19 complets.
Conserver les quatre images fictives locales : c0-r0, c0-noiseless, c7-r0, c7-noiseless.
Conserver seize baselines, groupes, guides, pixels natifs, masque, médiane, proxy, poids, fenêtre et rayon.
Conserver la grille [-0.5,-0.25,0,0.25,0.5] en pixels, ordre groupe puis dx extérieur croissant et dy intérieur croissant.
Les seize zéros précèdent quatre lots de 96 cellules non nulles ; ils font partie des 400 ajustements maximum.
Chaque cellule repart des nuisances originales de sa baseline, jamais du zéro ajusté ou d’une cellule voisine.
Aucune nouvelle image, génération, vérité lue ou hachée, FITS, USB, requête astronomique ou écriture D:.

**Mécanisme conservé.** Nouveau fichier `examples/profile_stellar_rho_information.py`, sans modification des sources S16 ou S19.
Épingler S19 SHA b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0 et toute sa filiation.
Utiliser exactement son adaptateur rho_absolute dans un namespace moteur copié fourni à la fonction S16 inchangée.
Ni global parent, argument historique, seuil, ancien résultat, recette ou covariance n’est modifié.
Garder deux règles log historiques, magnitude rho 1e-4, signe SciPy, bornes et six vrais appels par Jacobien.
Le cache par ajustement fournit seulement un f0 réellement évalué au même point float64 ; aucun appel supprimé ou ajouté implicitement.
TRF, BVLS, modèle, tolérances et budgets restent ceux de S16/S19.
Conserver les diagnostics disponibles, y compris non-convergence, champs absents, bornes et raisons ; aucun succès inventé.
Une modification du mécanisme exige de nouveaux témoins avant les 400 cellules, jamais une adaptation silencieuse.

**Porte bilatérale des seize zéros.** Vérifier Q reconstruit à coefficients historiques et Q final zéro contre Q0 historique.
Utiliser abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6, égalité incluse, dans les deux sens.
Le plancher 1 concerne les coûts faibles ; ce repère n’est pas une précision instrumentale.
Conserver Q0, Q reconstruit, Q fixe, Q projection initiale, Q final, différences signées, états et diagnostics.
Une baisse hors repère constitue aussi une porte échouée ; conserver sa valeur, sans adopter une nouvelle baseline.
Un échec ou incident bloque les 384 cellules avec raisons ; conserver les zéros terminés et non traités.
Sceller les seize reproductions avant toute cellule non nulle ; aucune substitution de Q0, Cc ou du facteur I.

**Phases séparées.** Préparer depuis les seuls JSON épinglés, avec sources, sélection, anciens 400 résultats et preuves S19 vérifiés.
`zero` exécute la porte ; `profile` accepte un seul indice image 0..3 et exige le sceau global.
`summarize` relit seulement les reçus scellés, sans moteur numérique ou pixels.
Chaque sortie utilise un dossier neuf ; un produit incomplet rend un code d’échec et garde sa preuve.
Les échecs numériques ordinaires sont conservés ; un incident de source, données, cache ou ressources arrête la phase.
Les cellules restantes gardent leur raison, sans retry, autre départ, pas de secours ou choix d’un cas favorable.

**Bilan descriptif.** Conserver les 400 états et différences appariées à S16, avec les mêmes identifiants.
Distinguer Q fixe, projection linéaire initiale et Q final ; ne pas confondre leur baisse.
Réutiliser uniquement la prédiction Gauss–Newton locale S16 là où ses prérequis sont établis ; sinon, indiquer inconnu.
Garder Q0, bloc marginal Cc et I=max(1,Q0/(N-9)) historiques, sans nouvelle covariance ou probabilité.
Les surfaces restent conditionnelles aux arrêts reçus ; aucun minimum global, meilleure position, admission ou cause physique n’est certifié.
H2 réel et la grande fouille restent différés ; toute généralisation exige un banc nouveau déclaré avant analyse.

**Attributions et critères.** Publier et vérifier ce plan avant le code.

- [x] TS2D20-01 — Coordinateur : sélection JSON, pins, budgets, publication et vérification du plan.
- [x] TS2D20-02 — Agent scientifique : seul `examples/profile_stellar_rho_information.py`, GPL et explications utiles FR/EN.
- [x] TS2D20-03 — Agent vérification : seul `tests/test_stellar_rho_information.py`, fixtures hors sélection, porte bilatérale et échecs conservés.
- [x] TS2D20-04 — Agent documentaire : `docs/CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md`, miroir anglais, chapitre 89 FR/EN et `docs/images/carte-centre-rho-t1.svg` décrit.
- [x] TS2D20-05 — Coordinateur : gel publié, copie propre sans FITS, tests puis phases séquentielles, revue et preuves privées.
- [x] TS2D20-06 — Coordinateur : MD FR/EN, version 0.17.0-alpha.24 / 0.17.0a24, publication et PR après revue.

Préserver les 88 chapitres précédents ; respecter les règles de rédaction et distinguer illustration conceptuelle et résultat mesuré.
Aucune commande gar, tag ou release ajouté ; le manuel DITA reste inchangé si la CLI publique reste identique.
Surveiller le vrai processus : 600 secondes par phase, pic inférieur à 4 Gio, RAM libre supérieure à 1 Gio.
Garder plus de 3 Gio libres sur C: ; vérifier la fin d’une phase avant la suivante.
Contrôler le quota entre étapes ; arrêter au premier point sûr à 50 % restant, sans consommation artificielle.

**Interface expérimentale fixée.**
`prepare S16_PLAN --expected-plan-sha HEX --comparison S16_COMPARISON --expected-comparison-sha HEX --s19-plan S19_PLAN --expected-s19-plan-sha HEX --intervention S19_INTERVENTION --expected-intervention-sha HEX --output OUT`.
`zero PLAN --expected-plan-sha HEX --output OUT`.
`profile PLAN --expected-plan-sha HEX --zero ZERO --image-index 0..3 --output OUT`.
`summarize PLAN --expected-plan-sha HEX --zero ZERO --profiles I0 I1 I2 I3 --output OUT`.
Vérifier aussi le plan S19, les vingt témoins scellés, les vingt interventions et leur filiation avant pixels.
Une synthèse complète rend 0 même avec échecs numériques déclarés ; une porte ou publication incomplète rend 2.
Aucun résultat ancien non validé ne devient une référence silencieuse.

**Précision d’orchestration, avant les profils.** Les 16 zéros sont complets et scellés.
Le premier lancement `profile-i0` s’arrête avant pixels et ajustements : la garde refuse la création du dossier parent non préparé.
Conserver ce journal, son code 2 et l’unique refus d’écriture ; aucune cellule non nulle n’a été calculée.
Le coordinateur prépare uniquement le parent de sortie local explicitement prévu, sans élargir les droits du processus de calcul.
Un lanceur privé distinct et une révision de gel publiée utiliseront des journaux neufs ; les anciens helpers restent intacts.
Sources, paramètres, entrées, budgets et seize zéros restent inchangés ; aucune répétition d’un ajustement scientifique.
Vérifier le quota avant la reprise ; si la limite est atteinte, publier ce point de reprise sans lancer les 384 cellules.

**Point de reprise S20, 17 décembre 2026.** Les sources et tests sont gelés au commit `9ceeee5`.
La copie propre passe 14 tests après ajout du champ manquant d’un exemple de test, sans modification du code scientifique.
La première passe comptait huit réussites et six erreurs du même exemple ; les six tests ciblés réussissent ensuite.
La préparation et les seize zéros terminent avec code 0 : 256 résidus, seize diagnostics complets, accords bilatéraux.
L’écart normalisé maximal des zéros vaut environ `1.4390475e-10`, sous le repère `1e-6`.
Le premier lot s’arrête avec code 2 avant pixels et ajustements, lors de la création du parent de sortie non préparé.
Cette erreur de coordination et son journal restent conservés ; aucune cellule non nulle n’a été calculée ou rejouée.
Le parent est préparé et un lanceur privé distinct est scellé après la clarification `20f7ec5`, sans élargissement des droits.
Ce lanceur corrigé n’a pas été exécuté : le compteur atteint 50 % restant au point sûr.
Les 384 cellules et la synthèse restent non exécutées ; chacune conserve sa raison dans le registre privé de reprise.
Le [guide illustré](docs/CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) distingue les opérations vérifiées et les commandes encore prévues.
La version `0.17.0-alpha.24` reste sur une branche de travail avec demande d’intégration en brouillon ; `main` conserve `0.17.0-alpha.23`.
Les tâches 05 et 06 restent ouvertes ; aucune carte complète, généralisation, nouvelle covariance ou qualification réelle n’est annoncée.

**Reprise du 21 décembre 2026.** Reprendre les quatre lots et la synthèse avec le lanceur v2 déjà scellé. Vérifier sources, environnement et preuves avant lancement. Conserver les seize zéros et le premier arrêt de garde. Publier le bilan FR/EN après revue ; aucune nouvelle règle scientifique ou donnée réelle.

## T1-S2D-19 — changer seulement le pas de rho dans un essai séparé

Mission autonome : poursuivre les travaux utiles au premier point sûr à 50 % de quota restant.
Départ : PR #64 (`c5b7c16`), version `0.17.0-alpha.22`. Publier et vérifier ce plan avant le code.
S18 reproduit les dérivées historiques et montre un contraste de pas sur rho dans dix-neuf cas fictifs connus.
Cela ne démontre pas la cause des arrêts. Tester une intervention bornée, sans modifier une ancienne source ou recette.
Conserver les vingt IDs S17/S18, leur ordre et les trois images fictives locales ; aucun nouveau point choisi.
Il s’agit d’un essai explicatif sur cas connus, pas d’une validation réservée indépendante ou d’une mesure de performance.

**Périmètre.** Vingt témoins d’adaptateur puis vingt interventions, au maximum quarante ajustements de nuisances.
Reprendre pour les deux variantes les nuisances initiales originales S16, jamais le résultat du témoin ou le x final S17.
Centre imposé, guide, fenêtre, rayon, masque, parité, pixels, médiane, proxy, modèle, BVLS, bornes et tolérances restent fixes.
Aucun centre libre, optimisation depuis un meilleur point, nouvelle covariance, seuil, réadmission ou changement de l’ancien moteur.
Aucune génération, nouvelle image, lecture/empreinte de vérité, FITS, donnée réelle, USB, catalogue ou écriture D:.
Les anciennes mesures, les 400 cellules S16, vingt traces S17 et audit S18 restent conservés.

**Nouveau profil distinct.** Ajouter seulement `examples/probe_stellar_rho_step.py` pour cette expérience, sans modifier S16/H14/D7/PRF, S17 ou S18.
Épingler S16 `610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37`, S17 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae` et S18 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
Passer un namespace moteur copié à la fonction S16 inchangée `_fit_profile_cell` ; ne changer aucun global du parent.
Son relais `least_squares` transmet l’appel au véritable TRF original avec un Jacobien callable séparé.
Le résidu transmis au TRF est enveloppé seulement pour garder les valeurs réellement calculées, sans les changer ou supprimer un appel.
Ce cache est neuf pour chaque ajustement. Il ne sert qu’à fournir le f0 d’un Jacobien au même point float64 exact.
Un f0 absent, non fini ou pour un autre point provoque un incident ; aucun appel implicite de remplacement.
Les six évaluations de stencil sont de vrais appels au même résidu ; ne jamais les remplacer par une valeur du cache.
La préparation initiale et la réévaluation finale habituelles S16 restent inchangées.

**Témoin d’adaptateur.** Son callable utilise `approx_derivative`, méthode trois points, pas relatif `1e-4`, f0 réel fourni et bornes historiques.
Tous les arguments TRF restent identiques, sauf la forme callable du même calcul de Jacobien et le relais de lecture du résidu.
Vérifier six appels résiduels par Jacobien, sans nouveau calcul de f0.
Reproduire chacun des vingt dictionnaires complets des phases S16 originales : `1e-10` relatif sur flottants finis, égalité incluse.
Structures, types, compteurs entiers, raisons, statuts et absences restent exacts ; aucune projection silencieuse.
Écrire/sceller la porte globale des vingt témoins avant toute intervention ; un désaccord bloque les vingt interventions avec sa raison.
Les traces d’arrêt du témoin sont conservées séparément ; elles ne remplacent pas les anciens champs.

**Intervention unique sur rho.** Fixer le pas nominal absolu `1e-4` sur rho pour ce nouveau test seulement.
Ce choix reprend la taille déjà employée par les dérivées centrées historiques sur ce paramètre ; ce n’est pas le meilleur pas retenu dans S18.
Les deux log-largeurs gardent exactement leur règle de pas relative historique.
Réutiliser le SciPy `1.18.1` épinglé pour calculer les pas relatifs originaux ; remplacer seulement la magnitude de la composante rho.
Préserver le signe du pas historique sur rho ; à zéro, garder la convention de signe du SciPy épinglé.
Passer ce vecteur mixte à `approx_derivative` trois points, avec le f0 déjà calculé et les mêmes bornes.
Conserver l’ajustement aux bornes de SciPy, central ou unilatéral, et enregistrer les points et séparations réellement utilisés.
Aucun clipping manuel, repli vers une autre taille, choix selon le résultat, autre départ ou autre modèle.
Les paramètres `method=trf`, `x_scale=jac`, perte linéaire, tolérances `1e-8`, `max_nfev=300` et budget de 4000 résidus restent inchangés.
Le `diff_step` historique transmis au TRF reste enregistré ; le callable explicite définit la règle mixte dans la nouvelle variante.
Enregistrer par Jacobien son point, f0 utilisé, pas demandés/effectifs, six points évalués et preuve des deux règles de log-colonnes inchangées.
Les comparaisons numériques hors sélection doivent vérifier l’identité des deux colonnes historiques aux mêmes points.
Ne pas annoncer une comparaison à un ancien Jacobien non enregistré sur une nouvelle trajectoire.

**Commandes et portes.** `prepare S18_PLAN --expected-plan-sha HEX --audit AUDIT --expected-audit-sha HEX --output OUT` lit uniquement les JSON.
Vérifier le plan S18, l’audit complet, ses vingt bases/Jacobiennes reproduites, les 80 absolues et la filiation S17/S16/H14 disponible.
Épingler avant pixels les vingt problèmes, résultats originaux, nuisances initiales et trois descripteurs ; aucune substitution.
`controls PLAN --expected-plan-sha HEX --output OUT` exécute les vingt témoins et scelle leur reproduction complète.
`intervene PLAN --expected-plan-sha HEX --controls CONTROLS --output OUT` vérifie ce sceau avant les vingt interventions.
Les deux commandes utilisent des dossiers neufs et gardent leurs vingt lignes demandées, échecs et non-traités avec raisons.
Un échec numérique de traitement n’est ni supprimé ni remplacé par un autre pas ; une absence de diagnostic reste explicite.
Conserver les résultats TRF disponibles, y compris non-convergence, bornes et maximum d’évaluations ; ne pas inventer un succès.
Contrôler `residual_calls=2+nfev+6*njev` quand ces champs existent, et les appels réellement observés par le relais.
En cas d’incident de source, données, cache ou ressources, arrêter plutôt que continuer sur un état douteux.

`summarize INTERVENTION --expected-intervention-sha HEX --output OUT` lit le seul reçu final en bibliothèque standard.
Conserver vingt paires, les coûts, différences signées, bornes, statuts et diagnostics disponibles, sans choisir une nouvelle position.
Pour les coûts finis, utiliser le repère numérique H1 déjà déclaré `1e-6` relatif, égalité incluse, séparé des seuils d’admission.
Classer baisse au-delà du repère, accord dans le repère ou hausse ; les échecs/champs absents restent distincts et inconnus.
Rapporter tous les cas, sans probabilité, précision absolue, minimum global, nouvelle covariance ou identification.
Un coût plus faible au même centre donnerait un contre-exemple au minimum global ancien dans ce modèle, pas une qualification instrumentale.
La preuve reste conditionnelle à cette intervention sur cas connus ; toute généralisation exige un banc nouveau déclaré avant analyse.
H2 réel et grande fouille restent différés ; aucune recette corrective n’est adoptée automatiquement.

**Tests hors sélection.** Fixtures et paramètres distincts ; aucun des quarante ajustements retenus avant publication et gel du code/tests.
Vérifier cache réel sans appel caché, absence/point erroné bloquants, règles des log-colonnes, signe rho nul/non nul et bornes.
Vérifier six appels par Jacobien, reproduction d’un petit témoin natif indépendant, parent inchangé, porte au vingtième cas et conservation des échecs.
Tester les diagnostics non convergés ou absents sans les transformer en zéro, et les deux marqueurs numériques distincts.

- [x] TS2D19-01 — Coordinateur : publier/vérifier le plan, sélection JSON, pins et budgets.
- [x] TS2D19-02 — Agent scientifique : seul `examples/probe_stellar_rho_step.py`, GPL, commentaires/docstrings utiles FR/EN et contrat expérimental séparé.
- [x] TS2D19-03 — Agent vérification : seul `tests/test_stellar_rho_step.py`, contrôles hors sélection et preuves privées.
- [x] TS2D19-04 — Agent documentaire : `docs/ESSAYER-PAS-RHO-T1.md`, miroir `docs/en/`, chapitre 88 FR/EN et `docs/images/pas-rho-t1.svg` décrit. Préserver 87 chapitres et les règles de rédaction ; README concis conservé.
- [x] TS2D19-05 — Coordinateur : publier/sceller code et environnement ; copie propre sans FITS, tests, préparation, témoins puis interventions/synthèse séquentiels. Aucun réglage après début du réservé.
- [x] TS2D19-06 — Coordinateur : bilan et MD FR/EN, SemVer `0.17.0-alpha.23` / `0.17.0a23`, revue, publication, PR et copies propres. Aucune commande `gar`, admission, tag ou release ajoutés.

Budget par phase : 600 secondes, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio et C: libre supérieur à 3 Gio.
Surveiller le véritable processus ; vérifier chaque fin avant la phase dépendante.
Code 0 signifie registre complet, pas convergence de tous les cas ou validation scientifique ; code 2 signale porte/incident/produit incomplet.
Garder stderr avant création de dossier, puis progress/failure et tous les traitements bloqués.
Les appels supplémentaires à l’optimiseur sont uniquement les quarante prévus au maximum ; aucun retry pour consommer du quota ou obtenir une baisse.

**Bilan S19, 17 décembre 2026.** Plan publié `5077441`, puis code et tests gelés `e1cbed4` avant les quarante ajustements.
Les 37 tests réussissent au premier passage, puis dans la copie propre ; aucune correction après essai.
Vingt résultats complets reproduits exactement précèdent vingt interventions, soit 40 TRF et 1102 résidus/BVLS.
Les témoins totalisent 439 résidus et 24 Jacobiennes ; les variantes, 663 résidus et 89 Jacobiennes.
Les dix-neuf cas connus obtiennent un coût plus faible au-delà du repère relatif `1e-6` ; le témoin reste dans ce repère.
Aucune hausse, défaillance, borne active ou absence de diagnostic ; centres imposés et départs conservés.
Les dix-neuf formes évoluent ; les vingt variantes s’arrêtent par `ftol`, avec critère `gtol` non atteint.
Les dix-neuf anciennes solutions ne sont donc pas des minima globaux aux centres imposés.
Ce constat ne prouve aucun nouveau minimum ou cause physique.
Les cinq phases terminent avec code 0, sans incident de garde ; aucun FITS, USB ou vérité lus.
Le [guide bilingue illustré](docs/ESSAYER-PAS-RHO-T1.md) et le chapitre 88 conservent les limites et les 87 chapitres précédents.
Une généralisation demande un banc nouveau déclaré avant analyse ; aucune recette réelle ou réadmission n’est adoptée.

## T1-S2D-18 — auditer les dérivées aux vingt points fixes, sans TRF

Mission autonome : poursuivre les travaux utiles au premier point sûr à 50 % de quota restant.
Départ : PR #63 (`fa08b4c`), version `0.17.0-alpha.21`. Publier et vérifier ce plan avant le code.
Les vingt rejeux S17 concordent exactement avec S16 ; dix-neuf s’arrêtent par `xtol`, sans baisse acceptée.
Le pas relatif nominal sur rho est proche de `1e-15` dans ces dix-neuf cas ; ce constat ne prouve aucune cause.
Tester la sensibilité des dérivées sans changer le modèle, les anciens pas, solveurs, seuils ou résultats.

**Domaine fixe.** Reprendre les vingt IDs S17 dans leur ordre et les trois seules bases fictives conservées.
Utiliser pour chaque cas le vecteur exact `x` reçu par S17, y compris le point final du témoin.
Centre imposé, guide, rayon, masque, sélection, médiane, proxy, BVLS et paramètres historiques restent identiques.
Aucune optimisation non linéaire, nouveau centre libre, meilleur pas choisi, covariance, réadmission ou recette corrigée.
Aucune génération, nouvelle image, lecture/empreinte de vérité, FITS, donnée réelle, USB, catalogue ou écriture D:.
Ce diagnostic sur cas connus n’est ni aveugle ni une mesure de performance générale.

**Source exacte du résidu.** Ajouter `examples/audit_stellar_nuisance_derivatives.py`, sans modifier S16/H14/D7/PRF ou S17.
Charger S16 SHA `610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37` et S17 SHA `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
Passer à S16 un namespace moteur copié ; seul `least_squares` devient une interception locale.
Cette interception garde la fermeture résiduelle et ses arguments, puis lève une exception privée dérivée directement d’`Exception`.
Elle est distincte des quatre classes interceptées par S16 ; l’optimiseur original n’est jamais appelé.
Aucun faux `OptimizeResult`, succès, cas convergé ou reçu historique n’est fabriqué.
S16 a déjà évalué une PRF à coefficients fixes et un résidu avec projection linéaire avant cette interception.
Vérifier les arguments, bornes, nuisances initiales et objectifs de préparation contre les champs conservés, sans réévaluation ajoutée.
Lire, sans modifier, les cellules locales attendues de la fermeture épinglée pour garder coefficients, bornes et comptes.
Une fermeture absente ou différente arrête le lot ; aucune implémentation parallèle du résidu ou substitution.
Précision préalable : S16 ne conserve pas le vecteur du premier résidu, déjà exécuté avant interception.
Pour cet appel seul, garder point, Q, coefficients, bornes et compteur ; déclarer le vecteur non retenu avec sa raison.
Les 32 appels après capture fournissent leurs vecteurs ; ne pas rejouer le premier appel ou ajouter une instrumentation PRF/BVLS.

**Commandes.** `prepare S17_PLAN --expected-plan-sha HEX --trace TRACE --expected-trace-sha HEX --output OUT` lit seulement des JSON.
Vérifier plan S17, trace complète, vingt références et toute filiation S16/H14 disponible, avec leurs empreintes.
Épingler les vingt points, résidus `fun`, Jacobiennes `jac`, coefficients, contextes, trois descripteurs et paramètres avant pixels.
Préserver les informations absentes et tous les anciens états ; aucune requalification d’un ancien reçu.

`audit PLAN --expected-plan-sha HEX --output OUT` reconstruit trois contextes et capture vingt fermetures.
Le résidu capturé reste celui de S16 : réponse positive et trois termes du fond résolus à chaque appel par le même BVLS.
Au point fixe reçu, évaluer deux fois le résidu ; comparer vecteurs, coefficients et bornes entre ces deux appels.
Exiger leur identité binaire en float64 et des bornes identiques ; ne pas attribuer un désaccord à un pas numérique.
Comparer aussi résidu, coût et coefficients aux champs S17 conservés avec le repère relatif `1e-10`, égalité incluse.
Types, structures, compteurs et absences restent exacts ; aucune valeur non finie ou absente ne devient zéro.

Reproduire ensuite les trois colonnes du Jacobien S17 : différences à trois points, pas relatif `1e-4`, mêmes bornes.
Réutiliser `scipy.optimize._numdiff.approx_derivative` de SciPy `1.18.1` épinglé, avec le résidu de base déjà calculé comme `f0`.
Préserver son calcul de pas, remplacement éventuel d’un pas non représentable et ajustement historique aux bornes.
Enregistrer les points réellement évalués et les séparations flottantes ; exiger six nouveaux appels par Jacobien.
Comparer tous les éléments au Jacobien enregistré, avec `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Un désaccord conserve la preuve et bloque les nouveaux pas ; ne pas assouplir ce repère après résultat.

Après les vingt reproductions seulement, écrire/sceller `relative-gate.json`, puis commencer les contrastes absolus dans le même processus.
Conserver les vingt fermetures en mémoire évite une seconde préparation ou un nouveau calcul de référence.
Fixer les pas absolus, dans cet ordre : `[1e-8,1e-6,1e-4,1e-3]`, sur chacune des trois nuisances.
Ces paramètres sont les log-largeurs et rho ; les pas sont des facteurs diagnostiques, pas de nouveaux réglages du moteur.
Pour chaque cas, parcourir ces quatre pas, puis les colonnes dans l’ordre log-sigma x, log-sigma y, rho.
Employer les différences centrales à trois points, `abs_step=h` et le même `f0`, avec six appels par Jacobien.
Si les deux points centraux dépassent les bornes originales, conserver un refus non exécutable ; aucun clipping ou remplacement unilatéral absolu.
Garder tous les points, vecteurs, coefficients et bornes linéaires, même en cas de changement de contrainte.
Une contrainte différente rend la lecture de dérivée lisse indécidable ; ne pas supprimer ces données.

**Comptage fixé avant code.** Ajouter une seconde base au point fixe pour vérifier le déterminisme : cela précise les propositions privées antérieures.
Par cas : 1 résidu initial S16 + 2 bases au point reçu + 6 perturbations relatives + 24 perturbations absolues = 33 résidus.
Les vingt cas prévoient donc 660 résidus et projections BVLS, plus 20 PRF fixes, soit 680 appels PRF ; zéro TRF.
Avant la porte globale : 180 résidus et 20 PRF fixes ; après : 480 résidus supplémentaires au maximum.
Ne pas dire « aucun solveur » : le solveur linéaire BVLS reste utilisé à chaque résidu.
Un incident interrompt la charge ; ces plafonds ne sont pas des objectifs de consommation.

`summarize AUDIT --expected-audit-sha HEX --output OUT` utilise seulement la bibliothèque standard et le reçu final.
Présenter les cinq Jacobiennes par cas et les différences de colonnes normalisées par `max(1,norme(a),norme(b))`.
Conserver les six paires entre quatre pas absolus, puis leurs quatre comparaisons au relatif, pour chaque colonne.
Aucun seuil binaire de stabilité ou choix du meilleur pas ; garder les différences numériques et les contraintes.
Ne recalculer ni gradient global, covariance, nouveau minimum ou précision instrumentale.
Un accord entre pas ne donne pas une dérivée exacte ; un désaccord ne sépare pas PRF, conversion, arithmétique et BVLS.
H2 réel reste différé ; aucun nouveau point ou résultat n’est adopté.

**Tests hors sélection.** Fixtures et paramètres distincts, sans aucun des vingt calculs réservés.
Vérifier les résidus analytiques `r(u)=u` et `r(u)=1000+u` composante par composante au point `(0.37,-0.21,1e-11)`.
Leur Jacobien exact est l’identité : ces témoins examinent représentation et stencil, sans calibrer la PRF.
Tester capture sans TRF/faux résultat, répétition binaire, source inchangée, compteur sans appel implicite de f0 et gate bloquante au vingtième cas.
Tester rho nul, bornes, champs non finis, filiation erronée avant pixels et conservation des évaluations non exécutées.

- [x] TS2D18-01 — Coordinateur : publier/vérifier le plan, pins de sélection, budgets et environnement.
- [x] TS2D18-02 — Agent scientifique : seul `examples/audit_stellar_nuisance_derivatives.py`, GPL et commentaires/docstrings utiles FR/EN.
- [x] TS2D18-03 — Agent vérification : seul `tests/test_stellar_nuisance_derivatives.py`, contrôles hors sélection et preuves privées.
- [x] TS2D18-04 — Agent documentaire : `docs/AUDITER-DERIVEES-NUISANCES-T1.md`, miroir `docs/en/`, chapitre 87 FR/EN et `docs/images/derivees-nuisances-t1.svg` décrit. Préserver 86 chapitres et les règles de rédaction.
- [x] TS2D18-05 — Coordinateur : publier/sceller code et environnement, copie propre sans FITS ; tests, préparation JSON, audit et synthèse séquentiels. Réservé seulement après code/tests publiés et vérifiés.
- [x] TS2D18-06 — Coordinateur : bilan FR/EN, MD et SemVer `0.17.0-alpha.22` / `0.17.0a22`, revue, PR, intégration et copies propres. Aucune commande `gar`, admission, tag ou release ajoutés.
- [x] TS2D18-07 — Agent documentaire, seconde priorité : restructurer `README.md` et `README.en.md` selon la revue privée préparée. Rapprocher mission, GPL, aperçu CLI réel, démarrage et limites ; remplacer la longue chronologie par les liens aux bilans existants. Garder capacités/prérequis vérifiés, mêmes exemples FR/EN et tous les accès utiles. Aucun nouvel index, canal inventé ou conformité globale annoncée ; coordinateur pour revue et publication.

Budget par phase : 600 secondes, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio, C: libre supérieur à 3 Gio.
Surveiller le vrai processus ; terminer et vérifier chaque phase avant la suivante.
Code 0 signifie produit complet, pas validation scientifique ; code 2 signale incident, gate échouée ou données incomplètes.
Garder stderr pour refus avant dossier, puis progress/failure, cas non traités et les 80 Jacobiennes absolues bloquées après échec de porte.
Aucun réglage après le début de l’audit ; les anciens cas et les nouvelles observations restent distincts.

**Bilan, 17 décembre 2026.** Gel publié `e2f8a01`, outil `e848c177` ; 34 tests réussis sans correction puis dans la copie propre. Les vingt bases sont répétables en binaire et les vingt Jacobiennes relatives reproduisent S17. Leur porte scellée précède 80 matrices absolues : 660 résidus/BVLS, 20 PRF fixes, zéro TRF, 640 vecteurs et 20 absences initiales conservées. Les 600 distances et toutes les contraintes sont enregistrées ; aucun changement de contrainte observé. Les colonnes absolues restent proches dans ce domaine ; rho montre un contraste relatif/absolu dans les dix-neuf cas connus. Aucun meilleur pas, nouvelle covariance, cause xtol démontrée, précision ou qualification réelle. Anciennes sources/résultats conservés, aucun FITS/vérité/USB ; quatre phases surveillées conformes. Tutoriel 87 FR/EN et 86 préfixes conservés. README raccourcis et restructurés, avec 22 liens internes directs retirés par langue au profit des bilans existants ; aucun support supprimé. La suite doit tester une intervention distincte sur le seul pas rho, après un autre plan publié.

## T1-S2D-17 — tracer vingt arrêts du solveur sans changer le calcul

Mission autonome : poursuivre les travaux utiles au premier point sûr à 50 % de quota restant.
Départ : PR #62 (`8972330`), version `0.17.0-alpha.20`. Publier et vérifier ce plan avant le code.
S16 a terminé ses 400 cellules fictives. Dix-neuf gardent objectif et forme physique initiaux malgré une convergence déclarée.
Le vecteur TRF exact et ses conditions d’arrêt ne sont pas disponibles ; aucune cause n’est présumée.
Différer H2 réel et préserver les 400 résultats, les moteurs, seuils, guides, poids, masques et nuisances initiales.

**Sélection connue et fixe.** Dix-neuf cellules observées et un témoin à gain, choisi comme premier cas dans l’ordre S16.
Cette sélection diagnostique est exploratoire, sans aveugle ou mesure de performance générale.
Vingt rejeux de nuisances seulement ; trois NPY fictifs existants : `c0-r0`, `c0-noiseless`, `c7-noiseless`.
Aucun nouveau centre libre, zéro réoptimisé, déplacement, image, génération, covariance ou optimisation alternative.
Aucune lecture ou empreinte de vérité, FITS, donnée réelle, USB, catalogue ou écriture D:.
Les identifiants fixent image, groupe et indices de grille dans l’ordre suivant :

```text
0/parity_00/0/0
1/parity_00/3/3
1/parity_01/0/4
1/parity_01/1/2
1/parity_01/1/3
1/parity_10/0/0
1/parity_10/2/3
1/parity_10/3/2
1/parity_10/3/4
1/parity_10/4/3
1/parity_11/1/4
1/parity_11/2/1
1/parity_11/3/0
3/parity_00/3/3
3/parity_01/1/1
3/parity_01/3/0
3/parity_01/3/1
3/parity_11/3/0
3/parity_11/4/1
3/parity_11/4/3
```

**Outil séparé.** Ajouter `examples/trace_stellar_nuisance_stops.py`, sans modifier S16 ou D7.
`prepare S16_PLAN --expected-plan-sha HEX --zero ZERO --profiles P0 P1 P2 P3 --comparison JSON --expected-comparison-sha HEX --output OUT` prépare la sélection depuis JSON seulement.
Vérifier le plan S16, ses cinq phases scellées et l’assemblage complet de 400 cellules, avec tous les pins disponibles.
Les résultats d’équivalence viennent des JSON de phase S16 originaux, jamais des lignes enrichies du comparateur.
Épingler les vingt résultats complets, leurs baselines, trois descripteurs et tous les paramètres conservés avant les pixels.
Vérifier aussi la filiation entre comparaison, phases et plan ; une incohérence bloque le nouveau plan.
Les absences et refus restent explicites ; aucune substitution, modification de l’historique ou exploration du disque.

`trace PLAN --expected-plan-sha HEX --output OUT` exécute les vingt rejeux dans cet ordre.
Charger les sources S16/H14/D7/PRF et l’environnement épinglés, avec les mêmes pixels et proxys reconstruits.
Passer à `_fit_profile_cell` S16 un espace de noms moteur copié ; ne changer aucun global du parent.
Seul `least_squares` devient un relais qui transmet exactement l’appel à la fonction originale et conserve son objet de résultat.
Ce relais n’ajoute aucun appel résiduel, Jacobien, gradient, solveur, callback ou évaluation de modèle.
S16 garde sa réévaluation finale habituelle et ses compteurs ; ne pas en supprimer une pour compenser une trace.
Conserver les références des résultats du solveur sans lire leurs champs diagnostiques avant la porte globale.

**Porte de reproduction.** Comparer les vingt dictionnaires complets aux phases S16 avant de lire les champs d’arrêt.
Utiliser `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10` pour les nombres flottants finis, égalité incluse.
Types, structures, compteurs entiers, statuts, raisons et absences restent exacts ; aucune projection ou moyenne.
Un désaccord interrompt le lot et garde sa raison, les résultats déjà produits et les non-traités.
Ne pas extraire les diagnostics partiels, réessayer un autre départ ou corriger la recette pour réussir cette porte.
Après vingt équivalences seulement, transcrire `status`, `message`, `optimality`, `njev`, `jac`, `grad`, `x`, `fun`, `cost`, `nfev`, `active_mask`, `success`.
Ces champs décrivent trois nuisances non linéaires après projection de quatre coefficients, pas une covariance de centre à neuf paramètres.
Les champs requis absents ou non finis provoquent un état incomplet explicite, sans valeur remplacée par zéro.
Vérifier les relations de coût, dimensions et compteurs avec le résultat reproduit, sans nouvelle évaluation numérique du modèle.
Les messages d’arrêt décrivent un critère numérique, pas une preuve de minimum global ou de cause physique.
La forme physique conservée ne prouve pas l’identité des bits du vecteur TRF historique non enregistré.

`summarize TRACE --expected-trace-sha HEX --output OUT` lit le reçu final et produit un rapport et un schéma décrits.
Cette phase utilise seulement la bibliothèque standard, sans moteur numérique, pixels, vérité ou diagnostic de covariance.
Elle conserve les vingt cas et leurs statuts ; elle ne sélectionne aucun meilleur point ou résultat à réadmettre.
Une corrélation entre trace et cas connus reste descriptive, sans probabilité, précision absolue ou validation réelle.

- [x] TS2D17-01 — Coordinateur : publier/vérifier le plan, sélection JSON et pins, réserves et environnement.
- [x] TS2D17-02 — Agent scientifique : seul `examples/trace_stellar_nuisance_stops.py`, GPL, commentaires/docstrings utiles FR/EN.
- [x] TS2D17-03 — Agent vérification : seul `tests/test_stellar_nuisance_stops.py`, fixtures hors sélection, relais exact, porte globale et arrêts avant pixels ; preuves privées.
- [x] TS2D17-04 — Agent documentaire : `docs/TRACER-ARRETS-NUISANCES-T1.md`, miroir `docs/en/`, chapitre 86 FR/EN et `docs/images/arrets-nuisances-t1.svg` fictif décrit. Préserver les 85 chapitres et les règles de rédaction.
- [x] TS2D17-05 — Coordinateur : publier/sceller les sources et l’environnement ; copie propre sans FITS, tests, préparation JSON, vingt rejeux et synthèse séquentiels. Aucun réglage après le début des rejeux.
- [x] TS2D17-06 — Coordinateur : bilans et MD FR/EN, SemVer `0.17.0-alpha.21` / `0.17.0a21`, revue, publication, PR et copies synchronisées. Aucune commande `gar`, admission, tag ou release ajoutés.

Budget par phase : 600 secondes, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio, C: libre supérieur à 3 Gio.
Surveiller le véritable processus ; finir et vérifier chaque phase avant la suivante.
Code 0 signifie produit complet, pas qualification scientifique ; code 2 signale incident, porte échouée ou sortie incomplète.
Préserver stderr et le code d’échec pour les refus avant création de dossier ; garder progress et failure après création.
Les tests utilisent d’autres cas fictifs ; aucun des vingt rejeux retenus avant publication et gel du code/tests.
H2 réel, réadmission, horloge, identité, mouvement et grande fouille restent hors de ce lot.

**Bilan, 17 décembre 2026.** Gel publié `204269c`, outil `5c3fd7bd` ; 54 tests réussis dans une copie propre. La première passe comptait 53 réussites et un exemple de test hors grille, corrigé avant gel. Les vingt rejeux reproduisent les dictionnaires S16 complets avant lecture des vingt diagnostics. Trois images fictives, aucun appel de modèle ajouté au calcul original ; sources, pixels, proxys, seuils et résultats historiques conservés. Les dix-neuf cas connus indiquent `xtol`, le témoin indique `ftol`. Ce sont des critères d’arrêt numériques, pas une preuve de minimum global ou de cause physique. Quatre phases surveillées terminent sans incident de réserve ou accès FITS/vérité/USB. Tutoriel 86 FR/EN illustré et 85 préfixes conservés. Examiner ensuite les dérivées et l’échelle numérique dans un autre plan avant une interprétation réelle, sans modifier les recettes conservées.

## T1-S2D-16 — profiler l’information du centre sur quatre bases fictives

Mission autonome : poursuivre au premier point sûr à 50 % de quota restant, sans consommation artificielle.
Départ : PR #61 (`22e0917`), version `0.17.0-alpha.19`. Publier et vérifier ce plan avant le code.
H1 n’explique pas les deux cas ciblés dans la grille essayée. Examiner H2 séparément : compensation entre centre, forme et fond.
Ce lot utilise un banc connu ; ce n’est ni un essai aveugle, ni une validation indépendante des données.

**Sélection fixe.** Réutiliser seulement les quatre images fictives H14 `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`, dans cet ordre.
Conserver leurs quatre groupes natifs 00/01/10/11 : seize problèmes, chacun ancré sur le résultat H14 du départ zéro scellé.
Aucun nouvel ajustement libre du centre, choix du meilleur départ, régénération, image réelle, FITS, USB, catalogue ou écriture D:.
La vérité du générateur n’est ni lue ni hachée, y compris lors de l’assemblage final.
Épingler manifeste, deux lots de prédictions et leurs sceaux avant les pixels ; vérifier leurs entrées et résultats complets.
La grille fixe chaque axe à `[-0.5,-0.25,0,0.25,0.5]` pixel autour du centre ajusté conservé.
400 cellules prévues : exécuter d’abord les seize zéros inclus, puis quatre lots de 96 autres cellules.
Dans chaque lot, parcourir les groupes 00/01/10/11, puis delta_x croissant et delta_y croissant ; omettre le zéro déjà calculé.
Une cellule hors des bornes historiques `guide±6` est non exécutable, avec sa raison ; ne pas la déplacer ou remplacer.

**Intervention distincte.** `examples/profile_stellar_centre_information.py` fournit `prepare`, `zero`, `profile` et `compare`.
`prepare BANK --predictions P0 P7 --output OUT` prépare le plan depuis les seuls JSON, sans pixels ou vérité.
`zero PLAN --expected-plan-sha HEX --output OUT` vérifie les seize origines avant tout autre profilage.
`profile PLAN --expected-plan-sha HEX --zero ZERO --image-index I --output OUT` traite les 96 cellules non nulles d’une image.
`compare PLAN --expected-plan-sha HEX --zero ZERO --profiles P0 P1 P2 P3 --output OUT` assemble les 400 cellules sans imports numériques.
Les commandes créent des dossiers neufs et conservent les échecs, non-exécutés, empreintes et résultats partiels.
Code 0 : produit complet ; code 2 : incident, zéro non reproduit ou produit incomplet, sans qualification scientifique implicite.

**Modèle fixe.** Épingler H14, D7 et PRF ; conserver leurs octets, fonctions, paramètres, seuils et anciens résultats.
Même guide, fenêtre native, rayon 12, indices globaux, masque natif avant parité et colonnes de fond `1,x-guide_x,y-guide_y`.
Reconstituer une seule fois par groupe le fond médian et son proxy scalaire D7 sur les pixels exacts.
Ne pas remplacer ce proxy par le bruit générateur de 250 ADU ; aucun poids ou masque recalculé par cellule.
Chaque cellule fixe le centre, puis ajuste seulement `log_sigma_x,log_sigma_y,rho`, avec les bornes D7 inchangées.
À chaque résidu, résoudre les quatre coefficients linéaires par le BVLS D7 : réponse positive, constante et deux pentes.
Même solveur TRF, Jacobien trois points, `diff_step=1e-4`, `x_scale=jac`, perte linéaire, tolérances `1e-8`, 300 évaluations, 4000 appels résiduels.
Chaque cellule repart de la même forme historique ; aucune initialisation depuis la cellule voisine ou un meilleur résultat.
Les coefficients linéaires historiques sont conservés, mais la projection variable les résout à nouveau ; ils ne sont pas des paramètres de départ du TRF.
Réévaluer le résidu à la solution finale avant de conserver les coefficients ; aucun cache de dérivée perturbée.

**Contrôles et interprétation.** Reconstituer le modèle historique complet ; son Q doit reproduire le Q conservé à `1e-6` relatif.
Chaque zéro profilé doit reproduire ce Q à `1e-6` relatif ; une amélioration plus grande est aussi un échec de porte.
Bloquer les 384 autres cellules si un seul zéro échoue ; ne jamais remplacer ou recentrer la baseline.
Conserver Q à nuisances fixes, Q après projection linéaire à forme initiale, Q final, convergence, bornes, comptes et paramètres.
Une augmentation finale par rapport au premier résidu, au-delà de `1e-6` relatif, reste un échec explicite.
Conserver les différences signées, sans écrêter les améliorations négatives ou sélectionner le meilleur point.
Comparer descriptivement les différences au modèle local Gauss–Newton `I × deltaᵀ Ccentre⁻¹ delta`.
Garder les degrés de liberté historiques `N−9` et `I=max(1,Q0/(N−9))`, jamais `N−7`.
Le bloc centre de covariance historique est marginalisé sur les autres paramètres ; ne pas calculer une nouvelle covariance ou intervalle.
Un bloc absent, singulier ou non défini positif rend la prédiction inconnue, jamais nulle.
Gauss–Newton n’est pas le Hessien non linéaire exact ; un désaccord ne prouve ni bogue ni cause physique.
Le profil numérique reste une solution locale des nuisances, sans preuve de minimum global.
Témoins algébriques : `Q=1+(x-u)^2+y²+0.01u²`, profil `1+x²/101+y²`, bloc `diag(101,1)` ; témoin sans couplage `1+x²+y²+u²`.
Ces témoins ne sont ni des photos, ni une probabilité de cause réelle.

- [x] TS2D16-01 — Coordinateur : plan publié et vérifié, sélection JSON privée, empreintes des sources et environnement.
- [x] TS2D16-02 — Agent scientifique : seul `examples/profile_stellar_centre_information.py`, GPL, commentaires/docstrings utiles FR/EN.
- [x] TS2D16-03 — Agent vérification : seul `tests/test_stellar_centre_information.py`, bancs fictifs hors sélection, revue indépendante et preuves privées.
- [x] TS2D16-04 — Agent documentaire : `docs/PROFILER-INFORMATION-CENTRE-T1.md`, miroir EN, chapitre 85 FR/EN, `docs/images/profil-information-centre-t1.svg` fictif décrit. Préserver les 84 chapitres et appliquer les règles de rédaction.
- [x] TS2D16-05 — Coordinateur : geler/publier les sources et l’environnement ; copie Git propre sans FITS, tests, préparation JSON, porte des seize zéros, quatre lots séquentiels et assemblage.
- [x] TS2D16-06 — Coordinateur : bilans FR/EN, MD concernés, SemVer `0.17.0-alpha.20` / `0.17.0a20`, revue, PR, intégration et copies synchronisées. Aucun tag/release ou changement de commande `gar`.

Budget par phase : 600 secondes, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio, C: libre supérieur à 3 Gio.
Surveiller le véritable processus numérique ; ne pas commencer une phase dépendante avant la fin vérifiée de la précédente.
Les tests emploient d’autres paramètres fictifs ; ne pas exécuter les quatre bases choisies avant publication du code et des tests.
Une erreur de porte ne doit jamais être corrigée par un réglage après analyse : conserver la preuve et préparer une décision distincte.
Un futur H2 réel sur les deux cas S15 demanderait un autre plan publié ; aucune lecture réelle n’est incluse ici.
UTC, identité, précision absolue, mouvement, réadmission et grande fouille restent hors périmètre.

**Bilan, 16 décembre 2026.** Sources gelées `53c980e`, outil `610b0e47` ; 29 tests réussis dans une copie Git propre, après correction du type d’un exemple de test. Les seize zéros inclus reproduisent les baselines ; 384 autres cellules puis assemblage terminent les 400 calculs. Aucun échec, cellule hors bornes, borne active ou prédiction Gauss–Newton inconnue. Les deux témoins algébriques réussissent. Petites différences signées conservées au zéro, sans remplacement de baseline. Huit phases séquentielles surveillées, réserves respectées ; aucune vérité ou image réelle ouverte. Sources, seuils et décisions historiques conservés, 84 préfixes de chapitres préservés. Le profil demeure local et fictif, sans qualification de cause physique, précision, identité ou mouvement.

**Limite à examiner ensuite.** Dans 19 cellules non nulles sans bruit, objectif et forme restent identiques après le solveur, malgré une convergence déclarée.
Ce ne sont pas 19 nouveaux échecs techniques ; les messages d’arrêt et la mesure `optimality` n’ont pas été conservés.
Tracer ces arrêts dans un lot fictif distinct, avec reproduction préalable des résultats S16, avant d’interpréter H2 sur les images réelles.
Ne pas modifier les recettes, seuils ou résultats pour obtenir une amélioration.

## T1-S2D-15 — vérifier H1 sur deux primaires réels préchoisis

Mandat autonome jusqu’au premier point sûr à 50 % de quota restant, sans consommation artificielle.
Départ : PR #60 (`8dcdaae`), version `0.17.0-alpha.18`. Plan publié avant code et vérifié à distance.
Le banc H1 fictif concorde ; cela ne répond pas à la dépendance numérique des deux primaires réels bloqués.
Choisir uniquement ces deux problèmes de référence, déjà désignés dans le rapport conservé et le plan privé.
Une copie FITS locale existante, un guide conservé, deux groupes natifs distincts ; aucune recherche de remplacement.
Sélection fondée sur un diagnostic connu : essai ciblé exploratoire, sans aveugle ou estimation de performance générale.

**Périmètre strict.** Dix clones, deux appels directs D7, vingt paires ; un seul décodage réel.
Conserver les cinq départs `(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels, dans cet ordre, pour chaque problème.
Aucun masque dilaté, autre sensibilité, profil supplémentaire, recalage, R/T, association, candidat ou grand traitement.
Aucune sélection du meilleur départ, moyenne, réadmission ou modification d’un ancien résultat.
Aucun accès USB, catalogue ou écriture D: ; aucune copie supplémentaire nécessaire.
Les données, positions, descripteurs, résultats et médias réels restent sous `local/`, ignoré.

**Outil séparé.** `examples/probe_real_stellar_starts.py` expose `demo OUT` et `probe PLAN --expected-plan-sha HEX --output OUT`.
Le plan nomme explicitement un historique JSON avec son empreinte, une copie locale avec son empreinte et deux cas primaires.
Vérifier le plan et l’historique complets avant toute lecture FITS ; ne suivre aucun autre chemin de rapport ou manifeste.
Pour l’historique réel D10, réutiliser la validation D11 des décisions complètes, sans réévaluer les seuils.
Déduire uniquement les guides, dimensions et cas de référence des lignes épinglées ; aucun guide fourni ne peut les remplacer.
Copie inaccessible, empreinte différente, champ manquant ou référence ambiguë : arrêt, aucune substitution ni parcours de support.

**Lecture native et contrôle préalable.** Réutiliser seulement `_read_header` et `_read_image` du lecteur S1 inchangé.
Lecteur SHA `78516c1de7325296a8f9ae3e5a8d82d3b77ec76c60e9dc379a69417606e388bf` ; import depuis des octets et modules effectifs vérifiés.
Pré-lire le descripteur sans pixels ; contrôler dimension, format ordinaire et budget S1 avant décodage.
Après décodage, exiger les mêmes descripteur et dimensions ; conserver BSCALE/BZERO une seule fois.
Garder le tableau natif complet et les coordonnées globales `x=colonne/y=ligne` pour la parité.
Aucun retournement, découpage avec origine remise à zéro, dématriçage, rééchantillonnage, vue PNG ou conversion de couleur.
Empreintes plan, historique et copie avant/après ; seuls les nouveaux produits sont écrits.

**Sources et version historique.** Épingler H14, D7, PRF, D11, le lecteur et toute fermeture importée actuelle.
Réutiliser le clone H14 contrôlé, seulement les deux constantes de départ ; nom `primary`, rayon 12, fond plan, mêmes poids et bornes.
Les quatre sources gar fonctionnelles et le code Pillow doivent correspondre aux empreintes historiques enregistrées.
Pour `gar.__init__`, autoriser seulement l’écart exactement expliqué par le littéral `__version__` courant vers la version historique déclarée.
Vérifier cette égalité d’octets par hachage en mémoire ; ne jamais écrire ou exécuter une version normalisée.
Épingler les trois imports gar supplémentaires actuels et signaler leur absence de pin dans l’ancien reçu.
Vérifier les `__file__` effectifs des modules chargés : aucun paquet d’une autre copie n’est accepté.
Ne pas appeler, modifier ou contourner les portes globales D10 ; ne requalifier aucun ancien reçu S1/D9/D10.
Créer un profil actuel indépendant, avec toutes les différences de provenance et la portée limitée explicitement enregistrées.
Python 3.13.6, NumPy 2.4.1, SciPy 1.18.1, Astropy 7.2.0, Photutils 3.1.1 et Pillow 13.0.0 fixés ; bibliothèques et interpréteur hachés.

**Calcul et portes de reproduction.** Un cutout D7, même guide, masque natif et pixels immuables ; un proxy par groupe testé.
Pour chaque problème, conserver cinq résultats complets et exécuter un contrôle direct D7 supplémentaire.
Exiger l’équivalence complète clone zéro/parent direct/cas historique, selon la règle d’ingénierie `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Structures, raisons, statuts et comptes entiers restent exacts ; aucune projection silencieuse de champs n’est admise.
Un désaccord de reproduction bloque toute interprétation ; conserver les cas, les différences et les cas non exécutés avec leur raison.
Comparer les dix paires par problème avec `1e-3` pixel et `1e-6` relatif pour `weighted_rss`, égalité incluse.
Convergence, bornes, refus, covariance et champs absents restent distincts ; tous les cas refusés mais comparables sont conservés.
Aucune vérité absolue réelle disponible ; pas de distance à un centre vrai ou probabilité de cause.
Un accord affaiblirait H1 dans ce seul essai ; il ne démontrerait ni H2, cause physique, précision, identité ou mouvement.

**Atelier fictif séparé.** Un FITS de 96×98, phase `(48.2,48.4)`, sigma 2.1 pixels, coefficient 200000 ADU, fond 8000 ADU, sans bruit.
Décalages de groupe `(-0.1,0.2)/(0.2,-0.1)/(0.15,0.05)/(-0.2,-0.15)`, groupes choisis 00/11, guide `(48,48)`.
Génération indépendante `erf` déjà contrôlée H14 ; aucune base des 72 images réservées H14 n’est réutilisée.
`demo` crée un reçu fictif explicite de deux cas, après deux ajustements D7 directs et un décodage ; aucun faux registre D10 de 800 mesures.
`probe` vérifie ce reçu fictif par la même chaîne native, avec dix clones, deux contrôles et vingt paires.
Le type de reçu fictif reste distinct du rapport D10 réel ; les protections et règles de reproduction restent identiques.
Tests hors données réelles : lecture native/échelle/parité, sélection stricte, version-seule en mémoire, modules effectifs, conservation, dix paires, contrôles et arrêts avant pixels.

- [x] TS2D15-01 — Coordinateur : publier/vérifier le plan, épingler la sélection privée et les sources, sans ouvrir ou hacher le FITS avant gel.
- [x] TS2D15-02 — Agent scientifique : seul `examples/probe_real_stellar_starts.py`, nouveau contrat diagnostique sans moteur ancien modifié ; GPL et commentaires/docstrings FR/EN.
- [x] TS2D15-03 — Agent de vérification : seul `tests/test_real_stellar_starts.py`, données fictives indépendantes, revue et preuves privées ; aucun accès aux pixels réels.
- [x] TS2D15-04 — Agent documentaire : `docs/DEPARTS-REELS-LIMITES-T1.md`, miroir EN, chapitre 84 FR/EN, `docs/images/departs-reels-limites-t1.svg` fictif décrit. Préserver 83 chapitres, règles de rédaction du projet.
- [x] TS2D15-05 — Coordinateur : publier/sceller le code et l’environnement, copie Git propre sans FITS ; tests, démo et probe fictifs, puis un seul probe réel ciblé. Contrôles séquentiels, vrais PID surveillés, preuves privées et confidentialité.
- [x] TS2D15-06 — Coordinateur : bilan réel privé, bilan public générique et atelier fictif FR/EN ; MD, SemVer `0.17.0-alpha.19` / `0.17.0a19`, commit/publication/PR et copies propres. Aucun tag/release ou commande `gar` changée.

Charge hors tests : démo deux fits/un décodage fictif ; probe fictif douze fits/un décodage ; probe réel douze fits/un décodage.
Donc 26 fits et trois décodages, dont un réel ; seuls les vingt contrastes réels préchoisis répondent à H1 dans cet essai.
Budget par phase : 600 secondes, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio, disque C: supérieur à 3 Gio.
Code 0 : registre complet, sans qualification scientifique globale ; code 2 : incident ou produit incomplet.
Conserver tout incident et échec ; aucun réglage après le début de l’essai réel. Le reste de T1 et la grande fouille attendent leurs portes.

**Bilan générique, 16 décembre 2026.** Sources `6c117c0` publiées et figées avant les essais ; 33 tests réussis au premier passage. Démo et probe fictifs complets : deux fits préparatoires, dix clones et deux contrôles, vingt paires concordantes, un décodage par phase. Le probe réel explicitement borné est complet ; ses détails restent privés. Entrées, résultats anciens, moteurs et seuils conservés ; aucun USB ou autre pose. La comparaison de version est uniquement une preuve en mémoire, pas une requalification des anciens reçus. Tutoriel 84 FR/EN illustré et 83 chapitres conservés. La suite doit examiner l’information du centre (H2) dans un lot distinct, avec contrôle fictif avant tout profilage réel.

## T1-S2D-14 — comparer les départs internes sur un banc fictif indépendant

Mandat autonome maintenu jusqu’au premier point sûr à 50 % de quota restant ; ne pas consommer artificiellement le quota.
Départ : PR #59 (`c04d190`), version `0.17.0-alpha.17`. Publier ce plan avant le code.
Ce lot exécute H1 préparée dans S2D-12 ; H2/H3 expérimental/H4/H5 restent distincts.
Aucune photo réelle, FITS, USB, requête astronomique ou écriture D: ; seuils et moteurs historiques conservés.

**Intervention unique.** Nouvel outil `examples/probe_stellar_start_points.py`, profil diagnostique séparé.
Charger D7 et son adaptateur PRF épinglés, sans modifier leurs fichiers, fonctions, dictionnaires ou paramètres.
Cloner `_fit_case` par son arbre syntaxique : une unique affectation `initial=np.array([...])`, cinq composantes attendues.
Changer seulement ses deux constantes initiales de centre `0.0` par le départ fixé ; garder les trois autres composantes identiques.
Restaurer ces deux constantes et exiger l’identité de tout l’arbre de fonction, positions de texte exclues.
Compiler chaque clone dans une copie séparée du dictionnaire global ; ne modifier aucun objet partagé.
Vérifier la fonction parent, ses paramètres, sources et tableaux avant/après. Tout écart bloque l’interprétation.
Guide, fenêtre, masque, échantillons, proxy, médiane, bornes, forme initiale, projection linéaire et solveur restent fixes.

**Filiation et environnement.** D7 SHA `7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4` ; PRF SHA `10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a`.
Protocole S2D-12 SHA `dbfa81404394d464167aff67b418565e73e5c6c94d0106f7da7a69c1a7bfc736`.
Si les utilitaires sûrs D11 sont réutilisés, épingler aussi D11 et ses parents D8/D10 ; ne pas importer ces moteurs.
Avant les essais, publier le code puis sceller Python 3.13.6, NumPy 2.4.1, SciPy 1.18.1, Photutils 3.1.1, Astropy 7.2.0.
Consigner empreintes de l’interpréteur et des fichiers exécutables des distributions, plateforme et configuration BLAS ; un fil de calcul demandé par variable d’environnement, sans garantie implicite.

**Banc immuable.** Reprendre exactement les 72 bases S2D-12 : 81×81 float64, fond 8000 ADU.
Générateur indépendant : intégrales gaussiennes séparables avec `math.erf`, sans import de la PRF ou du moteur D7.
Deux phases `(40.25,40.75)/(40.65,40.10)`, largeurs `1.6/2.8`, coefficients par groupe `80000/200000` ADU.
Décalages 00/01/10/11 : `(-0.2,0.1)/(0.3,-0.2)/(0.1,0.4)/(-0.3,-0.1)` ; aucun facteur quatre ajouté.
Conditions `c=4*p+2*w+f`, indices 0/1 ; bruit normal sigma 250 ADU, PCG64 graine `2026121612+100*c+r`, r=0..7.
Ajouter un témoin sans bruit par condition. Guide `floor(phase+0.5)` avant les décalages ; centre vrai propre au groupe.
Toutes les bases restent comptées. Aucun dérivé H4 ou ajustement après lecture des résultats réservés.

**Commandes et séparation des réponses.** `prepare OUT` produit 72 NPY, manifeste de prédiction et vérité séparée, avec empreintes.
`predict BANK --condition C --output OUT` lit seulement le manifeste et les neuf NPY explicitement choisis de cette condition.
Ne pas ouvrir ni hacher la vérité pendant la prédiction ; son empreinte déclarée suffit avant le scellement.
`compare BANK --predictions P0 P1 P2 P3 P4 P5 P6 P7 --output OUT` vérifie les huit prédictions scellées, puis ouvre la vérité.
Le plan est public et connu : aucune étude en aveugle revendiquée. Les réponses ne pilotent aucun ajustement.
Sorties neuves sous `local/`, aucune écriture dans les entrées et aucun chemin embarqué arbitraire suivi.

**Charge complète fixée.** Huit lots, ordre c=0..7. Chaque lot : r=0..7 puis sans bruit, groupes 00/01/10/11.
Pour chaque problème, cinq départs `(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels dans cet ordre.
Soit 180 cas primaires par lot, 1440 au total ; ce ne sont pas des profils D7 complets à cinq variantes.
Ajouter exactement 16 appels directs au parent D7 : c=0 puis 7, r=0 puis sans bruit, quatre groupes.
Comparer ces appels aux résultats zéro déjà enregistrés ; ne pas refaire un clone supplémentaire.
Comparer toute sortie utile : structure, statuts, raisons, comptes entiers exacts, nombres finis selon `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Toute incohérence du contrôle direct bloque l’interprétation du lot et les lots suivants ; garder les cas et raisons.
Total prévu : 1456 ajustements réservés, plus tests fictifs ciblés et contrôles du comparateur séparés.

**Comparer sans sélectionner.** Les dix paires non ordonnées des cinq départs sont conservées par problème : 2880 comparaisons.
Comparer centres euclidiens et `weighted_rss`, pas le ratio RSS/nu, avec tolérances H1 `1e-3` pixel et `1e-6` relatif.
La différence relative vaut `abs(a-b)/max(1,abs(a),abs(b))` ; l’égalité à la tolérance reste dans l’accord.
Convergence, bornes actives, covariance, refus D7 et champs manquants restent séparés des écarts de départ.
Un cas refusé pour un critère historique reste analysable si ses champs requis sont présents ; aucune réadmission.
Consigner accord, désaccord centre/objectif, objectif équivalent avec centres différents, échec dépendant du départ et limites de borne.
Les mécanismes peuvent coexister. Aucun meilleur départ, centre moyen, optimum global, unicité, probabilité ou précision instrumentale déduit.
Les distances à la vérité de chaque départ sont descriptives, sans nouveau seuil d’admission.

**Contrôles du comparateur.** Utiliser cinq résultats déclarés par témoin, pour parcourir les dix paires.
Négatif : cinq centres `(0,0)`, objectifs `1`. Positif : quatre centres `(0,0)` et un `(0.01,0)`, quatre objectifs `1` et un `2`.
Les témoins vérifient le classement, pas plusieurs minima du solveur. Tester aussi limites exactes, objectif équivalent, non-convergence, bornes et champs absents.

- [x] TS2D14-01 — Coordinateur : publier/vérifier le plan et les empreintes ; mesurer espace et mémoire avant calcul.
- [x] TS2D14-02 — Agent scientifique : seul `examples/probe_stellar_start_points.py` ; génération indépendante, clone contrôlé, prédiction, scellement et comparaison. GPL, commentaires et docstrings FR/EN.
- [x] TS2D14-03 — Agent de vérification : seul `tests/test_stellar_start_points.py`, témoins indépendants et revue privée. Ne pas utiliser les 72 bases réservées pour ajuster le code ou choisir ses paramètres.
- [x] TS2D14-04 — Agent documentaire : `docs/DEPARTS-NUMERIQUES-T1.md`, miroir EN, chapitre 83 FR/EN et `docs/images/departs-numeriques-t1.svg`. Préserver 82 chapitres, expliquer dès 10 ans avec accompagnement et figure décrite ; règles de rédaction du projet.
- [x] TS2D14-05 — Coordinateur : publier/sceller le code et l’environnement ; copie Git propre sans FITS. Tests, préparation, huit prédictions séquentielles, scellement puis comparaison. Surveiller chaque vrai PID, conserver interruptions et inconnues.
- [x] TS2D14-06 — Coordinateur : revue interne, bilan réellement observé, MD FR/EN, SemVer `0.17.0-alpha.18` / `0.17.0a18`, commit/publication/PR, GitHub et copies propres vérifiés. Aucun tag/release ou commande `gar` ajoutée.

Budget : phases séquentielles de 600 secondes maximum, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio, disque C: supérieur à 3 Gio.
Les sources restent fixes entre les huit lots ; aucune modification après le début du réservé, hors incident technique documenté avec nouveau gel et limites explicites.
Code 0 : registre techniquement complet ; H1 peut rester indécidable. Code 2 : incident ou produit incomplet.
Un accord dans cette grille ne qualifie aucune image réelle, identité, orientation, horloge, mobilité ou astrométrie absolue.
H2/H4 et H5 attendent leurs contrôles et plans distincts ; la grande fouille reste derrière ses critères de passage.

**Bilan observé, 16 décembre 2026.** 32 tests réussis ; l’attendu des cinq catégories nulles a été corrigé après un premier bilan 31/1, sans changement du code scientifique. Sources `7c241e5` publiées et figées avant la préparation de 72 images fictives. Huit lots séquentiels complets, 1440 ajustements clonés, 16 contrôles directs concordants. Les 2880 paires concordent selon les marqueurs fixés. Les prédictions ont été scellées avant ouverture de la vérité. Cela affaiblit H1 dans ce domaine seulement, sans établir optimum global, unicité, précision instrumentale ou cause des blocages réels. Aucun FITS, USB, catalogue, meilleur départ ou réadmission. Les moteurs et seuils restent intacts ; tutoriel 83 FR/EN illustré et 82 chapitres précédents conservés. La suite requiert un plan distinct, notamment pour tout essai limité sur copies réelles.

## T1-S2D-13 — examiner les branches de bruit depuis les JSON conservés

Mandat autonome renouvelé : poursuivre les étapes utiles jusqu’au premier point sûr à 50 % de quota restant.
Départ : PR #58, `24912d3`, version `0.17.0-alpha.16`.
Publier ce plan avant le code ; aucun changement des moteurs, seuils, guides, rôles, alias, E0 ou décisions historiques.
Ce lot exécute seulement G1 et l’algèbre de H3 du protocole S2D-12.
Aucun FITS, NPY, pixel, USB, catalogue ou import de calculateur numérique ; aucune nouvelle admission.

**Contrat fixé.** Ajouter un outil séparé, bibliothèque standard seulement : `examples/audit_stellar_noise_branches.py`.
`demo OUT` déclare un rapport fictif ; `audit REPORT --expected-sha HEX --output OUT` examine ce seul JSON local épinglé.
Réutiliser le validateur JSON et les protections de chemins du diagnostic D11, épinglé par ses octets, sans importer D7/D8/D10.
Source D11 : `a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf` ; ses trois sources transitives restent fixes.
Ne suivre aucun chemin embarqué. Refuser doublons, non-finis, valeurs numériques invalides, filiation altérée et rapport incomplet.
Conserver les 800 états : exécuté, non exécuté après primaire, ou champs manquants ; aucune absence ne devient zéro.

**Calculs permis.** Pour chaque cas calculé, lire proxy positif `s`, RSS pondérée, degrés de liberté positifs et ratio enregistré `r`.
Comparer le ratio enregistré à `RSS/nu` selon `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-9` ; incohérence = incident technique.
Classifier `r<1` (proxy), `r=1` (frontière), `r>1` (plancher résiduel), sans tolérance de reclassement.
Pour facteurs fixes `f=[0.5,1,2]`, déclarer le facteur conditionnel de covariance `max(f²,r)/max(1,r)` et son carré racine pour l’erreur type.
Ces prédictions supposent optimum/Jacobien/pixels/bornes fixes ; elles ne recalculent aucune covariance ni précision instrumentale.
Vérifier séparément présence de covariance, rang, condition, convergence et bornes ; signaler les conditions absentes ou invalides.
Un facteur calculable ne démontre pas que ces conditions restent valides après un nouveau calcul.
Ne projeter aucun statut d’admission à partir des facteurs. Ne pas appeler cela une validation expérimentale de H3.

**Témoins publics fixés.** Réutiliser les états fictifs D11, enrichir les cas calculés de valeurs déclarées cohérentes.
Cycle déterministe de ratios `0.0625/1/4`, proxy `8` ADU, `nu=100`, dimension `9` ou `7` pour fond constant.
Les témoins scalaires S2D-12 restent `J0=1`, `nu=1`, RSS brute `4` : proxies de base `1/8`, covariances attendues `[4,4,4]` et `[16,64,256]`.
Tests synthétiques : branches et frontière, champs absents, états non exécutés, conditions numériques, erreurs de ratio/valeur, sources/empreintes et chemins, absence d’import numérique, décisions inchangées.

**Attributions et ordre.**

- [x] TS2D13-01 — Coordinateur : publier et vérifier le plan ; épingler sources et deux rapports privés choisis.
- [x] TS2D13-02 — Agent scientifique : seul `examples/audit_stellar_noise_branches.py`, commentaires utiles FR/EN et avis GPL.
- [x] TS2D13-03 — Agent de vérification : seul `tests/test_stellar_noise_branches.py`, revue indépendante et preuves privées. Tests entièrement fictifs.
- [x] TS2D13-04 — Agent documentaire : guides `docs/BRANCHES-BRUIT-T1.md` et miroir EN, chapitre 82 des tutoriels FR/EN, `docs/images/branches-bruit-t1.svg`. Préserver 81 chapitres ; dessin décrit, règles de rédaction du projet.
- [x] TS2D13-05 — Coordinateur : intégrer et publier le code avant les exécutions réservées ; contrôler sources transitives et dépendances. Tests ciblés, témoins publics, puis le seul rapport de mesure réel épinglé. Sorties neuves sous `local/s2d13-control/`, résultats réels privés.
- [x] TS2D13-06 — Coordinateur : revue, documentation FR/EN, SemVer `0.17.0-alpha.17` / `0.17.0a17`, commit, publication et PR. Aucun tag/release ; aucune commande `gar` modifiée. Vérifier GitHub et copies propres.

**Charge et arrêts.** Deux audits complets réservés : un fictif, un JSON réel de 800 états chacun ; démo et témoins algébriques séparés.
Exécuter les tests ciblés une fois, puis seulement les contrôles rendus nécessaires par une correction.
Ordre conservé époque, F1/F2/F3/C1/C2, groupe 00/01/10/11, cinq variantes historiques.
Exécutions séquentielles, vrai PID surveillé, 600 secondes par phase, pic mémoire inférieur à 4 Gio.
Avant chaque phase : RAM libre supérieure à 1 Gio, disque C: supérieur à 3 Gio ; aucune écriture D:.
Échecs et produits partiels gardent code 2 ; code 0 signifie audit complet, pas qualification scientifique.
Après chaque étape, vérifier le quota partagé ; ne pas le consommer artificiellement ou demander une remise à zéro.
H1/H2/H4/H5 et toute lecture réelle de pixels attendent leurs lots distincts publiés.

**Clarification de format après arrêt technique, avant correction du lecteur.** Le code D7 conservé sérialise ses indicateurs `linear_active_bounds` avec le type numérique de sa bibliothèque.
Un indicateur exactement égal à `-1`, `0` ou `1` est admissible au lecteur sous forme entière ou flottante finie.
Refuser booléens, chaînes, fractions et toute autre valeur ; conserver la valeur enregistrée, sans arrondi ni conversion de mesure.
Cette correction concerne uniquement la lecture du nouvel audit ; aucune borne, décision ou source D7 ne change.
Garder l’arrêt technique précédent ; publier le correctif et ses tests avant un nouveau gel et le rejeu.
Les champs `degrees_of_freedom`, `full_parameter_count` et `full_jacobian_rank` gardent leur contrat entier.

**Bilan du 16 décembre 2026.** Sources publiées et figées avant les exécutions. Après les corrections documentées : 28 tests réussis et un ignoré (privilège Windows 1314). Les audits fictif et réel sont complets ; nouveaux détails réels privés. La démo conserve 800 états, dont 796 classés et quatre non exécutés ; branches fictives 266/265/265. Les phases retenues ont été rejouées séquentiellement après confirmation des tests. L’arrêt de préparation du test, le refus du format flottant historique et le chevauchement initial sont conservés dans les preuves privées. Aucune nouvelle mesure, covariance, admission ou cause physique ; prochaine étape distincte H1 sur témoins synthétiques.

## T1-S2D-12 — préparer des hypothèses vérifiables, sans les exécuter

**Livraison documentaire du 16 décembre 2026.** Le protocole est préparé ; les cinq essais restent `not_executed`.
Aucune cause physique n’est établie et aucun nouvel essai n’est lancé.
La version applicative reste `0.17.0-alpha.16` / `0.17.0a16` ; le schéma descriptif du protocole vaut `1.0`.

Départ : PR #57 (`6c13c0c`). Le plan a été committé et publié avant la rédaction détaillée.
Commits vérifiés à distance : `ff23e9607b3853984b1fcc6285bac708ff5ad545`, puis clarification `a1895b7f40e7a7701267a77ea8bf759009790e34`.
Les constats réels viennent seulement des deux rapports JSON S2D-10/S2D-11 explicitement épinglés ; leurs détails restent privés.
Aucun chemin embarqué, FITS, NPY, USB ou catalogue n’a été ouvert. Aucune copie d’observation ou écriture D:.

| Hypothèse préparée | Comparaison prévue |
|---|---|
| H1 — Départ numérique | Cinq départs internes, sans déplacer le guide ni changer les pixels |
| H2 — Information du centre | Centre imposé, forme et fond réoptimisés depuis la même base |
| H3 — Proxy scalaire de bruit | Branche algébrique, puis facteurs `0.5/1/2` à données fixes |
| H4 — Masque et asymétrie | Quatre masques croisés avec deux états d’asymétrie ; comparaisons appariées |
| H5 — Géométrie du contrôle | Perturbation d’un repère, puis de chaque contrôle séparément |

Les [critères techniques FR/EN](docs/PROTOCOLE-HYPOTHESES-T1.md) fixent témoins, prédictions, observations contraires et cas indécidables.
Le [JSON descriptif](docs/protocols/t1-hypotheses.json) reprend grilles, graines, sources, ordre et budgets futurs.
Le [guide illustré](docs/PREPARER-HYPOTHESES-T1.md) explique comment lire ces déclarations sans exécuter les essais.

**Comptes préparatoires.** Le banc commun prévoit 72 bases fictives, sans aucune image générée ici.
H4 prévoit 32 cellules sur quatre bases, dont 28 dérivés supplémentaires.
Les interventions prévoient H1 : 1440 cas ; H2 : 400 cellules ; H3 : 864 cas ; H4 : 256 cas de masque ; H5 : 33 cas de coordonnées.
Ces nombres ne sont pas des résultats ; les six perturbations nulles répétées de H5 ne sont pas indépendantes.
Le futur lot devra aussi compter ses témoins, bases réutilisées et états complets.

**Décisions conservées.** Guides, rôles, alias, E0, moteurs, seuils et résultats historiques restent intacts.
Aucun meilleur départ sélectionné, remplacement de référence ou réadmission rétroactive.
Les tolérances diagnostiques `1e-3` pixel et `1e-6` relatif ne remplacent aucun seuil historique.
Une erreur formelle plus petite ne démontre pas une meilleure mesure ; plusieurs hypothèses peuvent coexister.
Les contrôles indécidables restent indécidables, sans probabilité de cause ni précision instrumentale annoncée.

- [x] **TS2D12-01 — Publier et préserver.** Coordinateur : plan puis clarification publiés et vérifiés ; rapports privés épinglés et 266 fichiers de code, contrats et version conservés.
- [x] **TS2D12-02 — Préparer le protocole scientifique.** Agent scientifique : protocoles FR/EN, JSON et note privée. Sources fixes et deux JSON épinglés seulement ; aucun pixel ou essai.
- [x] **TS2D12-03 — Rendre la préparation reproductible.** Agent documentaire : guides FR/EN, chapitre 81 des tutoriels et SVG décrit. Les 80 chapitres précédents sont conservés ; commandes identiques dans les deux langues.
- [x] **TS2D12-04 — Vérifier sans exécuter les essais.** Agent de vérification : revue indépendante des statuts, nombres, liens, grilles, confidentialité et conservation. Contrôles documentaires, sans tests scientifiques réussis revendiqués.
- [x] **TS2D12-05 — Revue et livraison.** Coordinateur : intégration, revue, commit et publication ; README, INSTALL, CHANGELOG, VERSIONING et ROADMAP FR/EN synchronisés. Aucun Git par agent, tag ou release.

Les preuves documentaires restent dans `local/s2d12-control/`, ignoré.
Le rendu du SVG et une colonne étroite ont été examinés ; aucun audit global ou essai débutant n’est revendiqué.
Le manuel DITA des commandes `gar` reste inchangé, car aucune commande ne change.

**Prochaine étape distincte.** Publier un plan d’exécution complet, puis vérifier les champs disponibles et les branches algébriques de H3.
Commencer ensuite par H1 sur témoins synthétiques ; H2/H4 et H5 suivent leurs propres contrôles.
Sceller sources, dépendances, entrées, ordre, comptes complets et petits lots avant exécution.
Budgets prévus : 600 secondes par lot, pic mémoire inférieur à 4 Gio, RAM libre supérieure à 1 Gio et disque libre supérieur à 3 Gio.
Conserver les interruptions et chaque cas non exécuté. Cette préparation n’autorise aucune analyse réelle ou fouille générale.
T1, UTC, orientation, identité, mobilité, photométrie et soumissions restent ouverts.

## T1-S2D-11 — expliquer les refus enregistrés, sans nouvelle mesure

Départ : PR #56 (`83ec69a`), version `0.17.0-alpha.15`. Le prochain travail examine les JSON déjà conservés de S2D-10. Expliquer comment les refus des profils de référence bloquent leurs groupes et distinguer un refus de contrôle ultérieur. Aucun FITS, NPY, pixel, catalogue ou USB lu ; aucun ajustement, recalage, recherche d'association, nouvelle étoile, remplacement de référence ou changement de seuil. Les résultats et moteurs historiques restent intacts.

**Contrat du diagnostic.** Nouveau outil séparé `examples/diagnose_stellar_parity_refusals.py`, bibliothèque standard seulement. `diagnose REPORT --expected-sha HEX --output OUT` exige le SHA-256 du seul rapport explicitement nommé. Lire uniquement ce JSON ; ne jamais suivre ses chemins de poses, plan, figures ou preuves. Refuser doublons, valeurs non finies, rapport incomplet ou invalidé, empreinte différente, groupes/variantes manquants ou états incohérents. Écriture seulement dans une nouvelle sortie sous `local/`, sans lien symbolique ou point de réanalyse. Vérifier sources et rapport avant/après ; code 2 pour incident technique, code 0 pour un diagnostic complet conservant les refus.

Le diagnostic reprend les décisions enregistrées, sans les recalculer. Énumérer les 8 époques, 40 profils, 160 groupes de mesure, 800 états de variante et 32 recalages de groupe. Distinguer primaire refusé, sensibilité refusée, état non exécuté après primaire et refus de contrôle de recalage. Ne pas compter les états non exécutés comme quatre nouvelles causes primaires. Pour chaque groupe de référence indisponible, relier les profils réellement refusés à ses huit indisponibilités, vérifier R/T absents et conserver toutes les raisons. Distinguer repères de calcul et contrôles obligatoires : un contrôle de référence refusé peut aussi bloquer le groupe. Garder les identités E0 construites et les marqueurs d'extrapolation descriptifs.

**Valeurs et limites.** Afficher les métriques déjà enregistrées, leurs unités, le seuil figé correspondant et leur provenance de source. Conserver 0.5 pixel pour l'incertitude formelle du centre et la distance de sensibilité, 5 pour le proxy de résidu pondéré, 1.5 pixel pour le résidu de contrôle du recalage. Sources D7/D8 et raccord D10 épinglés, sans import de leurs calculateurs. La décision enregistrée fait autorité ; une valeur sous une borne ne démontre pas à elle seule l'admission. Valeur absente = absente, jamais zéro. Conserver toute raison inconnue avec le statut « non mappée », sans invention de cause physique. Aucune covariance intergroupe ou incertitude absolue déduite ; le diagnostic explique une règle du logiciel, pas l'origine instrumentale de l'écart.

**Exemple public déclaré.** `demo OUT` crée un JSON fictif de huit époques et cinq profils, schema distinct `gar-stellar-parity-refusal-fixture-1`, explicitement sans pixels ni ajustement. Tous les états sont nominaux sauf : E0/F2/parity_01 primaire refusé avec incertitude 0.8 pixel ; E0/C2/parity_00 variante radius_14 refusée avec distance 0.9 pixel ; E5/parity_11 contrôle C1 refusé avec résidu 2.4 pixels. Déclarer les quatre sensibilités non exécutées du primaire refusé et les deux groupes de référence indisponibles aux huit époques, sans R/T. Les autres mesures restent admises ; E0 valide est construit. Ce sont des décisions fictives écrites pour apprendre, pas des détections ou une reproduction des nombres privés. Les tests couvrent aussi une raison inconnue, sans la forcer dans cet exemple.

- [x] **TS2D11-01 — Publier et épingler.** Coordinateur : plan FR/EN committé, publié et commit distant vérifié avant code. Deux rapports existants (réel privé et atelier fictif S2D-10) épinglés en privé, sans ouvrir d'images. Réserve C: contrôlée, aucune écriture D:, archive ou USB.
- [x] **TS2D11-02 — Expliquer les états.** Agent diagnostic logiciel : uniquement `examples/diagnose_stellar_parity_refusals.py`. Produire `diagnosis.json`, `report.md` bilingue et `reasons.svg` décrit, à partir des seuls nombres enregistrés. Matrice de propagation par groupe et époque, catalogue des raisons et valeurs, distinction mesure/recalage, attribution des blocages de référence et contrôles tardifs. Retrouver les totaux du rapport sans masquer un refus ; aucune nouvelle admission. Les sorties d'un rapport privé restent privées.
- [x] **TS2D11-03 — Tester sans images.** Agent vérification : uniquement `tests/test_stellar_parity_refusals.py` et note privée. Fixtures JSON distinctes du réel, cas primaire/sensibilité/contrôle/inconnu, valeur absente et égalité exacte à la borne, corruption, doublons et ledger incomplet. Interdire toute ouverture des chemins embarqués, tout FITS/NPY, import de NumPy/Scipy/Astropy/Photutils/Pillow, réseau et génération d'ancien réservé. Tester source/entrée modifiée, sortie existante et refus conservés. GPL-3.0-or-later et commentaires/docstrings FR/EN utiles.
- [x] **TS2D11-04 — Geler puis appliquer.** Coordinateur : tests ciblés, sources stabilisées publiées, export propre sans les 16 FITS publics. Exécuter l'exemple déclaré et son diagnostic ; diagnostiquer ensuite les deux rapports S2D-10 épinglés, sans rejouer leurs calculs. Une passe JSON privée seulement ; conserver tout incident et toute explication partielle. Source et entrée hachées avant/après, progression ou état partiel conservé. PID réel et ressources surveillés, 600 secondes, pic <4 Gio, RAM disponible >1 Gio, disque >3 Gio. Ces contrôles ne mesurent aucune performance sur images.
- [x] **TS2D11-05 — Vérifier la fidélité.** Recompter les états avec une lecture JSON indépendante. Vérifier les groupes de référence, chaque absence de R/T, les rôles, les identités E0, la conservation des refus et les causes inconnues. Aucun seuil évalué pour réadmettre une mesure, aucune sélection après résultat. Les conclusions détaillées réelles, valeurs et graphiques restent dans `local/` ignoré ; le public ne reçoit que l'exemple fictif et le statut générique du diagnostic.
- [x] **TS2D11-06 — Documenter et intégrer.** Agent documentaire : `docs/EXPLIQUER-REFUS-PAR-GROUPE.md`, miroir EN, append tutoriel 80 FR/EN et `docs/images/expliquer-refus-par-groupe.svg`. Préserver les 79 chapitres. Expliquer dès 10 ans avec accompagnement : valeur observée, seuil, raison enregistrée, blocage hérité et contrôle indépendant. Normes du projet, mêmes commandes/unités/limites et images décrites FR/EN ; aucun résultat réel nouveau publié. Coordinateur : README, ROADMAP, CHANGELOG, VERSIONING et SemVer `0.17.0-alpha.16` / `0.17.0a16`, revue, PR, GitHub et copies propres synchronisées. Aucun Git par agent ni tag/release.

Fin : diagnostic fidèle et traçable des seuls rapports conservés, ou incident explicitement gardé. Une explication de refus n'est ni une correction ni une cause physique démontrée. Toute nouvelle expérience instrumentale, modification de modèle ou sélection devra avoir son propre plan avant exécution. Aucune nouvelle analyse d'image réelle, détection de mobile, identité ou qualification UTC ; T1 et la fouille générale restent ouverts.

**Bilan S2D-11 — 16 décembre.** Sources publiées `89ad27cc`, export propre783 contenus Git sans16FITS publics. Les17 tests passent, avec un lien symbolique ignoré. Exemple déclaré et diagnostics des deux rapports S2D-10 complets, code0, sources et entrées intactes, sans images, import numérique ou chemin embarqué suivi. Les états et les décisions sont conservés : pas de nouvelle admission. L’exemple fictif contient deux groupes de référence bloqués et un refus tardif de contrôle ; les détails réels restent privés. Le [guide illustré](docs/EXPLIQUER-REFUS-PAR-GROUPE.md) et le tutoriel80 FR/EN séparent valeur, seuil, décision et propagation. Prochaine étape : préparer des hypothèses vérifiables à partir des diagnostics privés, sans retoucher les décisions passées ni conclure à une cause physique. Toute nouvelle expérience exigera un plan distinct. T1 et la fouille générale restent ouverts.

## T1-S2D-10 — essai guidé limité sur copies FITS réelles

Départ : PR #55 (`bcb2423`), version `0.17.0-alpha.14`. Le mainteneur autorise explicitement cet essai limité sur les copies locales, sans USB. S2D-9 qualifie uniquement son domaine NPY fictif ; son verdict reste inchangé. Ajouter un raccord FITS séparé, vérifier ce raccord sur des fichiers fictifs, puis mesurer les huit poses déjà choisies. Aucun changement de moteur, seuil, ancien résultat ou sélection selon les nouveaux scores.

**Sélection fixée.** Réutiliser les huit identités, empreintes, heures déclarées et quarante guides du manifeste local historique, avec E0 comme référence. Les sources sont les copies déjà présentes sur disque interne. Le coordinateur copie uniquement ces huit chemins nommés vers `local/s2d10-inputs/E0.fit` à `E7.fit`, avec empreintes avant/copie/après. Aucun parcours d'archive, accès USB, déplacement, nettoyage ou écriture sur D:. Manifestes et coordonnées détaillés restent privés.

Les anciens rôles sont conservés avec des alias explicites : F1=U3, F2=F2, F3=C2 pour le calcul ; C1=U1, C2=C1 pour le contrôle. Ces alias ne changent ni guide ni rôle historique. Garder la table dans le plan privé et chaque résultat pour permettre le retour aux labels sources. Le nouveau raccord utilise ainsi les cinq labels canoniques attendus par les validateurs D7/D8, sans modifier leurs variables globales. Aucune nouvelle sélection, association ou étoile de secours.

**Lecture native conservée.** Réutiliser exactement `inspect_natural_session._read_header/_read_image` (source S1 épinglée). Prélecture avant pixels ; une seule lecture de pixels par pose, en lecture seule, sans memmap. Conserver BSCALE/BZERO appliqués une fois par Astropy, puis copie float64 ; x=colonne, y=ligne, forme NumPy [NAXIS2,NAXIS1]. Aucun dématriçage, transpose, retournement, interpolation, rotation ou conversion de couleur d'après l'en-tête. Parités globales définies par les indices natifs seulement. BAYERPAT, orientation physique, datation UTC et instant représentatif d'exposition restent non qualifiés.

**Vérification du lecteur.** Une commande `qualify-reader` crée quatre petits FITS fictifs 64×80 : motif signé `3*x+181*y-5000` avec BSCALE/BZERO (1,0), puis (2,100) ; motif flottant `3*x+181*y+.125` ; motif uint16 `3*x+181*y+32768`. Le résultat décodé doit égaler la formule indépendante, sans inversion d'axes ou de parités, avec mêmes dimensions et descripteur avant/après. L'égalité float est exacte pour ces valeurs représentables. Écrire les fixtures seulement dans la sortie neuve ; leur rapport est lié aux sources/dépendances courantes. Cela vérifie ce contrat logiciel, pas toutes les variantes FITS ou un instrument.

Un atelier `demo` ouvert fournit huit FITS fictifs 288×288 avant l'essai réel. Cinq ancres : F1=(50.3,52.7), F2=(216.8,64.5), F3=(128.6,224.1), C1=(105.2,130.3), C2=(232.4,200.9). Décalages des quatre groupes : [(-.2,.3),(.4,-.25),(.2,.45),(-.4,-.3)]. Largeur gaussienne 2.2 pixels, flux coefficient 230000 ADU, fond 7000 ADU et bruit normal sigma150 ; graines PCG64 `2026121611+k`. Angles E0..7 : [0,.1,-.2,.2,-.15,.25,-.3,.05] degrés ; translations [(0,0),(.5,-.7),(-1,1.1),(1.5,.8),(-1.6,-.6),(.9,1.4),(-1.3,1.6),(1.9,-1.2)]. Intégration gaussienne séparable par erf, différente du PRF de production. Guides = ancres transformées par le mouvement, arrondies avec floor(v+.5). Cet atelier est un exemple ouvert, pas un nouveau réservé indépendant. Son résultat est mesuré, jamais présumé ; aucun ajustement sur ses scores ou sur le réel.

**Contrat de mesure.** Appeler les parents figés `fit_star`, `adapt_profiles`, `register_epoch` dans cet ordre. Conserver les vingt états de variante par étoile, les refus par groupe et leurs causes. Trois F calculent, deux C vérifient sans participer au calcul : triangle >=20 pixels, RMS <=1.5 pixel et chaque contrôle <=1.5 pixel, critères du modèle D7 intacts. Aucun centre ou R/T global. Une référence refusée bloque son groupe aux huit époques sans remplacement. E0 est construit, non indépendant. L'extrapolation reste descriptive ; les contrôles réels ne sont pas forcés à imiter la géométrie du banc fictif.

- [x] **TS2D10-01 — Publier et sceller.** Coordinateur : publier ce plan FR/EN avant code et vérifier le commit distant. Sélection privée préparée sans décodage, liée au sceau historique ; copier les seuls huit FITS locaux explicitement nommés, puis les rendre entrées de lecture seulement. Réserver les nouveaux travaux à C:, avec espace et mémoire contrôlés. Aucun accès aux supports sources ou requête astronomique.
- [x] **TS2D10-02 — Raccorder sans changer les parents.** Agent vérification : nouveau `examples/measure_stellar_parity_fits.py` seulement. Commandes `qualify-reader`, `demo`, `measure`, pas de commande `gar` ajoutée. Valider un plan strict de huit poses, guides/rôles/E0, alias, empreintes et chemins locaux. Le réel exige une autorisation limitée explicite dans ce plan, le rapport courant du lecteur et le bilan S2D-9 complet, positif et épinglé, avec parents/dépendances identiques. Cette autorisation ne transforme pas l'ancien bilan synthétique en reçu réel.
- [x] **TS2D10-03 — Tester sur du fictif.** Agent diagnostic : nouveau `tests/test_stellar_parity_fits.py` seulement et revue privée. Oracles asymétriques, BSCALE/BZERO, uint16, dimensions/axes/parités, saturation après échelle, guides hors bord, refus de référence local, corruption des preuves, plan incomplet et sortie déjà présente. Tester un incident de lecture distinct des refus scientifiques. Aucun vrai FITS dans les tests, aucun nouveau réservé D9 généré ou rejoué. Code/commentaires utiles FR/EN et avis GPL-3.0-or-later.
- [x] **TS2D10-04 — Geler et vérifier avant le réel.** Coordinateur : tests ciblés, publication des sources stabilisées et export propre sans les 16 FITS publics. Exécuter `qualify-reader`, puis `demo` et sa mesure ; conserver leurs résultats et contrôler le raccord. Vérifier les empreintes des entrées et sources avant/après. Calculs séquentiels, vrai PID, 600 secondes par phase, pic <4 Gio ; garder les contrôles S1 plus stricts (disque >=3 Gio+512 Mio, mémoire >=estimation+1 Gio), en plus de la garde extérieure.
- [x] **TS2D10-05 — Mesurer les huit copies fixées.** Coordinateur seul : après contrôles précédents, lancer une seule passe réelle sur les copies C: scellées. Produire le registre des huit poses, 40 profils, 160 groupes de mesure, 800 états de variante et 32 recalages de groupe, y compris les refus. Ces nombres définissent le périmètre, pas des admissions attendues. Conserver progression, bilan complet, empreintes, images privées et éventuels incidents. Une erreur technique donne code 2 et invalide les produits ; les poses restantes gardent leur raison de non-traitement, sans faux profil. Un bilan complet avec refus scientifiques peut rendre 0. Ne jamais changer guides, seuils, E0 ou étoiles après le résultat.
- [x] **TS2D10-06 — Expliquer et intégrer.** Agent documentaire : `docs/ESSAI-FITS-PAR-GROUPE.md`, miroir EN, append tutoriel 79 FR/EN et `docs/images/essai-fits-par-groupe.svg`. Préserver les 78 chapitres ; enseigner le parcours avec l'atelier fictif, les mêmes commandes/unités/limites et les normes de rédaction habituelles. Le schéma public est fictif et décrit ; les nouvelles vignettes réelles restent privées et identifiées comme telles. Coordinateur : résultats privés accessibles au mainteneur, README, ROADMAP, CHANGELOG, VERSIONING et SemVer `0.17.0-alpha.15` / `0.17.0a15`, revue, PR et synchronisation GitHub. Aucun Git par agent, tag/release ou publication de nouvelles données privées.

**Fin et limites.** Bilan traçable de l'essai ou incident conservé, sans taux de réussite réel présumé. Les résidus des contrôles sont des contrôles internes, pas une erreur absolue par rapport au ciel. Aucun ajustement de comète, nouveau candidat, identité, mouvement, WCS, photométrie ou horloge qualifié. Les heures restent celles déclarées ; aucun milieu d'exposition ou vitesse n'en est déduit. Aucune fouille générale. Un refus reste un résultat utile. Les anciennes sources, recettes, scores, rapports et données restent intacts.

**Bilan S2D-10 — 16 décembre.** Gel publié `0baa5b93`, export propre 778 contenus Git sans les 16 FITS publics. Les 127 tests propres passent, avec un lien symbolique ignoré ; 36 nouveaux tests inclus. Lecteur fictif 4/4 et atelier complet vérifiés : 40 profils, 160 groupes, 800 variantes et 32 recalages admis dans cet atelier seulement. Essai limité réel exécuté et complet, sources/copies/preuves intactes ; refus conservés sans changement de guides ou seuils. Les nouveaux résultats et médias réels restent privés. Les incidents préalables de ressources/lanceur sont conservés séparément. Le [guide illustré](docs/ESSAI-FITS-PAR-GROUPE.md) et le tutoriel79 FR/EN utilisent seulement le fictif. Aucune qualification de mouvement, identité ou précision instrumentale. Prochaine étape : examiner les refus du bilan privé avec leurs contrôles, sans changer le protocole après résultats. T1 et la fouille générale restent ouverts.

## T1-S2D-9 — chaîne complète guidée sur images fictives nouvelles

Départ : PR #54 (`1a150af`), version `0.17.0-alpha.13`. Vérifier ensemble le modèle par groupe S2D-7, son adaptateur et le recalage S2D-8, sans modifier leurs sources ou critères. Les entrées sont de nouveaux tableaux NPY synthétiques ; aucun lecteur FITS, détecteur automatique, objet mobile ou donnée réelle n'est qualifié ici.

**Recette fixée avant code.** Trois scènes A/B/C, huit époques E0..E7 et cinq étoiles F1/F2/F3/C1/C2 : 24 images de 384×384 pixels, 120 profils, 480 groupes de mesure et 2400 états de variante. Fond constant 8000 ADU ; coefficient de flux total par groupe et étoile 200000 ADU. A : largeur gaussienne 2 pixels pour chaque groupe, sans bruit. B/C : largeurs [1.6,2.1,2.8,2.3] pixels dans l'ordre parity_00/01/10/11, bruit normal indépendant d'écart type 250 ADU. Aucune corrélation x/y. Ces groupes et mouvements inventés ne représentent pas les couleurs ou la physique du Seestar.

Ancres F1=(68.35,72.65), F2=(316.45,84.25), F3=(172.85,310.55), C1=(132.75,173.45), C2=(324.65,283.15). Ajouter à chaque ancre les décalages de groupe [(-.45,.25),(.65,-.35),(.15,.55),(-.30,-.65)]. Angles de base E0..7 en degrés : [0,-.21,.34,-.18,.42,-.37,.26,-.45]. Translations de base : [(0,0),(1.1,-1.5),(-1.8,2.2),(2.7,.8),(-2.2,-1.7),(1.9,2.6),(-2.8,1.3),(3.2,-2.4)]. Pour le groupe q et l'époque k : angle = angle_base[k]+.08*q*k/7 ; translation = translation_base[k]+(.35,-.25)*q*k/7. Courant vrai = Q×référence vraie+translation, autour de (0,0). Le guide est l'ancre transformée par le seul mouvement de base, arrondie au pixel avec floor(v+.5). Aucun centre ajusté ou moyen entre groupes ne fournit le guide.

Un nouveau générateur intègre directement les densités gaussiennes séparables sur le carré du pixel, par Gauss-Legendre 32 et 64 points. Il n'importe ni le PRF de production ni l'ancien générateur. Vérifier une différence maximale <=0.0001 ADU après somme des cinq étoiles, avant bruit et masque. B/C : `numpy.random.Generator(PCG64(2026121609+100*s+k)).normal(0,250,shape)`, avec s=1/2 pour B/C ; un tirage complet par image. A sans tirage. Aucun ancien tableau, bruit, résultat ou réponse n'est réutilisé.

C/E0 uniquement : remplacer par NaN les seuls pixels de parity_10 dans l'anneau de rayon 16 à 24 inclus autour du guide F2. Cela rend son fond insuffisant. Ne pas masquer tout le disque : la dilatation historique du masque bloquerait aussi les groupes sains. Le lecteur accepte exactement ce masque déclaré et refuse tout autre NaN, infini, saturation >=65000, type, forme ou longueur NPY erronés. Les réponses, centres vrais et transformations inverses restent séparés des prédictions.

**Contrat conservé.** Trois repères F calculent chaque transformation ; deux contrôles C en sont exclus. Conserver hauteur >=20 pixels, RMS des repères <=1.5 pixel et chaque contrôle <=1.5 pixel. C1 est intérieur et C2 extérieur au triangle de référence. Pas de centre ou R/T global, choix de remplaçant, association, modification de seuil ou ajustement après réservé. E0 réutilise exactement ses propres mesures en référence ; son identité n'est pas un test indépendant.

- [x] **TS2D9-01 — Publier et vérifier les ressources.** Coordinateur : plan FR/EN committé, publié et commit distant vérifié avant code. Sources D7/D8 épinglées. Nouveaux travaux sous `local/s2d9-*` sur C:, aucun déplacement ou nettoyage. Après alerte initiale à 2.7 Gio, mainteneur signale la place libérée ; relevé à environ 7.7 Gio. Recontrôler >3 Gio disque et >1 Gio mémoire disponible avant calcul. Aucun USB, FITS réel ou réseau astronomique.
- [x] **TS2D9-02 — Assembler sans changer les moteurs.** Agent vérification : `examples/validate_stellar_parity_pipeline.py` seulement. Trois phases `prepare`, `predict`, `compare`, nouvelles entrées, progression, sources/dépendances hachées avant/après, validation stricte du manifeste, tableaux et résultats. Pendant `predict`, appeler les parents figés `fit_star`, `adapt_profiles` et `register_epoch`, conserver tous les groupes et variantes, puis sceller avant réponses. Aucun accès aux réponses ou appel au générateur en prédiction.
- [x] **TS2D9-03 — Tester avec d'autres données.** Agent diagnostic : `tests/test_stellar_parity_pipeline.py` seulement et revue privée. Oracles sur d'autres triangles et pixels, masque local, corruption des entrées, sources, scellement et lots incomplets. Interdire l'appel du générateur réservé pendant le développement ; doubles d'E/S explicitement différents. Tests utiles sans modifier les parents ou recalculer d'anciens résultats. Commentaires/docstrings FR/EN et GPL-3.0-or-later pour le nouveau code.
- [x] **TS2D9-04 — Geler puis réserver les images.** Coordinateur : tests ciblés sous surveillance, sources stabilisées committées/publiées, export propre sans les 16 FITS publics. Alors seulement générer les 24 images neuves et les réponses séparées. Prédire les 120 profils et 96 recalages de groupe, sceller avant comparaison. Trois phases séquentielles, vrai PID, dix minutes par phase, pic <4 Gio, RAM disponible >1 Gio et disque >3 Gio. Garder interruptions, refus et fichiers partiels ; aucun réglage sur réponses.
- [x] **TS2D9-05 — Appliquer les cibles fixées.** A/B : 80 profils et 320 groupes de mesure admis, 1600 variantes admises ; maximum d'erreur de centre <=0.5 pixel et norme du biais médian <=0.15 pixel séparément pour chaque scène et groupe. A/B hors E0 : 56/56 recalages et 14/14 époques admis ; erreur maximale sur 280 sondes vraies <=0.5 pixel. C : F2/parity_10/E0 refusé, ses quatre sensibilités non exécutées ; 39 autres profils et 159 autres groupes de mesure admis. Son groupe de recalage reste indisponible aux huit époques, sans R/T, autres 24 groupes admis. Total attendu : 119 profils admis, 479 groupes de mesure admis ; 88 recalages admis et 8 indisponibles. Les 11 identités E0 admises sont construites. Cibles et bilan complet distincts : code 2 possible pour cibles échouées, sans échec technique. Biais et erreurs restent stratifiés, sans moyenne entre groupes.
- [x] **TS2D9-06 — Expliquer et livrer.** Agent documentaire : `docs/VALIDER-CHAINE-PAR-GROUPE.md`, miroir EN, append tutoriel 78 FR/EN et `docs/images/chaine-par-groupe.svg`. Préserver les 77 chapitres et guides historiques. Expliquer guidage, mesures, contrôles, masque d'anneau, E0 et portée synthétique ; mêmes exemples, unités et limites FR/EN, schéma décrit et pédagogie accompagnée dès 10 ans. Coordinateur : README, ROADMAP, CHANGELOG, VERSIONING et SemVer `0.17.0-alpha.14` / `0.17.0a14`, revue, PR, publication et copies propres synchronisées. Aucun Git par agent, tag/release ou commande `gar` ajoutée.

**Portée du bilan.** `synthetic_image_pipeline_targets_passed` rapporte les seules cibles ci-dessus ; `synthetic_image_pipeline_qualified` reprend ce verdict pour ce domaine fictif guidé précis. Les marqueurs des parents décrivent toujours leur propre contrat limité. `fits_reader_qualified=false` et `real_images_authorized=false`, sans reçu réel, quelle que soit l'issue. Un succès n'établit ni détection automatique, précision de ciel, qualification UTC, récupération de mobiles ou cause des refus réels. Un échec complet est un résultat à conserver. Après ce banc, préparer séparément toute passe sur copies réelles avec son périmètre et ses critères ; T1 et la grande fouille ne sont pas clos.

**Bilan S2D-9 — 16 décembre.** Sources stabilisées publiées `e4ee982a` ; export propre de 773 contenus Git vérifiés, sans les 16 FITS. Les 91 tests propres passent (48 nouveaux, 43 historiques) ; un test de lien symbolique est ignoré. Les 24 images réservées sont générées après ce gel publié. Les trois phases rendent 0 sous surveillance du vrai PID, sans incident, changement de source ou d'entrée. Les prédictions sont scellées avant réponses. A/B satisfont 56/56 recalages et 14/14 époques hors E0 ; erreur maximale de transformation 0,310254 pixel sur 280 sondes vraies. Maximum d'erreur des centres A/B : 0,317870 pixel ; maximum de norme du biais médian par scène/groupe : 0,026101 pixel. C refuse exactement le groupe de mesure prévu et bloque ses huit recalages, sans R/T ; les autres groupes restent admis. Bilan global : 119 profils et 479 groupes de mesure admis ; 2395 variantes admises, 1 refusée et 4 non exécutées ; 88 recalages admis et 8 indisponibles. Les 11 identités E0 ne sont pas indépendantes. La qualification porte seulement sur le domaine fictif guidé décrit ; aucun lecteur FITS, détecteur, mouvement, précision instrumentale ou image réelle qualifié. Le [guide illustré](docs/VALIDER-CHAINE-PAR-GROUPE.md) et le tutoriel 78 FR/EN présentent ces limites. Prochaine décision : préparer un essai limité sur copies réelles, avec guides, références, contrôles, datation déclarée et critères fixés ; aucune grande fouille automatique autorisée par ce seul banc. T1 reste ouvert.

## T1-S2D-8 — recalage et contrôles séparés par groupe

Départ : PR #53 (`d2c0123`), version `0.17.0-alpha.12`. Les quatre centres du modèle S2D-7 restent distincts. Définir maintenant quatre recalages, sans moyenner les centres ou les transformations. Ce lot vérifie un contrat de coordonnées déclarées uniquement. Il ne qualifie pas la chaîne de pixels et ne produit aucun reçu autorisant les images réelles.

**Contrat fixé.** Trois repères F1/F2/F3 calculent chaque transformation ; deux contrôles C1/C2 la vérifient sans participer à son calcul. Rôles distincts et fixés avant analyse, mêmes étiquettes dans chaque groupe. Le calcul rigide reprend explicitement la formule SVD historique : référence = R × courant + T, rotation de déterminant +1, sans échelle, cisaillement, recherche d'association ou remplacement de point. Conserver hauteur minimale du triangle 20 pixels, RMS des repères <=1,5 pixel et chaque contrôle <=1,5 pixel. Aucune modification des modèles, sources ou seuils historiques.

API séparée : `register_epoch(current_by_group, reference_by_group, training_labels=..., control_labels=..., is_reference=...)`. Chaque dictionnaire contient `parity_00/01/10/11`, puis les cinq étiquettes et leurs mesures `{accepted, centre_native_pixels}`. Le nouvel adaptateur `adapt_profiles` extrait les groupes du format S2D-7 exact, vérifié par son validateur figé ; il ne calcule aucun centre. Un groupe exige ses cinq mesures admises, côté référence et courant. Un refus bloque ce groupe ; les autres restent diagnostiqués. L'époque complète exige les quatre groupes admis. Aucun R/T global, covariance de recalage, covariance entre groupes, identité ou mouvement validé.

E0 est une identité par construction, jamais un contrôle indépendant. Quand `is_reference=true`, les mesures courantes doivent être identiques à celles de référence avant d'imposer cette identité. Une référence refusée bloque le groupe pour toutes les époques ; aucun repère de secours. Les coordonnées non finies, rôles incohérents et entrées incomplètes ne sont jamais remplacés par zéro. Conserver quatre états et les raisons. Les contrôles hors du triangle portent un marqueur d'extrapolation ; ce marqueur descriptif ne devient pas un nouveau seuil d'admission.

**Réservé interne limité aux coordonnées.** Générer seulement après publication des sources stabilisées, jamais durant le développement. Paramètres de fabrication connus et fixés ici ; aucune certification externe ou cécité du générateur n'est revendiquée. Quatre scénarios A/B/C/D, huit époques chacun, quatre groupes : 32 époques et 128 états. A est nominal. B ajoute (+6,−4) pixels à la mesure courante C2 du seul groupe parity_01 à E3, en la déclarant admise pour tester le contrôle. C déclare F2 de parity_10 refusé dans la référence E0, qui bloque ce groupe aux huit époques. D place les trois repères de référence de parity_11 sur (70,180), (190,180), (310,180), avant bruit, pour tester la géométrie dégénérée ; les autres groupes restent nominaux.

Ancres natives F1=(60.2,60.4), F2=(330.5,65.6), F3=(190.7,335.8), C1=(120.2,160.3), C2=(336.4,300.9). Ajouter les décalages de groupe (x,y), dans l'ordre parity_00/01/10/11 : F1=[(−.6,.3),(.8,−.4),(.2,.7),(−.4,−.6)] ; F2=[(.4,−.2),(−.7,.5),(.6,.1),(−.2,−.8)] ; F3=[(−.3,−.5),(.5,.6),(−.8,.2),(.7,−.1)] ; C1=[(.2,.4),(−.6,−.3),(.3,−.7),(−.5,.8)] ; C2=[(−.7,.1),(.4,−.6),(−.1,.5),(.8,.3)]. L'exception D remplace ces trois positions de repères pour son seul groupe défectueux.

Angles de base E0..7 en degrés : [0,.18,−.27,.39,−.44,.31,−.56,.47]. Translations de base : [(0,0),(1.3,−1.8),(−2.4,2.7),(3.2,1.1),(−2.9,−2.1),(2.4,3.6),(−3.6,1.7),(4.1,−2.8)]. Pour l'indice de groupe q=0..3 et l'époque k=0..7 : angle = angle_base[k] + .12×q×k/7 ; translation = translation_base[k] + (−.7,.6)×q×k/7. Courant vrai = Q × référence vraie + translation, rotation autour de (0,0). Ces mouvements différents entre groupes sont des cas logiciels inventés, pas un modèle physique du Seestar.

Ajouter à chaque coordonnée un bruit gaussien d'écart type .03 pixel, avec `random.Random(2026121610 + 1000*s + 100*q + 10*k + i).gauss(0,.03)` : s=0..3 pour A..D et i=0..4 pour F1,F2,F3,C1,C2 ; deux tirages successifs x puis y. À k=0, copier exactement les mesures de référence en courant. Les positions vraies, inverses Q.T/−Q.T×T et états attendus restent dans le fichier de réponses séparé. Aucun tableau, pixel, FITS ou ancien réservé réutilisé.

- [x] **TS2D8-01 — Publier et préserver.** Coordinateur : plan FR/EN committé, publié et vérifié avant code. Sources antérieures épinglées ; nouveaux fichiers privés sous `local/s2d8-*` sur C:, réserve disque >3 Gio. D: et anciens résultats conservés, sans déplacement ni nettoyage. Aucun USB ou catalogue.
- [x] **TS2D8-02 — Isoler le recalage.** Agent moteur : seulement `examples/register_stellar_parities.py`. Copie explicite de la petite formule rigide historique, avec filiation et invariants vérifiés ; aucun import d'un détecteur ou ajustement d'image. Adaptateur de profils appuyé sur le validateur S2D-7 exact `16c6558a`, sans changer ce parent. API, raisons et limites documentées FR/EN, GPL-3.0-or-later et titulaire.
- [x] **TS2D8-03 — Tester sans exposer le réservé.** Agent vérification : `examples/validate_stellar_parity_registration.py`, `tests/test_stellar_parity_registration.py`, `tests/test_stellar_parity_registration_validation.py` et notes privées. Oracles de rotation/translation sur d'autres triangles, contrôles exclus, reflet/échelle refusés, admission par groupe, référence E0 exacte, extrapolation, source/entrée modifiée et lots incomplets. Les doubles de profils ne démontrent aucun ajustement de pixel. Aucun appel au générateur réservé, aucune de ses mesures ou réponses durant le développement ; les tests d'E/S utilisent d'autres coordonnées et graines explicites.
- [x] **TS2D8-04 — Geler puis réserver.** Coordinateur : tests ciblés, sources stabilisées publiées, export propre sans les 16 FITS. Ensuite seulement préparer les 32 entrées et réponses séparées, prédire les 128 états et sceller la liste complète avant comparaison aux réponses. Hacher sources, bibliothèques et entrées avant/après ; conserver refus et interruptions. Calculs lourds séquentiels avec vrai PID, dix minutes, pic <4 Gio, RAM disponible >1 Gio et disque >3 Gio.
- [x] **TS2D8-05 — Vérifier les critères fixés.** A : 28/28 recalages hors E0 admis et 7/7 époques complètes hors E0 ; erreur maximale de transformation <=0,5 pixel sur les cinq positions vraies de chaque groupe hors E0. B : contrôle défectueux de parity_01/E3 refusé, trois autres groupes encore examinés/admis et époque E3 non admise. C : parity_10 indisponible aux huit époques, sans R/T, trois autres groupes conservés ; aucune époque complète admise. D : idem pour parity_11 géométriquement défectueux. Identités E0 valides marquées non indépendantes ; marqueurs C1 intérieur/C2 extrapolé vérifiés dans A. Garder tout échec sans ajuster les seuils ou le générateur. Un bilan complet peut rendre 2 si ces cibles échouent ; `complete` et `coordinate_targets_passed` restent distincts. `pixel_pipeline_qualified=false` et `real_images_authorized=false` toujours, sans reçu réel.
- [x] **TS2D8-06 — Expliquer et intégrer.** Agent documentaire : `docs/RECALER-PAR-GROUPE.md`, miroir anglais, tutoriel 77 FR/EN et `docs/images/recalage-par-groupe.svg`. Préserver les 76 chapitres et les anciens guides. Expliquer trois repères/deux contrôles, quatre matrices, référence par construction, extrapolation et portée des coordonnées déclarées. Normes de rédaction habituelles, pédagogie accompagnée dès 10 ans, mêmes exemples/commandes/limites FR/EN ; aucune image réelle ou capture inventée. Coordinateur : README, ROADMAP, CHANGELOG, VERSIONING et SemVer `0.17.0-alpha.13` / `0.17.0a13`, revue, PR puis synchronisation. Aucun Git par agent, tag/release ou nouvelle commande `gar`.

Fin : contrat de recalage par groupe et résultats complets du réservé de coordonnées, ou échec conservé. Cela ne constitue ni récupération d'étoiles, précision astrométrique, détection de mobile ou qualification de la chaîne de pixels. Le prochain passage au réel exige encore un nouveau réservé sur images de toute la chaîne (mesure et recalage), avec références/contrôles fixés avant analyse. T1 reste ouvert.

**Bilan S2D-8 — 16 décembre.** Sources publiées `6e629e15`, export propre de 768 fichiers vérifiés sans les 16 FITS. Les 60 tests ciblés passent, dont 56 nouveaux, sans générateur réservé durant le développement. Les données réservées de coordonnées ont été générées seulement après gel/publication. Les trois phases terminent avec code 0 sous garde du vrai PID, sources et entrées intactes, prédictions scellées avant réponses. A satisfait 28/28 groupes et 7/7 époques hors E0 ; erreur maximale 0,087358 pixel sur 140 sondes vraies. B refuse le contrôle prévu tout en conservant trois groupes ; C et D bloquent chacun huit états, sans R/T de secours. Les 128 états comprennent 111 admissions, 1 refus et 16 indisponibilités attendues. Les 14 identités E0 valides ne sont pas des contrôles indépendants. Le [guide illustré](docs/RECALER-PAR-GROUPE.md) et le tutoriel 77 FR/EN séparent ces comptes et les limites. Aucun pixel, identification, mouvement réel ou précision instrumentale qualifié. Le prochain réservé doit vérifier toute la chaîne sur des images fictives nouvelles, avant les copies réelles. T1 reste ouvert.

## T1-S2D-7 — un centre et une forme par groupe, sur du fictif

Départ : PR #52 (`58924a8`), version `0.17.0-alpha.11`. S2D-6 montre une sensibilité au centre et à la largeur dans son domaine fictif. Cela ne prouve aucune cause réelle. Construire un modèle séparé, sans modifier les anciens calculs, critères, sources ou résultats. Cette étape est ouverte ; elle ne permet aucune image réelle, qualification réservée ou recherche générale.

**Nouveau contrat explicite.** Les quatre groupes natifs p00,p01,p10,p11, définis par (y modulo 2,x modulo 2), possèdent chacun centre et forme propres. Aucune couleur physique, identité stellaire, moyenne de centres, covariance entre groupes ou point commun n'est créé. Retourner quatre groupes documentés ; aucune position globale compatible par accident avec l'ancien recalage. Une étoile fictive n'est admise que si ses quatre groupes passent.

Chaque groupe ajuste centre x/y, log(sigma_x), log(sigma_y), rho, réponse non négative, fond et deux pentes : neuf paramètres complets. Fond constant : sept paramètres. Même fenêtre native 49×49, anneau 16–24, masque non fini ou >=65000, bruit max(1,1,4826×MAD), minimum 100 pixels d'anneau et 25 pixels de fit par groupe. Poids fixés entre variantes. Départ au guide, sigma_x=sigma_y=3,5 et rho=0, sans détection ou autre départ. Bornes centre ±6, sigma 0,5–4, rho ±0,8 ; mêmes BVLS/TRF, tolérances et dérivées que wide_start, 300 nfev et 4000 appels maximum. Covariance complète conditionnelle : rang plein, condition normalisée <=1e8, RSS pondérée/degrés de liberté <=5, pic sur pixel valide/bruit >=5 et incertitude formelle maximale du centre <=0,5 pixel.

**Cinq variantes par groupe.** Primaire rayon 12, rayons 10/14, masque dilaté 3×3 et fond constant. Chaque variante garde sa forme libre et le même départ au guide. Sa distance au primaire du même groupe doit être <=0,5 pixel. Un primaire refusé bloque seulement les quatre autres variantes de son groupe ; les autres groupes restent examinés. Conserver vingt emplacements, y compris les états non exécutés. Ce contrat distinct ne reproduit pas les neuf variantes à centre commun de l'ancien profil. Les distances entre groupes sont descriptives et ne deviennent pas une erreur envers un centre commun inexistant. Aucun ancien seuil n'est remplacé.

**Exercice ouvert neuf.** Exactement 32 tableaux 81×81, un signal isolé chacun. Reprendre les facteurs C/F/N de S2D-6 mais générer de nouveaux tableaux : P0 c0=(40,25;40,75), P1 c0=(41,60;41,10), coordonnées (x,y). C0 : centres tous c0 ; C1 : x−1 pour p00/p11, x+1 pour p01/p10. F0 sigmas circulaires 2 partout ; F1 sigmas 1,2,3,2 ; rho=0. Fond 8000 ADU et coefficient intégré 200000 ADU par groupe, distinct de la somme des pixels échantillonnés. N0 sans bruit ; N1..3 gaussien d'écart type 250 ADU. Graine =2026121507+10×P+N ; bruit apparié entre les quatre combinaisons C/F d'un même P/N. Intégration indépendante GL32/64, ordre 64 conservé, écart <=0,0001 ADU/pixel après flux. Aucun FITS, fond réel, ancien tableau ou ancien réservé réutilisé.

- [x] **TS2D7-01 — Publier et préserver.** Coordinateur : plan FR/EN committé, publié et vérifié avant code ; sources historiques et preuves S2D-6 épinglées sans nouveau calcul. Nouveau travail privé sous `local/s2d7-*` sur C:, car D: est sous la réserve. Garder les fichiers existants de D: ; aucun déplacement ou nettoyage.
- [x] **TS2D7-02 — Isoler les calculs.** Agent moteur : seulement `examples/guided_stellar_prf_by_parity.py`. Réutiliser l'adaptateur PRF exact `10793acd`, sans modifier ce fichier ou les anciens modèles. Copier explicitement les contrôles numériques utiles, avec neuf/sept colonnes complètes. Coordonnées et parités globales conservées, sans retournement ou rééchantillonnage. Commentaires/docstrings utiles FR/EN, licence GPL-3.0-or-later et titulaire.
- [x] **TS2D7-03 — Vérifier et préparer l'exercice.** Agent vérification : seulement `examples/validate_stellar_prf_by_parity_open.py`, `tests/test_guided_stellar_prf_by_parity.py`, `tests/test_stellar_prf_by_parity_open.py` et notes privées attribuées. Oracle erf indépendant pour les cas séparables ; cas elliptiques corrélés indépendants par quadrature conditionnelle pour les tests unitaires. Vérifier unités, rang/covariance, départ unique, refus et vingt états, sources/entrées modifiées, résultats incomplets, sceaux et absence d'écrasement. Les tests d'E/S avec faux profils ne démontrent aucune récupération numérique.
- [x] **TS2D7-04 — Figer et reproduire.** Coordinateur : tests ciblés, source stabilisée publiée puis export propre, sans les 16 FITS. Trois phases séparées prepare/predict/compare ; réponses dans un fichier distinct. Prédictions et liste complète scellées avant comparaison. Hacher code, bibliothèques et entrées avant/après ; conserver refus et interruptions. Exécuter les calculs lourds séquentiellement sous garde du vrai PID, dix minutes, pic <4 Gio, mémoire disponible >1 Gio et disque >3 Gio. Ne pas utiliser le seul PID du lanceur Windows pour le pic.
- [x] **TS2D7-05 — Interpréter sans régler.** Comparer chaque centre à la réponse de son propre groupe. Cibles ouvertes déclarées : 32 profils et 128 centres admis, erreur par centre <=0,5 pixel et norme du biais médian <=0,15. Tout échec reste conservé, sans retouche pour passer ces données connues. Aucun taux de réussite obtenu n'est présumé. Pas de centre global ou de recalage ; un exercice ouvert passé ne produit aucun reçu autorisant le réel.
Préparation/prédiction : code `0` si exécution complète et intègre, sinon `2`. Comparaison : conserver `complete=true` si le bilan est complet ; indiquer séparément `open_targets_passed`. Rendre `2` si les cibles ouvertes échouent, même avec un bilan complet ; distinguer ce cas d’un incident technique ou incomplet. Aucun reçu réel.

- [x] **TS2D7-06 — Expliquer et intégrer.** Agent documentaire : `docs/MESURER-PARITES-INDEPENDANTES.md`, miroir anglais, ajout du tutoriel 76 FR/EN et `docs/images/parites-independantes.svg`. Préserver les 75 chapitres et tous les anciens guides. Distinguer ce nouveau contrat de l'ancien, données fictives et qualification future. Pédagogie accompagnée dès 10 ans, normes habituelles, mêmes commandes/valeurs/limites dans les deux langues. Coordinateur : README, ROADMAP, CHANGELOG, VERSIONING, SemVer `0.17.0-alpha.12` / `0.17.0a12`, revue puis PR et synchronisation. Aucun Git par agent, tag/release ou changement de commande `gar`.

Fin : vingt états par profil, résultats et contrôles intègres, bilan FR/EN illustré, y compris échecs éventuels. Ensuite seulement définir les repères/contrôles d'un futur recalage par groupe et un nouveau réservé avant toute analyse réelle. T1 reste ouvert. Aucun USB, réseau astronomique, nouveau média réel ou calibration instrumentale.

**Bilan S2D-7 — 15 décembre.** Sources publiées `e0c33658`, export propre de 761 fichiers vérifiés sans les 16 FITS. Les 191 contrôles passent, dont 68 nouveaux ; l’avertissement Windows initial reste conservé. Trois phases complètes sous garde du vrai PID, sans événement interdit. Les 32 profils, 128 centres et 640 variantes sont admis ; erreur maximale 0,313180 pixel et objectifs ouverts satisfaits. Prédictions scellées avant réponses, sources et tableaux intacts. Le biais médian global très petit mélange centres sans bruit et bruités ; aucune précision physique n’en découle. Chaque centre conserve son propre groupe. Le [guide illustré](docs/MESURER-PARITES-INDEPENDANTES.md) et le tutoriel 76 FR/EN donnent commandes, états et limites. Ce domaine et ces tirages diffèrent de S2D-6 : aucune comparaison contrôlée de taux de récupération. Aucun recalage, centre global ou reçu réel. La suite doit définir références et contrôles par groupe, puis un nouveau réservé avant le réel. T1 reste ouvert.

## T1-S2D-6 — isoler les hypothèses du modèle sur du fictif

Départ : S2D-5 intégré par PR #51 (`6d52b61`). Les métadonnées ne qualifient pas la géométrie physique ni la cause des refus. Tester séparément centre, largeur et bruit avant tout autre profil réel. Cet essai est ouvert : ses facteurs sont connus. Il ne constitue ni réservé, calibration, taux de faux positifs ou recherche de mobiles.

**Recette fixée avant code.** Exactement 32 tableaux de 81×81, chacun avec une source isolée. Croiser deux facteurs binaires C (centres) et F (forme), deux origines P, puis quatre réalisations N. Coordonnées (x,y), indices commençant à zéro ; groupes p00,p01,p10,p11 définis par (y modulo 2,x modulo 2), sans noms de couleur physique. P0 : c0=(40,40) ; P1 : c0=(41,41). Guide toujours c0. C0 : centres tous c0. C1 : décalage horizontal −1 pixel pour p00/p11 et +1 pour p01/p10. F0 : sigma_x=sigma_y=2 partout ; F1 : sigmas circulaires 1,2,3,2 dans cet ordre. Corrélation nulle. Fond constant 8000 ADU ; coefficient de flux intégré 200000 ADU par groupe, pas la somme de ses seuls pixels échantillonnés. Aucune pente, saturation, valeur manquante ou coupure ajoutée. N0 sans bruit ; N1,N2,N3 : bruit gaussien indépendant, écart type 250 ADU. Graine = 2026121406 + 10×P + N pour N=1..3. Même tableau de bruit pour les quatre combinaisons C/F de chaque P/N. Huit cas sans bruit et 24 bruités. Valeurs génériques ; aucun calque des données réelles.

- [x] **TS2D6-01 — Publier et attribuer.** Coordinateur : ce plan FR/EN, commit et vérification distante avant code. Agent diagnostic : seulement `examples/diagnose_parity_model.py`. Agent vérification : seulement `tests/test_parity_model_diagnostic.py` et notes privées attribuées. Agent documentaire : guide `docs/DIAGNOSTIQUER-CENTRE-PARITES.md`, miroir anglais, tutoriel 75 FR/EN et figure fictive `docs/images/diagnostic-centre-parites.svg`. Coordinateur : versions, statuts, intégration, exécution séquentielle et publication. Aucun Git par agent.
- [x] **TS2D6-02 — Générer et sceller.** Nouvelle recette séparée, sans modifier ou détourner le modèle wide_start, ses parents ou seuils. Intégrer les gaussiennes par Gauss–Legendre 32 et 64, sans PRF de production ; conserver ordre 64. Écart maximal 32/64 ≤0,0001 ADU par pixel après flux. Manifeste d'entrées, réponses séparées, empreintes de recette/code/bibliothèques et tableaux NPY ; aucun FITS réel. Refuser remplacement, lien ou sortie hors `local/` dans la base déclarée. Conserver tout échec partiel.
- [x] **TS2D6-03 — Observer sans régler.** Préparation, prédiction et comparaison en commandes séparées. Un seul appel `fit_star` inchangé par image ; ses neuf variantes, refus et états non exécutés restent visibles. Sceller toutes les prédictions et leur liste avant comparaison aux réponses. Vérifier sources et entrées avant/après ; différence ou lot incomplet produit un échec, jamais un bilan normal. Rien n'impose un taux de refus particulier. Pour C1, c0 est seulement une moyenne conventionnelle : aucune erreur physique envers un vrai centre commun n'existe.
- [x] **TS2D6-04 — Vérifier et reproduire.** Tests utiles : intégrale indépendante analytique, bruit apparié, nombre/identifiants, artefacts modifiés, source/entrée changée, sorties refusées et état incomplet. Publier les sources stabilisées puis reproduire depuis un export propre, sans les 16 FITS publics. Calculs lourds séquentiels, budgets S1 conservés (dix minutes, pic <4 Gio, mémoire disponible >1 Gio), réserve disque contrôlée. Aucun ancien réservé rejoué ou résultat historique recalculé. Si les deux témoins alignés sans bruit échouent, examiner génération/conventions sans régler les seuils.
- [x] **TS2D6-05 — Expliquer et intégrer.** Résumer les 32 cas par facteurs, avec refus, biais conditionnels et limites ; garder toute observation inattendue. Comparer C0/F0/N0 (témoins), bruit seul, centres seuls, formes seules et interaction. Une sensibilité fictive ne prouve aucune cause réelle. Guide bilingue et tutoriel illustré dès 10 ans avec aide, normes habituelles ; préserver les 74 chapitres. Version prévue `0.17.0-alpha.11` / `0.17.0a11` pour ce nouvel outil expérimental, aucune commande `gar` changée, aucun tag/release. Commit/push, revue puis PR ; copies actives synchronisées.

Fin : 32 entrées et résultats intègres, ou échec incomplet conservé ; synthèse par facteur et témoins interprétés. Aucun nouvel estimateur, réglage, guide réel, requête astronomique, pixel réel, USB ou traitement général. Images réelles et preuves privées conservées. T1 reste ouvert ; un nouveau profil nécessitera son propre plan et une qualification distincte.

**Bilan S2D-6 — 15 décembre.** Sources publiées (`7e9ad2f`), export propre de 754 fichiers vérifiés sans les 16 FITS, 166 contrôles réussis. Les trois phases terminent sans incident sous garde du vrai PID. Les 32 cas conservent 288 états et 56 contrastes, scellés avant comparaison ; entrées et sources intactes. Les huit cas C0/F0 sont admis, avec et sans bruit. C1/F0, C0/F1 et C1/F1 sont tous refusés (huit chacun). Les deux témoins alignés sans bruit passent. Cela montre une sensibilité dans ce domaine fictif, sans expliquer une cause réelle. Une prochaine hypothèse serait un modèle séparé avec centre et forme par groupe ; il faudrait définir ses repères, contrôles et nouveau réservé avant tout essai réel. Aucun réglage ou nouveau profil réalisé ici. Guide et tutoriel 75 bilingues illustrés ; T1 reste ouvert.

## T1-S2D-5 — examiner la géométrie déclarée des parités

Départ : reprise intégrée par PR #50, commit `e33debb`. La passe locale est complète, mais les critères stellaires restent non satisfaits. Le diagnostic détaillé est privé. Avant un autre modèle, vérifier ce que les métadonnées permettent de nommer dans la mosaïque.

Une parité désigne ici un groupe d’indices de lignes et colonnes pairs ou impairs. Une lettre de couleur déclarée n’est pas une mesure de réponse physique. Ce diagnostic ne change aucun calcul, seuil, guide, résultat ou référence. Version `0.17.0-alpha.10` conservée ; les commits tracent les commandes et documents. Aucun nouveau profil ou déplacement calculé.

- [x] **TS2D5-01 — Sceller les entrées.** Coordinateur : épingler le rapport S2D-4, ses sources et les huit copies déjà sélectionnées. Les agents peuvent seulement relire JSON et code. Ne pas parcourir les archives pour constituer une nouvelle séance.
- [x] **TS2D5-02 — Relire uniquement les en-têtes.** Coordinateur : réutiliser `gar.inventory.inspect_file` inchangé, sur les huit chemins explicites du manifeste. Comparer aussi les cartes déjà capturées liées aux mêmes empreintes de copies. Aucun parcours récursif ou décodage d’image. Garder le fichier en lecture seule et refuser tout appel au décodeur d’image. Contrôler source/copie avant et après. Garder privés tous les en-têtes et cartes brutes. Relever seulement dimensions, BAYERPAT, XBAYROFF, YBAYROFF et la présence des renseignements géométriques utiles ; une absence reste inconnue. Ni USB ni catalogue ou réseau astronomique.
- [x] **TS2D5-03 — Examiner des interprétations conditionnelles.** Agent diagnostic : note privée `local/s2d5-control/diagnostic-review.md`. Comparer les groupes des résultats déjà enregistrés au motif déclaré, sans recalculer de centre. Une correspondance de couleur suppose un sens de lecture et une origine connus. Ne pas supposer un décalage absent égal à zéro. Ni dispersion atmosphérique, ni capteur, ni erreur logicielle confirmé par cette seule comparaison.
- [x] **TS2D5-04 — Vérifier sans nouvelle mesure.** Agent vérification : `local/s2d5-control/verification-review.md`. Vérifier huit chemins, empreintes, lectures seules, zéro décodage, absence de réseau et conservation des résultats. Relire un exemple déjà fictif pour enseigner le même lecteur, sans nouveau fit ou injection. Un inventaire reste descriptif ; il ne qualifie pas une astrométrie.
- [x] **TS2D5-05 — Expliquer et décider.** Agent documentaire : `docs/EXAMINER-GEOMETRIE-PARITES.md`, miroir anglais et tutoriel 74 FR/EN. Préserver les 73 anciens chapitres et les guides historiques. Illustrer par une grille fictive et des descriptions textuelles ; aucune donnée ou figure réelle nouvelle publique. Coordinateur : statuts concernés, bilan de ce que les métadonnées établissent ou laissent inconnu, prochaines hypothèses séparées, revue et PR. Garder toutes limites et normes FR/EN habituelles ; aucune qualification physique ou causale annoncée.

Publier et vérifier ce plan avant les lectures supplémentaires. Les écritures et résultats privés restent dans la base D: autorisée. Agents sans Git, publication, modification de code ou lecture de pixels. Le coordinateur garde la responsabilité des commandes, contrôles et de la publication.

**Bilan S2D-5.** Lecture ciblée terminée sans décodage de pixels ; copies, sources et résultats conservés. Les captures historiques complètent le résumé filtré et restent liées aux mêmes fichiers par empreinte. Ces déclarations ne suffisent pas à qualifier une origine, une orientation ou une réponse physique. Aucun lien causal avec les refus stellaires n’est établi. Le [guide illustré](docs/EXAMINER-GEOMETRIE-PARITES.md) et le tutoriel 74 expliquent les inconnues sur un exemple fictif. Avant un autre profil réel, prévoir un diagnostic fictif distinct de l’hypothèse de centre commun entre parités ; aucune conclusion sur le capteur n’en découlera seule. T1 reste ouvert.

## Reprise du 14 décembre — terminer TS2D4-08 sur huit copies locales

La PR #49 est intégrée, commit `0367685`. Les ressources disque sont restaurées. Les cinq copies actives sont synchronisées ; le paquet installé affiche `0.17.0a10`. Le contrôle d’import fonctionne et le reçu exact `7c6672a2` est admis avant pixels. Ce contrôle n’a ouvert aucune image.

Cette reprise exécute le protocole déjà publié. Aucune source scientifique, valeur, masque, guide, référence ou critère n’est modifié. La version `0.17.0-alpha.10` est conservée ; les nouveaux commits identifient l’exécution et sa documentation. Aucun rejeu du réservé connu, USB, catalogue, réseau astronomique ou traitement général. Les résultats et images réels restent privés.

- [x] **RS4-01 — Restaurer et vérifier.** Coordinateur : synchronisation sans écrasement, versions cohérentes, ressources disque/mémoire connues et contrôle d’import sans image. Conserver les anciennes erreurs d’allocation comme faits historiques, sans cause inventée.
- [x] **RS4-02 — Vérifier les preuves avant pixels.** Coordinateur : reçu, source figée, bibliothèques, cinq parents, manifestes et tableaux réservés contrôlés par empreinte seulement. Vérifier les huit copies, leurs originaux locaux et les 40 guides scellés. Aucun nouveau choix ou accès au support d’origine.
- [x] **RS4-03 — Exécuter une passe bornée.** Coordinateur seulement : garde privé déjà préparé, sortie neuve `local/s2d4-real-first`, une lecture par pose et cinq profils. Gardes S1 inchangées : dix minutes, pic inférieur à 4 Gio, mémoire disponible supérieure à 1 Gio et réserves de chargement/disque. Conserver progression, refus et toute interruption. Aucun ajustement de comète, mouvement ou qualification UTC/astrométrique.
- [x] **RS4-04 — Relire sans refaire les calculs.** Agent diagnostic : seul rapport privé `local/s2d4-resume-2026-12-14/diagnostic-review.md`. Agent vérification : `verification-review.md` dans ce même dossier. Lire JSON/CSV, ressources et empreintes ; aucun nouveau FITS, ajustement, réglage ou choix. Distinguer exécution complète, profils admis et référence E0 définie par construction. Une revue interne ne constitue pas une certification scientifique indépendante.
- [x] **RS4-05 — Expliquer et publier.** Agent documentaire dédié : `docs/ESSAYER-DEPART-STELLAIRE-LARGE.md`, miroir anglais et ajout du tutoriel 73 FR/EN. Garder les 72 chapitres historiques intacts. Utiliser les figures fictives déjà vérifiées avec leur description ; aucune capture inventée ou nouvelle image réelle publique. Expliquer commandes, résultat vérifiable, refus et reprise dans les deux langues selon les normes du projet. Coordinateur : README, CHANGELOG, VERSIONING et statuts concernés, contrôle final des preuves privées, commit, publication et intégration par PR.

Les agents ne committent pas et ne changent ni branche ni paramètres. Les calculs lourds restent séquentiels. Le coordinateur contrôle le quota entre étapes ; arrêt au premier point sûr à 50 % restant, sans consommation artificielle. Publier ce complément avant la passe réelle.

**Bilan de reprise — exécution bornée complète.** Espace disque, version installée et imports numériques sont vérifiés. Le même reçu épinglé et les copies sélectionnées restent intacts. La passe locale sous garde termine ; contrôles finaux d’intégrité et de ressources satisfaits. Les critères stellaires ne sont pas satisfaits ; les comparaisons de référence restent indisponibles. Mesures et figures réelles détaillées restent privées. Aucune étoile absente, cause physique, comète mobile ou astrométrie n’est déduite. Les revues internes concordent, sans nouvel ajustement ou paramètre modifié. Le [guide illustré](docs/ESSAYER-DEPART-STELLAIRE-LARGE.md) et le tutoriel 73 expliquent les états avec des données fictives. Documentation et intégration par PR terminent RS4-05 ; T1 reste ouvert.

## T1-S2D-4 — essayer un départ stellaire plus large, avec un autre réservé

Départ : PR #48 intégrée dans `main`, commit `2a0e10e`, version `0.17.0-alpha.9`. S2D-3 récupère 118 centres sur 120 exigés. Deux variantes de rayon 10 restent au guide avec réponses nulles. Leur cause numérique complète reste à établir ; aucun réglage ne peut qualifier ce réservé désormais connu.

**Hypothèse nouvelle.** Un départ avec sigma_x = sigma_y = 3,5 pixels natifs pourrait faciliter l’ajustement quand le guide est décalé. Ce n’est pas une amélioration démontrée. Le modèle final, ses bornes et tous les critères restent ceux de S2D-3. Le profil précédent et ses résultats restent intacts. Une nouvelle initialisation reçoit ses propres fichiers et un autre réservé.

- [x] **TS2D4-01 — Préserver et sceller.** Coordinateur : conserver les cinq Python S2D-3 exacts, son reçu refusé et tous ses rapports. Reprendre les mêmes 40 guides privés, rôles F={U3,F2,C2}, C={U1,C1}, référence E0, preuves et copies. Aucun nouveau choix après résidu. Inscrire la filiation au sceau S2D-3 avant tout ajustement. Huit copies locales seulement ; aucun USB, catalogue ou réseau astronomique. Aucun nouveau média réel public.
- [x] **TS2D4-02 — Isoler le nouveau profil.** Agent moteur : nouveaux `examples/guided_stellar_prf_wide_start.py` et `examples/measure_guided_stars_wide_start.py`. Conserver le calcul du profil précédent dans une nouvelle copie explicite. Seules différences scientifiques autorisées : largeur initiale unique 3,5 au lieu de 2 pixels, et identifiant de profil distinct. Centre initial toujours au guide, rho initial 0, sans recherche de pic, autre départ ou masque adapté aux résultats. Inventorier les autres différences de noms, filiation et sorties ; elles ne changent aucun calcul. Ne pas modifier ou détourner les fonctions historiques en mémoire.
- [x] **TS2D4-03 — Garder les critères.** Appliquer intégralement TS2D3-02 à TS2D3-05, sauf la largeur initiale explicitement remplacée. Même PRF `10793acd`, fenêtres 49×49, parités, anneau 16–24, poids fixes, masques et saturation 65000. Même BVLS/TRF, paramètres complets, appels, bornes, rang, condition, pics/proxy, RSS/degrés de liberté, covariance et neuf variantes. Les parités seules partent encore du centre primaire avec forme fixée. Limites 0,5 pixel et contrôles 1,5 pixel inchangés ; E0 et extrapolation gardées. Anciennes réponses nulles restent des refus dans S2D-3.
- [x] **TS2D4-04 — Développer sur du fictif ouvert neuf.** Agent vérification : `tests/test_guided_stellar_prf_wide_start.py`, `tests/test_guided_stellar_measurement_wide_start.py`, `examples/validate_stellar_prf_wide_start.py`. Créer des jeux d’essai ouverts indépendantes par intégrales erf : largeurs (1,2;1,3), (2,4;2,2), (1,2;2,8), (2,8;1,2), phases fractionnaires et guides aux quatre coins ±4. Graine ouverte `2026121311`, fonds/réponses/bruits par parité, sans saturation involontaire. Examiner réponse, convergence et neuf sensibilités ; ne pas demander que l’ancien profil échoue. Tester nouveau reçu, source, identité de profil et préconditions avant pixels. Réutiliser les tests historiques inchangés et l’exercice ouvert, dans de nouvelles sorties. Aucun ancien tableau ou réponse réservée utilisé pour régler le profil.
- [x] **TS2D4-05 — Sceller un réservé entièrement nouveau.** Même vérificateur : graine `2026121310`, mêmes huit familles A1/A2/A3/S1/S2/S3/S4/S5, huit époques, cinq cibles et 64 témoins. Nouvelles ancres natives : (66.41,80.27), (303.73,68.59), (195.13,303.87), (78.67,265.11), (312.29,241.43). Translations : (0,0), (1.7,-2.3), (-2.6,3.7), (3.9,1.4), (-3.2,-2.7), (2.6,4.1), (-4.1,1.9), (4.7,-3.2). Angles en degrés : 0, 0.29, -0.31, 0.54, -0.48, 0.24, -0.62, 0.43. Tous les autres domaines, amplitudes, saturations A3, stress et critères restent ceux du protocole S2D-3. Écrire/hacher la spécification entière avant génération. Intégration indépendante par sous-pixels 64/128, Richardson, différence ≤1e-4 par flux unitaire, blocs bornés ; aucune PRF de production ou ancienne image réutilisée. Garder réponses séparées.
- [x] **TS2D4-06 — Geler avant prédiction.** Coordinateur : publier les nouvelles sources stabilisées et vérifier le commit distant. Reproduire le fictif depuis un export propre avec dépendances préparées. Tous les calculs lourds sont séquentiels : tests, génération, puis chaque lot de prédictions. Surveiller ressources selon S1 inchangé, avec observation supplémentaire de l’engagement mémoire Windows. Ne pas lui attribuer sans preuve l’ancienne erreur d’allocation. D: dédié pour sources, essais et caches ; C: seulement petites écritures Git sans collecte automatique. Préserver toutes les interruptions.
- [x] **TS2D4-07 — Décider sur le nouveau réservé seulement.** Sauver et hacher toutes les prédictions avant réponses. Reprendre exactement les critères TS2D3-08 : 120/120 récupérations, erreur ≤0,5 pixel, norme du biais médian ≤0,15, zéro/64 témoins, 21/21 recalages nominaux hors référence, mauvais contrôles/associations et référence refusée bloqués. Conserver biais et refus des stress. Reçu seulement si sources/entrées intactes et prédictions complètes. Aucun réglage après lecture de ces réponses ; un échec interdit le réel.
- [x] **TS2D4-08 — Mesurer les copies uniquement après passage.** Coordinateur : reçu courant épinglé au plan, sources/paramètres/bibliothèques identiques ; anciennes preuves versionnées conservées. Prélecture des huit copies avant pixels, une lecture par pose et cinq profils, progression et intégrité finale. Gardes, refus, codes et invalidation identiques à S2D-3. Ni mesure de comète, mouvement, identité ou qualification UTC/astrométrique. Une position conditionnelle ne suffit pas à identifier une étoile.
- [x] **TS2D4-09 — Documenter et intégrer.** Agent documentaire dédié : guide `docs/ESSAYER-DEPART-STELLAIRE-LARGE.md`, miroir anglais, tutoriel 72 et figures fictives exactes. Garder le tutoriel 71 et les anciens guides inchangés. Normes de rédaction et contrôles FR/EN habituels ; distinguer hypothèse, exercice ouvert et nouveau réservé. Coordinateur : `0.17.0-alpha.10` / `0.17.0a10`, CHANGELOG, MD concernés, revue et PR. Aucune commande `gar` supplémentaire, donnée réelle publique, release ou tag. Contrôler le quota ; arrêt sûr à 50 % restant.

Attributions : moteur sur deux nouvelles recettes ; vérification sur deux tests et nouveau banc ; documentation sur les six supports cités. Coordinateur : filiation privée, ressources, version, gels, comparaisons, éventuel réel et publication. Agents sans commit, branche ou publication. Les nouveaux Python gardent GPL-3.0-or-later et explications utiles FR/EN. Publier ce plan avant code.

**Bilan du 13 décembre — qualification nominale passée, réel différé.** Le plan `22488ef`, les métadonnées `d90585e` et la précision `20d3605` précèdent le gel publié `9845646`. Seul le sigma initial devient 3,5 pixels natifs ; anciens codes, seuils et résultats restent intacts. C: presque plein impose une publication par les objets GitHub et des preuves sur D:. La synchronisation des copies C: reste en attente.

L’export propre vérifie 745 contenus de fichiers source et exclut les 16 FITS publics sans les télécharger. Le premier export reste conservé : les fins CRLF de 56 fichiers non-Python demandaient un retour aux octets LF du dépôt. Les Python parents et nouveaux gardent leurs octets exacts. Les tests propres donnent 402 réussites, dont 123 nouveaux tests, et deux sauts de liens Windows. Les dépendances préparées sont réutilisées. Configuration et cache Astropy sont redirigés par son API dédiée. Le parcours ouvert admet 40 profils et sept recalages hors référence ; E0 reste une identité par définition.

Le nouveau réservé de graine `2026121310` produit 128 tableaux sous surveillance, en environ 281,302 secondes, pic sous 58 Mio. Neuf lots de prédictions et leur agrégat sont scellés avant les réponses. Sources et entrées restent intactes. Le reçu admet 120 centres nominaux sur 120, 21 recalages hors référence sur 21 et zéro centre sur 64 témoins sans étoile. Erreur nominale maximale : 0,041392 pixel ; norme du biais médian vectoriel : 0,000285320 pixel. Cette qualification porte seulement sur le domaine fictif déclaré. Les données réservées différentes empêchent une conclusion causale du passage de 118/120 à 120/120.

Les limites de stress restent visibles : un mélange S3 admis présente une erreur de 0,551683 pixel. Deux profils S5 visent une autre étoile fictive à environ 20 pixels. Leurs comparaisons incohérentes et la référence S4 refusée sont bloquées. Un centre ajusté ne confirme aucune identité ou incertitude physique complète.

**TS2D4-08 reste non exécutée.** Le moteur admet le reçu exact courant avant pixels. Un autre contrôle d’import échoue dans OpenBLAS après dix tentatives d’allocation. La cause n’est pas établie. Le recomptage indépendant avec la bibliothèque standard confirme le reçu. Qualification numérique et ressources machine sont deux portes séparées. Aucun pixel FITS réel, déplacement de comète, USB ou réseau astronomique dans ce lot. Le plan réel, les 40 guides inchangés et le reçu sont sauvegardés.

Le [guide FR/EN](docs/ESSAYER-DEPART-STELLAIRE-LARGE.md), le tutoriel 72 et deux figures fictives exactes conservent limites et reproduction. Les PNG rendus ont les mêmes octets que l’ancien exemple ouvert ; aucune amélioration visuelle n’est annoncée. La PR #49 porte la publication revue. TS2D4-09 conserve la synchronisation des copies C: en attente d’espace. Reprendre après contrôle des ressources, empreintes et reçu, sans réglage ou rejeu des prédictions réservées. Aucune nouvelle commande `gar`, étiquette, release ou grande analyse.

## T1-S2D-3 — mesurer cinq repères guidés et vérifier le recalage

Départ : PR #47 intégrée, commit `87bb395`, version `0.17.0-alpha.8`. La primitive PRF est vérifiée sur tableaux ouverts. Le centrage stellaire reste une nouvelle expérience. Ce lot ne mesure aucun déplacement de comète ou autre mobile.

**Limites.** Moteurs, seuils, scores et résultats historiques restent gelés. Les nouveaux fichiers portent leurs propres critères, fixés ci-dessous. Huit copies locales déjà sélectionnées seulement ; aucun USB, catalogue ou réseau astronomique. Les nouvelles images et mesures réelles restent privées. Une position ajustée ou un contrôle réussi ne confirme aucune identité ou astrométrie absolue.

- [x] **TS2D3-01 — Sceller le pool et les rôles.** Coordinateur : reprendre exactement les 40 guides du plan S2D-1 déjà diagnostiqué. Fixer E0 comme référence, F={U3,F2,C2}, C={U1,C1}. Les noms anciens gardent leur identité de provenance ; C2 sert désormais dans F seulement pour ce nouveau protocole. Les contrôles sont extérieurs au triangle ; conserver cette extrapolation. Aucun échange après résidu, nouveau guide ou changement de référence. Le plan épingle diagnostic, plan diagnostique, préparation et preuves S1/S2A. Le reçu de qualification sera ajouté après le réservé, sans changer les guides ou rôles.
- [x] **TS2D3-02 — Construire le profil séparé.** Agent moteur : nouveaux `examples/guided_stellar_prf.py` et `examples/measure_guided_stars.py`. Réutiliser l’adaptateur PRF `10793acd` inchangé, Photutils 3.1.1 et SciPy testé. Vignette native 49×49, entier extrait par `floor(coordonnée+0.5)`. Disques centrés sur le guide fractionnaire fixe, sans recherche de pic. Masquer non-finis et valeurs ≥65000 ; aucune interpolation ou modification des pixels. Le masque dilaté utilise un carré 3×3 sur ce masque combiné, une fois. Fond : anneau 16–24, au moins 100 valeurs utilisables par parité. Calculer une seule fois `max(1 ADU,1.4826×MAD)` par parité ; poids fixes pour toutes les variantes. C’est un proxy de fond, pas un modèle photonique calibré.
- [x] **TS2D3-03 — Figer l’ajustement et ses bornes.** Cinq paramètres non linéaires : décalages x/y du guide, log(sigma_x), log(sigma_y), rho. Bornes : ±6 pixels par coordonnée, sigma entre 0,5 et 4 pixels, rho entre −0,8 et +0,8. Départ unique : guide, sigma 2, rho 0. À chaque évaluation, résoudre quatre réponses Bayer positives ou nulles, quatre fonds et deux pentes communes. Colonnes normalisées, `lsq_linear` BVLS dense exact, tolérance `1e-10`, maximum 100 itérations. Extérieur : `least_squares` TRF, perte linéaire, Jacobien trois points, `diff_step=1e-4`, échelle du Jacobien, tolérances `1e-8`. Maximum 300 évaluations extérieures et 4000 appels effectifs du résidu par variante, Jacobien inclus. Échec intérieur : refus, sans pénalité artificielle, autre départ ou recherche de pic.
- [x] **TS2D3-04 — Figer neuf variantes et les refus.** Principal : rayon 12, fond plan par parité avec deux pentes communes. Variantes : rayons 10 et 14, masque dilaté au rayon 12, quatre fonds constants au rayon 12, puis quatre parités séparées. Ces dernières figent la forme primaire et partent de son centre ; leur centre, réponse, fond et deux pentes restent libres. Ce sont des sensibilités dépendantes du primaire. Les autres variantes repartent du guide. Il y a 15 paramètres complets pour les plans, 13 pour le fond constant, 6 par parité seule. Exiger support complet, au moins 25 pixels d’ajustement par parité concernée et degrés de liberté positifs. Refuser non-convergence, borne active, réponse nulle, rang insuffisant ou condition du Jacobien normalisé >`1e8`. Le pic de modèle sur les pixels valides de chaque parité doit atteindre cinq fois son proxy de fond. Ajouter explicitement un garde propre à ce profil : RSS pondéré/degrés de liberté ≤5, sans le nommer χ² calibré. Covariance du Jacobien COMPLET par SVD, colonnes remises aux unités ; inflation `max(1,RSS/degrés de liberté)`. Exiger covariance finie positive et `sqrt(lambda_max(Ccentre))≤0.5` pixel. Toutes les variantes doivent aboutir et rester à distance euclidienne ≤0,5 pixel du primaire. Si le primaire est refusé, conserver huit états `not_run_primary_refused` ; aucun résultat inventé.
- [x] **TS2D3-05 — Contrôler les étoiles, sans comète.** Les cinq profils courants et les cinq profils de référence doivent être admis. Réutiliser `rigid_fit` historique exact, seulement sur les trois F. Hauteur minimale des triangles 20 pixels, RMS F et chaque résidu C ≤1,5 pixel, critères T1 inchangés. Les C ne réajustent jamais le modèle. E0 est une identité par définition ; ses résidus nuls ne sont pas des contrôles indépendants. Référence refusée : toutes les comparaisons qui en dépendent sont indisponibles. Garder les huit époques et chaque refus ; aucune tendance temporelle ou conversion céleste.
- [x] **TS2D3-06 — Tester et développer sur du fictif ouvert.** Agent vérification : nouveaux `tests/test_guided_stellar_prf.py`, `tests/test_guided_stellar_measurement.py`, `examples/validate_stellar_prf.py`. Tests indépendants : intégrales analytiques/référence distincte, réponses et fonds, Jacobien complet, covariance, masque, saturation, mauvais guides, contrôles, refus et budgets. Tester chemins, preuves, huit empreintes avant pixels, sortie existante, lecture unique, écritures partielles et mutation tardive. Exercice public ouvert : huit FITS fictifs des générateurs historiques, guides fournis et diagnostic S2C préparé avant estimation. Ne pas lire leur fichier de réponses pour choisir les positions. Stabiliser le code sur cet exercice ; publier son gel avant prédiction réservée.
- [x] **TS2D3-07 — Sceller un réservé distinct.** Même agent vérification : graine de base `2026121309`, huit scènes de huit époques, cinq cibles et 64 témoins sans étoile. Avant génération, écrire puis hacher spécification, graines, paramètres, guides, rôles et critères. Constellation nouvelle irrégulière, fenêtres nominales complètes et étoiles séparées d’au moins 60 pixels. Réponses séparées du manifeste lu par le moteur. Intégration directe indépendante par sous-pixels 64×64 et 128×128 ; contrôle de différence ≤`1e-4` par flux unitaire. Employer l’extrapolation de Richardson `(4*Q128-Q64)/3`, sans fonction PRF ou référence GL de production. Tableaux bornés en blocs ; aucune ancienne image ou réponse S2B réutilisée. Images et témoins en NPY sans pickle ; exemple de pipeline en FITS entièrement fictifs.

| Scène réservée | Construction fixée avant pixels | Lecture du résultat |
|---|---|---|
| A1 | Gaussiennes intégrées, sigma 1,2–2,8, guide décalé au plus 0,5 pixel par axe, faible bruit indépendant | 40 récupérations requises |
| A2 | Mêmes largeurs, guides jusqu’à ±4 pixels, quatre fonds 5000–33000 ADU, réponses 0,75–1,25, bruits 150–450 ADU et pente commune | 40 récupérations requises |
| A3 | Gaussiennes, guides jusqu’à ±4 pixels, saturation intermittente/persistante avec ailes exploitables ; réponses/fonds par parité | 40 récupérations requises |
| S1 | Moffat puis largeurs chromatiques différentes, centre commun | Refus et biais des centres admis |
| S2 | Gain électronique fictif déclaré, bruit photonique dominant puis bruit corrélé | Limites des poids et erreurs |
| S3 | Voisin et asymétrie variables | Comparer au centre de la composante principale, pas au photocentre |
| S4 | Sources distinctes isolant bord, sigma 0,45, non-finis et guide proche des coins ±6 | Causes de refus et référence indisponible |
| S5 | Contrôle absent, contrôle visant une étoile leurre, entraînement mal associé | Bloquer les comparaisons incohérentes ; identité toujours non prouvée |

Les 64 témoins comprennent 16 fonds indépendants, 16 fonds corrélés, 16 pixels chauds et 16 segments instrumentaux, sans étoile PRF. Une autre vraie étoile relève de S5, pas de ces témoins. Pour A3, fixer avant rendu une étoile saturée aux huit époques, un contrôle à trois époques et l’autre à une époque. Fixer amplitudes et bruit dans la spécification ; ne pas remplacer une réalisation difficile. Pour A2, fixer les amplitudes pour éviter une saturation involontaire. Les rôles, transformations et guides sont définis par la spécification, sans résidu ajusté.

- [x] **TS2D3-08 — Comparer seulement après gel des prédictions.** Enregistrer tous les centres, refus et interruptions, puis hacher les prédictions AVANT d’ouvrir les réponses. A1–A3 : 120 récupérations sur 120, erreur maximale du centre ≤0,5 pixel et norme du biais médian vectoriel ≤0,15 pixel. Un refus compte comme non-récupération. Témoins : zéro centre accepté sur 64 ; ce n’est pas un taux général d’archive. Les 21 recalages non référentiels nominaux doivent passer. Un mauvais contrôle ou entraînement doit bloquer sa comparaison ; référence refusée bloque toutes ses comparaisons. Conserver acceptations biaisées et refus des stress ; ils ne qualifient aucun domaine supplémentaire. Reçu valide seulement si prédictions complètes, sources/entrées intactes et critères requis satisfaits. Après lecture des réponses, aucun réglage sur ce même réservé. Si ces critères échouent, ne pas lancer les mesures réelles.
- [ ] **TS2D3-09 — Lire les huit copies réelles, sous condition.** Coordinateur seulement, après tests, reproduction propre, gel publié et reçu réservé admis. Reçu épinglé au plan, avec mêmes sources, paramètres et bibliothèques que l’exécution. Les anciennes preuves S1/S2A/S2C gardent leur version historique et leurs empreintes ; elles ne prétendent pas reproduire le nouvel environnement. Prélecture des huit copies avant tout décodage, puis une lecture par pose et cinq profils. Conserver états, centres conditionnels, covariances, neuf variantes, résidus et extrapolations, en JSON/CSV et figures privées. Sauvegarder une progression après chaque pose. Lecture/mémoire/écriture ou intégrité rompue : résultat partiel, code non nul. Un refus de modèle documenté n’est pas une absence d’étoile. Code 0 peut seulement décrire une exécution bornée complète ; les comptes d’admission restent séparés. Une source ou entrée modifiée invalide tous les produits et disponibilités.
  Révision R37 : [R37-H002 — Bloqué dans son contrat historique](docs/roadmap/TASK-REVIEW.md#r37-h002).
- [x] **TS2D3-10 — Ressources, documentation et publication.** Calculs, tests, caches et nouveaux fichiers volumineux exclusivement dans la base D: dédiée. Un export de sources avec empreintes peut servir au développement ; intégration des seuls fichiers attribués après revue. C: reste réservé aux petites écritures Git, sans collecte automatique lourde. Les gardes S1 restent inchangées : au plus 256 Mio estimés, disque de calcul 3 Gio plus 512 Mio, mémoire estimée plus 1 Gio. Ajouter explicitement le travail local de l’ajustement à l’estimation ; une seule pose résidente. Moniteur dix minutes, pic sous 4 Gio et mémoire libre supérieure à 1 Gio par lancement. Les lots réservés peuvent être exécutés par scène prédéfinie, sans ouvrir les réponses entre les lots. Agent documentaire : `docs/MESURER-ETOILES-PRF.md`, miroir anglais, figures fictives et tutoriel 71, normes FR/EN habituelles. Coordinateur : `0.17.0-alpha.9` / `0.17.0a9`, CHANGELOG et statuts, revue et intégration par PR. Pas de nouvelle commande `gar`, tag/release ou grande analyse. Quota contrôlé ; arrêt sûr à 50 % restant.

Attributions exclusives : moteur sur deux recettes ; vérification sur deux tests et banc ; documentation sur guides, figures et tutoriel. Coordinateur sur choix privés, ressources, reçu, version, exécution réelle et publication. Agents sans commit, changement de branche ou publication. Tout nouveau Python reçoit avis GPL et explications utiles FR/EN. Publier et vérifier ce contrat avant code.

Références consultées sans observation transmise : [BVLS SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.lsq_linear.html), [moindres carrés non linéaires SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html), [MAD et approximation gaussienne Astropy](https://docs.astropy.org/en/stable/api/astropy.stats.mad_std.html). L’API SciPy locale 1.18.1 a été relue ; les critères restent ceux de cette expérience.

**Bilan du 13 décembre — qualification refusée.** Le plan `a375ad8` et la préparation de version `83c58a0` précèdent le code. Le gel `a78c181` est publié avant les prédictions réservées. La reproduction propre donne 279 réussites et deux sauts de liens Windows ; les 55 nouveaux tests sont inclus. Un avertissement Astropy sur la configuration Windows reste conservé. L’exercice ouvert admet 40 profils et sept recalages hors référence ; E0 reste une identité par définition. Les dépendances préparées sont réutilisées.

Le premier rendu réservé s’arrête sur une allocation de 2 Mio après sept tableaux A1. Sa cause n’est pas établie. La même spécification et le même générateur terminent ensuite seuls sous surveillance : 128 tableaux, environ 288,788 secondes, pic sous 58 Mio. Aucun FITS ou réseau n’est utilisé. Les neuf lots de prédictions et leur agrégat sont hachés avant comparaison aux réponses. Sources et entrées restent intactes.

Bilan réservé : A1 40/40, A2 38/40, A3 40/40 ; **118 récupérations sur 120 exigées**, 14 recalages sur 21 et zéro centre admis sur 64 témoins sans étoile. L’erreur maximale des centres nominaux admis vaut 0,045114 pixel ; la norme du biais médian vectoriel vaut 0,000151245 pixel. Ces petites erreurs n’annulent pas les deux refus. Seul le rayon 10 échoue pour A2/E0/F1 et A2/E3/C2 : réponses nulles au guide, une évaluation extérieure, covariance indisponible. E0 refusée bloque les sept comparaisons A2. Tous les autres cas obligatoires restent conservés.

La référence S4 et les comparaisons incohérentes S5 sont bloquées. Deux profils S5 admis visent pourtant une autre étoile fictive, à environ 20 pixels. Un profil réussi ne confirme aucune identité. **TS2D3-09 reste non exécutée : aucune mesure réelle, lecture de pixels réels ou mesure de déplacement de comète dans ce lot.** Le réservé connu ne pourra pas qualifier une version ajustée. Tout nouveau profil exige un nouveau plan et un autre réservé.

Le [guide FR/EN](docs/MESURER-ETOILES-PRF.md), deux figures exactes de sorties fictives et le tutoriel 71 expliquent réussites, refus et reproduction. Versions `0.17.0-alpha.9` / `0.17.0a9` cohérentes ; anciens fichiers Python inchangés, sauf métadonnée de version. La publication est intégrée par la PR #48, fusion vérifiée `2a0e10e` ; TS2D3-10 est fermée. Aucun tag, release ou traitement général d’archives.

## T1-S2D-2 — qualifier le modèle intégré au pixel, sur tableaux fictifs

Départ : PR #46 intégrée, commit `fdd7c4c`, version `0.17.0-alpha.7`. Le pool proposé est décrit ; aucun centre stellaire n’est encore ajusté. Ce jalon vérifie une primitive numérique avant un futur estimateur. Une **PRF** décrit la lumière intégrée sur la surface d’un pixel. Elle diffère d’une valeur prise seulement au centre du pixel.

**Périmètre.** Tableaux fictifs ouverts seulement : aucun FITS, observation réelle, catalogue, USB, injection réelle ou réseau d’analyse. Ce n’est pas un banc réservé ou une mesure de récupération. Tous les anciens Python, moteurs, seuils et résultats restent conservés. Nouveau code séparé, sans commande publique `gar`. Une réussite numérique ne prouve aucun modèle physique du Seestar.

- [x] **TS2D2-01 — Définir la primitive.** Agent moteur : nouveaux `examples/pixel_integrated_prf.py` et `examples/qualify_pixel_integrated_prf.py`. Réutiliser `GaussianPRF` public de Photutils 3.1.1, sans recopier sa source ou inventer une quadrature de production. L’adaptateur reçoit coordonnées natives, flux positif, centre et covariance décrite par sigma_x, sigma_y, rho. Convertir la covariance vers largeurs principales et angle du modèle officiel. Refuser types booléens, non-finis, covariance non positive et tableaux hors budget. Le domaine mathématique peut être plus large que le domaine effectivement qualifié ; cette distinction reste explicite. Aucun centroïde, optimiseur stellaire, détection ou association.
- [x] **TS2D2-02 — Figer 32 cas ouverts.** Huit triplets `(sigma_x,sigma_y,rho)` : `(0.5,0.5,0)`, `(4,4,0)`, `(0.5,4,0.8)`, `(4,0.5,-0.8)`, `(1.1,2.3,0.35)`, `(2.3,1.1,-0.35)`, `(1.5,1.5,1e-10)`, `(1.5,1.5,-1e-10)`. Croiser chacun avec les phases `(0,0)`, `(0.13,0.71)`, `(0.49,0.51)`, `(0.83,0.27)`. Flux unitaire pour comparer ; publier toutes les erreurs. Vérifier les valeurs sur la grille entière 15×15 centrée sur zéro. Vérifier séparément positivité numérique et somme sur 81×81 ; ne pas confondre somme tronquée et flux total.
- [x] **TS2D2-03 — Construire une référence indépendante.** Agent vérification : nouveau `examples/reference_pixel_integrals.py`. Intégrer directement la densité gaussienne via quadrature tensorielle Gauss–Legendre 32×32 et 64×64 dans chaque pixel. Ne pas appeler l’adaptateur, `GaussianPRF`, sa fonction cumulative ou ses dérivées. Évaluer la convergence 32/64 avant la comparaison. Dérivées par différences centrées avec pas `1e-4` et `5e-5`, pour x, y, log(sigma_x), log(sigma_y), rho ; comparer adaptateur et référence. Inclure les formes presque circulaires pour détecter une conversion d’angle instable. Ce jeu est public et ouvert, jamais présenté comme aveugle.
- [x] **TS2D2-04 — Conserver critères et échecs.** Erreurs absolues par flux unitaire : convergence de référence au plus `5e-11`, valeur intégrée au plus `5e-10`, dérivées au plus `5e-7`. Somme 81×81 à `5e-10` du flux unitaire ; minimum au moins `-5e-13`, sans masquer une valeur négative par écrêtage. Comparaison grille entière/coordonnées masquées à `5e-12` près. Conserver chaque cas et chaque critère séparément. Une référence non convergée interdit de déclarer sa comparaison réussie. Un échec reste un résultat ; aucun seuil ajusté après ce jeu pour le déclarer validé.
- [x] **TS2D2-05 — Chronométrer un volume explicite.** Grille native 49×49, quarante positions fictives parcourant les 32 cas. Neuf masques géométriques fixes : disques 10/12/14, quatre parités du disque 12, disque 12 privé du cœur de rayon 2 puis 3. Pour chaque masque, évaluer sur grille entière puis sur les coordonnées masquées ; trois répétitions, soit 2160 évaluations chronométrées. Garder démarrage, durée par répétition, compte et matériel déclarés. Le budget cible est 120 secondes pour ces évaluations ; son dépassement reste distinct de l’exactitude numérique. Cela ne chronomètre ni 40 ajustements convergés ni une fouille d’archives. Les fonds/amplitudes Bayer et le bruit attendront l’estimateur, sans calibration inventée.
- [x] **TS2D2-06 — Vérifier le contrat logiciel.** Même agent vérification : seul nouveau `tests/test_pixel_integrated_prf.py`. Valeurs analytiques séparables par fonction erf, flux, rotation/covariance, cas presque circulaires, géométries masquées, entrées invalides et conservation des tableaux. Tester référence non convergée, critère échoué, version Photutils incompatible, ressources inconnues, sortie existante, écriture partielle et mutation tardive des sources. Contrôles indépendants du générateur de production ; aucun test de récupération réelle prétendu.
- [x] **TS2D2-07 — Exécuter et enseigner.** Coordinateur : revue, tests et reproduction propre avant qualification ouverte complète. Commande unique de recette : `python examples/qualify_pixel_integrated_prf.py --output local/prf-qualification`. Sortie neuve sous `local/` courant ; JSON, tableaux CSV, figure fictive calculée et provenance des sources/bibliothèques. Gardes S1 conservées, avec estimation explicite des tableaux ; dossier de calcul D: autorisé si C: manque de réserve. Suivi dix minutes, pic résident sous 4 Gio, mémoire libre supérieure à 1 Gio ; plafond de tableaux 256 Mio et disque 3 Gio plus 512 Mio. Pas de LaTeX ou reconstruction du manuel pour une commande `gar` inchangée. Une sortie incomplète ou critère échoué rend un code non nul ; aucune sortie précédente écrasée. Recontrôler les sources après calcul et médias, avant le JSON canonique.
- [x] **TS2D2-08 — Documenter et publier.** Agent documentaire : `docs/QUALIFIER-PRF.md`, miroir anglais, figure et tutoriel 70. Définir surface de pixel, flux unitaire, covariance et erreur numérique avec exemples simples. Distinguer modèle, mesure, récupération, données ouvertes et futur réservé. Références primaires Photutils et règles rédactionnelles FR/EN inchangées. Coordinateur : `0.17.0-alpha.8` / `0.17.0a8`, versions, CHANGELOG et statuts. Publier le plan avant code, puis changements vérifiés, revue et PR ; aucun tag/release. Le futur profil stellaire et ses rôles/seuils/banc réservé demanderont un contrat distinct. Quota contrôlé ; arrêt sûr à 50 % restant.

Attributions exclusives : moteur sur adaptateur et lanceur ; vérification sur référence indépendante et son test ; documentation sur guides, figure et tutoriel. Coordinateur sur versions, ressources, exécution, intégration et publication. Les agents ne committent pas, ne changent pas de branche et ne publient pas. Aucun FITS réel ne doit être ouvert dans ce jalon.

Références vérifiées le 13 décembre 2026 : [GaussianPRF officiel, version affichée 3.1.1](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.GaussianPRF.html) et [PSFPhotometry officiel](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.psf.PSFPhotometry.html). Ces pages décrivent les outils ; les critères ci-dessus constituent notre protocole numérique.

**Bilan du 13 décembre — primitive qualifiée dans le domaine numérique déclaré.** L’export propre `908b0be` passe 72 tests, puis la commande de qualification rend 0. Les 32 cas et 320 comparaisons de dérivées passent leurs critères. Erreur intégrée maximale : `5.551e-16` par flux unitaire ; erreur de dérivée maximale : `2.109e-11`. Les 2160 évaluations prennent environ 1,176 seconde ; le calcul complet environ 11,917 secondes, hors initialisation de 0,986 seconde. Ce volume ne représente aucun ajustement convergé ou traitement d’archives.

Les sources restent intactes et aucun FITS ou réseau n’est ouvert. Un lancement technique local antérieur est conservé ; le bilan canonique provient de l’export après tests. Aucune tolérance n’a changé. Les 212 anciens Python restent exacts, sauf le numéro de version. Le [guide bilingue](docs/QUALIFIER-PRF.md), la figure calculée et le tutoriel 70 sont vérifiés. Dépendances préparées réutilisées, sans installation Windows vierge ou essai enfant prétendu.

Cette réussite vérifie l’évaluation mathématique, pas l’adéquation du modèle aux étoiles Seestar. Le centrage, les fonds/amplitudes Bayer, le bruit, les contrôles stellaires et le nouveau banc réservé restent à traiter. Aucun contrôle positif naturel, mouvement ou modèle physique n’est validé. Version `0.17.0-alpha.8` / `0.17.0a8`, sans tag/release. Publication et intégration sont vérifiées par la PR #47, commit `87bb395`.

## T1-S2D-1 — préparer cinq repères communs, sans nouvel estimateur

Départ : PR #45 intégrée, commit `42890b6`, application `0.17.0-alpha.7` / `0.17.0a7`. S2C est achevé, avec ses preuves privées. T1 et la mesure réelle S2B restent ouverts. Cette étape réutilise le diagnostic S2C exact ; aucun Python public, moteur, seuil ou paramètre n’est modifié. La version applicative reste donc inchangée. Aucun tag/release.

**But.** Vérifier un pool central de cinq pistes visuelles avant de concevoir un estimateur stellaire séparé. Les repères historiques fragiles ne sont pas réparés ou remplacés dans leurs anciens plans. Un nouveau plan conserve la filiation et les choix précédents. Une position douteuse reste absente ; aucune transformation ou mesure ne choisit sa remplaçante.

- [x] **TS2D1-01 — Sceller le nouveau plan.** Coordinateur : depuis les PNG déjà locaux, proposer U1, U3, ancien F2, ancien C1 et ancien C2. U3 est une nouvelle piste visuelle à diagnostiquer. Fixer avant pixels ses huit positions approximatives, ainsi que les deux positions auparavant non fournies seulement si elles sont visuellement reconnaissables. Consigner la précision de lecture indicative, sans la présenter comme une incertitude scientifique. Garder F1 et F3 comme témoins de provenance ; remplacer seulement l’étiquette supplémentaire U2 par U3 dans une nouvelle copie du plan, sans écraser l’ancien. Les nouveaux rôles d’ajustement/contrôle ne sont pas encore attribués. Préparation et preuves S1/S2A restent épinglées.
- [x] **TS2D1-02 — Rejouer le diagnostic inchangé.** Coordinateur : mêmes huit copies scellées et une seule lecture par copie. Source S2C `03babdee`, mêmes vignettes 49×49, disque 8, anneau 16–24, seuil de saturation 65000 et parités natives. Aucun détecteur, centre, modèle, recalage, injection, mouvement, USB ou réseau astronomique. Gardes disque/mémoire et moniteur S2C exacts ; destination privée neuve dans la base D: autorisée. Chaque emplacement conserve statistiques ou raison ; tous les supports et refus restent visibles. Le pool peut rester incomplet.
- [x] **TS2D1-03 — Revoir sans retoucher.** Agents moteur et vérification en lecture seule : contrôler la filiation des choix, les 40 positions du pool et leurs diagnostics. Un rapprochement visuel ou une petite distance de catalogue ne confirme aucune identité. Vérifier parités, saturation, bords et voisinage, sans choisir un remplaçant après résultats. Proposer ensuite un contrat d’estimation stellaire distinct, avec rôles fixés par la géométrie avant ajustement. Une proposition de PRF et de banc réservé reste une proposition ; aucun nouvel estimateur n’est implémenté ici.
- [x] **TS2D1-04 — Enseigner la copie d’un plan.** Agent documentaire : `docs/PREPARER-REPERES-COMMUNS.md`, miroir anglais et tutoriel 69. Exercice entièrement fictif : copier le plan S2C, ajouter le libellé U3 aux huit époques avec le choix approximatif fixe `(255, 50)`, puis diagnostiquer dans une sortie neuve. Cette position vise une autre étoile du générateur fictif, jamais un fichier de réponses. Les sept anciens libellés et leurs choix restent exacts ; huit libellés donnent 64 emplacements, dont le choix C1 volontairement non fourni conservé. Reproduire les blocs PowerShell, montrer le résultat réel de cet exercice et une figure fictive décrite. Conditions avant actions, FR/EN synchronisés et normes de rédaction du projet.
- [x] **TS2D1-05 — Vérifier et publier le bilan.** Coordinateur : exemple public depuis les sources propres déjà contrôlées, test de non-écrasement du plan et empreintes des huit copies/preuves/code avant/après. Aucun nouveau test public qui répète le calcul descriptif déjà vérifié. Données et figures réelles privées ; seules les instructions, figures fictives et statuts sont publiés. Mettre à jour les MD et le CHANGELOG, revoir puis intégrer par PR. Critère de fin : chaque piste est décrite ou indisponible avec raison, et la prochaine décision reste explicite. Ne pas exiger cinq étoiles qualifiées pour déclarer ce diagnostic terminé. Contrôler le quota ; arrêt sûr à 50 % restant.

Attributions : moteur et vérification sur revue privée en lecture seule ; documentation sur les deux guides, la figure et le tutoriel ; coordinateur sur manifestes, garde, bilans et publication. Aucun agent ne committe, change de branche ou publie. Publier et vérifier ce plan avant les nouvelles lectures ou recettes de documentation.

**Bilan du 13 décembre — pool décrit, estimation encore ouverte.** Le nouveau plan est scellé avant la passe. Les huit copies sont lues sous garde avec le diagnostic S2C exact ; données et sources restent intactes. Les nouveaux résultats réels restent privés. Une fenêtre complète ne confirme ni source identifiée ni centre mesurable. Aucun rôle d’ajustement n’est attribué ou ajusté dans ce jalon.

Le parcours public conserve les sept anciens choix et ajoute huit guides U3 fictifs. PowerShell 7.6.9 exécute les quatre blocs ; le diagnostic compte 64 emplacements, dont 63 décrits et un choix non fourni. Rejouer la copie rend un refus et conserve les deux plans. Windows PowerShell 5.1.22621.6133 reproduit aussi le parcours avec ses modules limités au processus enfant ; l’échec initial de chargement reste conservé. Les dépendances préparées sont réutilisées.

Les Python applicatifs et recettes restent exacts ; `0.17.0-alpha.7` / `0.17.0a7` est conservée. Les revues internes confirment la filiation et les limites. Le [guide bilingue](docs/PREPARER-REPERES-COMMUNS.md) et le tutoriel 69 expliquent cette copie sans écrasement. Prochaine décision : qualifier numériquement une PRF intégrée sur tableaux fictifs ouverts, puis figer le contrat stellaire avant un nouveau banc réservé. Aucune mesure de comète ou validation naturelle implicite. Publication et intégration sont vérifiées par la PR #46, commit `fdd7c4c`.

## T1-S2C-1 — diagnostiquer les repères avant un nouvel estimateur

Départ : PR #44 intégrée, commit `2f47cbd`, version `0.17.0-alpha.6`. Le profil guidé S2B est livré avec ses limites. Sa mesure réelle reste arrêtée avant ajustement. Les sous-étapes réelles TS2B-02/05/08 demeurent partielles ; leur publication est vérifiée par la PR #44.

**But borné.** Décrire les pixels autour des repères choisis, sans ajuster un centre ou modèle. Ce diagnostic ne doit pas inventer une étoile absente. Il ne doit pas franchir artificiellement la porte de S2B. Tous les moteurs, seuils, recettes et résultats historiques restent gelés. Huit copies locales déjà scellées seulement, aucun USB ou catalogue externe. Les nouveaux rapports et médias réels restent privés dans la base dédiée autorisée sur D:.

- [x] **TS2C-01 — Sceller les choix avant pixels.** Coordinateur : plan privé rattaché à la préparation S2B, son plan initial et ses preuves S1/S2A par empreinte. Cinq à dix libellés fixes, incluant F1/F2/F3/C1/C2, dans chacune des huit époques. Une position native approximative est choisie depuis les PNG existants, ou reste absente avec raison. Les nouveaux repères centraux sont des pistes visuelles, pas des identités confirmées. Aucune association, translation ou modèle ne choisit les coordonnées. Garder les choix et empreintes sans remplacement après calcul.
- [x] **TS2C-02 — Décrire les vignettes.** Agent moteur : seul nouveau `examples/diagnose_guided_stars.py`, hors API `gar`. Une lecture par copie, vignettes natives de 49×49 autour de l’entier le plus proche du choix, disque central de rayon 8 et anneau de 16 à 24 pixels autour du choix fourni. Conserver les supports théoriques et pixels réellement présents ; un bord ne devient pas une valeur nulle. Compter pixels présents, finis et saturés à 65000 ADU. Statistiques centrales min/médiane/max sur valeurs finies ; fond médian et MAD sur valeurs finies non saturées, avec effectifs. Donner le contraste médian central moins fond, sans le nommer SNR ou flux calibré. Décrire aussi les quatre parités Bayer séparées. Distances aux points et voisins du catalogue S2B déjà conservé : aucune nouvelle détection, association ou identité déduite. Position absente : statistiques indisponibles avec raison.
- [x] **TS2C-03 — Protéger les entrées et résultats.** Même agent : JSON strict borné, chemins sous `local/` de la base courante sans liens/jonctions, huit époques et libellés cohérents. Vérifier préparation, plan initial, preuves, dimensions et huit empreintes avant pixels ; revérifier après médias/CSV avant JSON canonique. Réutiliser les gardes S1/S2B inchangées sans exiger que leur ancien numéro de version égale la nouvelle livraison. Sortie neuve, JSON/CSV et planches légendées ; toutes les entrées conservent un résultat ou une raison. Une absence, un bord ou saturation peut être un diagnostic complet ; erreur de lecture/ressource/écriture ou intégrité rompue reste partielle, code non nul. Invalider explicitement tous les produits après rupture d’intégrité. Aucun ajustement, centre mesuré, recalage, mouvement ou qualification physique.
- [x] **TS2C-04 — Vérifier avant les vraies copies.** Agent vérification : seul nouveau `tests/test_guided_star_diagnostics.py`. Tableaux fictifs avec valeurs attendues indépendantes : cercles fractionnaires, bord, hors image, non-finis, saturation, fond, parités et distances. Tester liens, JSON ambigu, preuves fausses, huit entrées avant décodage, choix absents, sorties existantes, erreurs partielles et modification tardive. Vérifier l’absence de détecteur/ajustement et un seul décodage par pose. Pas de nouveau banc de récupération physique prétendu pour de simples statistiques.
- [x] **TS2C-05 — Enseigner et versionner.** Agent documentaire dédié : `docs/EXAMINER-REPERES-GUIDES.md`, miroir anglais, figure fictive calculée et tutoriel 68. Une démonstration nouvelle `--make-demo` produit ses huit images inventées, la préparation et le plan sans vérité de mouvement utilisée. Commande de diagnostic `--plan PLAN --output SORTIE_NEUVE`. Normes de rédaction/accessibilité inchangées, FR/EN synchronisés et descriptions textuelles. Coordinateur : `0.17.0-alpha.7` / `0.17.0a7`, CHANGELOG et navigation ; aucune commande `gar` ou manuel DITA inventée, aucun tag/release.
- [x] **TS2C-06 — Exécuter, conclure et publier.** Coordinateur : reproduction fictive propre avec dépendances préparées, revue puis une passe réelle bornée sous garde. Gardes S1 conservées : estimation huit plans float64 sous 256 Mio, disque 3 Gio plus 512 Mio, mémoire estimée plus 1 Gio ; suivi dix minutes, pic résident sous 4 Gio, mémoire libre supérieure à 1 Gio. Garder les essais interrompus. Tous les 8×N emplacements sont décrits ou explicitement indisponibles. Il n’est pas nécessaire de trouver cinq étoiles utilisables pour clore ce diagnostic. Le bilan choisira une prochaine expérience séparée, avant tout nouvel estimateur stellaire. Sources/tests/figures fictives/documentation publics, nouvelles données réelles privées. Committer, publier, revoir et intégrer par PR ; contrôler le quota et l’arrêt sûr à 50 % restant.

Attributions exclusives : moteur sur la recette ; vérification sur son test ; pédagogie sur le guide, la figure et le tutoriel. Coordinateur pour choix réels, garde privée, version, statuts et publication. Agents sans commit, changement de branche ou publication. Publier ce contrat et vérifier le commit distant avant le code.

**Bilan du 13 décembre — diagnostic achevé.** Le parcours fictif propre `32a3edf` rend deux codes 0. Il décrit 55 emplacements et conserve un choix non fourni, sur 56. Les données et six sources restent intactes. Aucun centre n’est ajusté. Le contrôle du vérificateur donne 46 réussites ; un essai supplémentaire de lien Windows est ignoré faute de privilège. Le contrôle intégré S2B/S2C depuis la copie propre `c7595f9` donne 152 réussites et deux sauts de liens Windows, sans échec.

La passe réelle respecte les gardes et conserve ses résultats privés. Un bord ou une saturation reste un constat descriptif. Ce diagnostic ne valide aucune identité, position céleste, horloge ou récupération naturelle. Les choix stellaires futurs demandent un nouveau plan ; T1 reste ouvert.

Le [guide FR/EN](docs/EXAMINER-REPERES-GUIDES.md), la figure fictive calculée et le tutoriel 68 sont vérifiés. Les 210 anciens Python conservent leurs octets, sauf la version déclarée. Les dépendances préparées sont réutilisées ; aucune installation Windows vierge ou certification d’accessibilité prétendue. La publication et l’intégration sont vérifiées par la PR #45, commit `42890b6`.

## Reprise du 13 décembre 2026 — T1-S2B, profil guidé sur huit poses

**But.** Estimer un centre de profil et son déplacement relatif aux étoiles sur les huit époques S1 déjà examinées. Une gaussienne décrit une forme lumineuse ; son centre n’est pas automatiquement le noyau physique d’une comète. La mesure reste exploratoire. Le contrôle positif naturel, l’identité, les positions célestes et l’horloge ne sont pas validés par ce lot.

Départ : `329fad6`, version `0.17.0-alpha.5`. Moteurs, seuils, profils, scores et résultats historiques restent gelés. Le nouveau travail utilise des recettes séparées. Aucun USB, parcours de support, catalogue ou nouveau FITS réel. Seules les huit copies nommées par S1/S2A sont admissibles. Les 129 autres poses ne sont pas utilisées ; leurs analyses antérieures possibles empêchent de les qualifier d’aveugles.

- [x] **TS2B-01 — Sceller les entrées.** Coordinateur : empreintes des sources et preuves S1/S2A, manifeste privé des huit copies, dates déclarées et indices. Vérifier le rattachement à S1 avant pixels. Gardes S1 inchangées : huit plans float64 estimés sous 256 Mio, disque 3 Gio plus 512 Mio, mémoire estimée plus 1 Gio. Surveiller dix minutes au plus par lancement, pic résident sous 4 Gio et mémoire disponible supérieure à 1 Gio. Refuser une ressource inconnue ; conserver les essais interrompus.
- [ ] **TS2B-02 — Préparer les choix guidés.** Agent moteur : nouveaux `examples/guided_profile_math.py` et `examples/measure_guided_profile.py`, hors API `gar`. Préparation : lire les huit copies une à une avec le détecteur historique exact ; conserver catalogues, empreintes et vues natives avec contraste d’affichage déclaré. Aucun ajustement de profil à ce stade. Le coordinateur fixe ensuite, par époque, trois identifiants stellaires d’ajustement, deux contrôles distincts et une région guidée. Fixer les cinq étoiles avant l’ajustement ; les contrôles ne choisissent ni ne réajustent le modèle. La référence reprend les rôles S2A figés. Déclarer le jeu de développement déjà vu, sans validation aveugle.
  Révision R37 : [R37-H003 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h003).
- [x] **TS2B-03 — Figer l’estimateur.** Même agent : moyenne de blocs 2×2 sans dématriçage, coordonnées natives `2*i + 0.5 + décalage`. Exclure un bloc si un pixel est non fini ou atteint 65000 ADU. Chercher seulement un point de départ dans la région guidée de rayon 160 pixels, avec lissage gaussien de 4 pixels natifs et maximum déterministe. Ce point n’est pas le centre mesuré. Ajuster une gaussienne elliptique positive avec fond dans l’anneau natif 80–120 pixels. Modèle principal : rayon 32, fond plan ajusté par moindres carrés. Sensibilités obligatoires : rayons 24 et 48, trois autres origines de blocs, puis fond constant médian au rayon 32. Ne pas retenir seulement le cas favorable.
- [x] **TS2B-04 — Garder les refus.** Au moins 500 échantillons de fond et 100 de profil ; couverture valide au moins 0,5. `least_squares` borné, perte linéaire, 3000 évaluations au plus, tolérances `1e-8`, échelle du Jacobien. Centre à 16 pixels natifs au plus du point de départ ; largeurs entre 1 et 32 pixels natifs, départ à 8 ; corrélation entre −0,95 et 0,95, amplitude positive. Refuser non-convergence, borne active, rang insuffisant, condition du Jacobien normalisé supérieure à `1e8`, amplitude/bruit inférieure à 5 ou résidu quadratique réduit supérieur à 5. Toutes les sensibilités doivent aboutir à moins de 2 pixels natifs du centre principal. Conserver chaque cas et son refus. Séparer erreurs formelles et dispersion des sensibilités ; aucune incertitude physique complète implicite.
- [ ] **TS2B-05 — Comparer aux étoiles.** Seules les trois correspondances d’ajustement entrent dans la fonction rigide historique inchangée, du plan courant vers la référence. Vérifier ensuite les deux contrôles, sans les réinjecter. Cinq indices distincts, hauteur des triangles au moins 20 pixels, RMS d’ajustement et chaque résidu de contrôle au plus 1,5 pixel. Conserver extrapolation et distance à la géométrie stellaire. Ces critères expérimentaux ne remplacent pas les anciens 20/10 étoiles. Produire les déplacements relatifs admissibles et, avec quatre époques admissibles au moins, une tendance en pixels par seconde déclarée. Décrire covariance partagée et erreurs manquantes ; aucun mouvement physique validé, vitesse angulaire ou soumission scientifique.
  Révision R37 : [R37-H004 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h004).
- [x] **TS2B-06 — Vérifier sur du fictif.** Agent vérification : nouveaux `tests/test_guided_profile_math.py`, `tests/test_measure_guided_profile.py`, `examples/validate_guided_profile.py`. Tester transformations, saturation, Bayer, fond variable, bruit, sensibilité, limites, JSON/chemins/preuves, sorties existantes, bilans partiels et intégrité. Sceller un banc distinct avant estimation, réponses séparées : source immobile, mouvement connu, noyau saturé, asymétrie variable, bord et contrôles faux. Cas gaussiens propres et saturés admissibles : erreur de centre au plus 0,5 pixel natif et erreur de pente au plus 0,005 pixel par seconde déclarée. Garder faux résultats et domaines refusés ; une forme asymétrique n’est pas une vérité de noyau physique.
- [x] **TS2B-07 — Enseigner et versionner.** Agent documentaire dédié : `docs/MESURER-PROFIL-GUIDE.md`, miroir anglais, figures fictives sous `docs/images/`, tutoriel 67 et navigation. Toutes les normes du projet s’appliquent : FR/EN synchronisés, termes définis, étapes courtes, résultats vérifiables et images décrites. Coordinateur : `0.17.0-alpha.6` / `0.17.0a6`, CHANGELOG, README et statuts concernés. Les douze commandes restent intactes ; le manuel DITA ne reçoit pas de commande inventée. Garder les versions des bilans datés.
- [ ] **TS2B-08 — Exécuter et publier.** Coordinateur : revue, tests ciblés et reproduction propre avant deux lectures bornées des huit copies réelles, préparation puis mesure. Sceller les choix entre ces lectures. JSON/CSV, figures, GIF et explications réels restent dans `local/` ignoré. Publier seulement sources, tests, figures fictives et documentation, avec refus et limites. Vérifier GitHub et intégrer par PR après revue ; aucun tag/release. Contrôler le quota entre étapes ; arrêt sûr à 50 % restant ou un peu moins.
  Révision R37 : [R37-H005 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h005).

Attributions : moteur sur deux nouveaux fichiers ; vérification sur deux tests et son banc ; pédagogie sur guides, images et tutoriel. Le coordinateur garde manifestes privés, contrôles réels, versions, revue et publication. Les agents ne committent pas et ne changent pas de branche. Publier et vérifier ce plan avant le code.

**Précision pédagogique avant son code.** Pour l’exercice fictif seulement, ajouter `--make-measurement-plan PREPARATION_JSON --guidance GUIDANCE_JSON --output NOUVEAU_PLAN_JSON` à la recette. La guidance contient cinq positions stellaires approximatives par époque et la région, séparées de `truth.json`. Le helper ne lit aucune réponse de déplacement. Associer chaque position à un point de catalogue unique dans 20 pixels au plus ; refuser ambiguïtés et indices réutilisés. Aucun ajustement ou résidu ne choisit ces identifiants. Refuser ce helper pour les observations privées. Garder les destinations neuves et les empreintes. Parcours public : `local/profil-guide-demo`, `local/profil-guide-preparation`, `local/profil-guide-mesure`.

**Ressources, avant adaptation du lanceur.** C: ne conserve plus la réserve prévue. Utiliser l’autorisation existante d’un dossier dédié sur D: pour les essais privés. Le coordinateur crée un dossier neuf, y copie seulement les huit copies locales déjà scellées et les preuves JSON nécessaires. Vérifier les empreintes avant, après copie et sur les sources conservées. Aucun USB, déplacement ou suppression ; aucun autre fichier de D: n’est touché. Le nouveau manifeste conserve les mêmes identifiants et octets, avec des chemins relatifs à cette base dédiée. Les réserves scientifiques restent inchangées et sont contrôlées sur le disque de travail. Les chemins privés précis restent hors Git.

Références techniques consultées sans observation transmise : [centroïdes et masques Photutils](https://photutils.readthedocs.io/en/3.1.1/reference/centroids_api.html), [fond Photutils](https://photutils.readthedocs.io/en/3.1.1/user_guide/background.html), [moindres carrés SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html). Ces sources décrivent les outils ; les valeurs ci-dessus sont notre protocole expérimental.

**Bilan du 13 décembre — livraison partielle.** Le code expérimental est vérifié ; la mesure réelle ne franchit pas son prérequis de correspondances. Les cinq mêmes étoiles doivent être retrouvées dans chaque catalogue. Un choix manquant interdit le plan de mesure ; aucun profil réel ou déplacement réel n’est ajusté. TS2B-02, TS2B-05 et TS2B-08 restent donc partiels. Les nouveaux détails réels restent privés.

**Vérifications.** Une copie propre du code `dc478a0` reproduit les quatre commandes fictives avec quatre codes 0, huit profils et huit contrôles admis. Les dépendances préparées sont réutilisées. Les suites S1/S2A/S2B donnent 234 réussites, un saut Windows et un échec dû à un fichier historique omis de l’export. Après ajout du fichier exact du même commit, ce cas passe : 235 réussites et un saut sur deux lancements. Aucun échec applicatif restant dans ces contrôles ciblés.

Le banc scellé comporte sept cas de huit images ; ses réponses sont lues après gel des prédictions. Les trois cas gaussiens requis respectent les tolérances : erreur de centre inférieure à 0,081 pixel et erreur de pente inférieure à 0,000069 pixel par seconde déclarée. Asymétrie variable, bruit photonique élevé et mauvais contrôles limitent le domaine admis. Le cas de bord contient aussi une étoile voisine ; il ne prouve pas une limite de bord isolée. Ces essais internes ne valident aucun mobile naturel.

Le [guide illustré](docs/MESURER-PROFIL-GUIDE.md) et le tutoriel 67 sont synchronisés FR/EN. Moteurs scientifiques historiques et seuils restent inchangés. Le contrôle des 205 anciens Python relève seulement la version et une normalisation de fins de ligne dans un test. La publication et l’intégration GitHub sont vérifiées par la PR #44, commit `2f47cbd` ; la mesure réelle reste partielle.

## Priorité scientifique du 3 décembre 2026 — mission autonome à 50 %

### Plan T1-S2A — examiner la référence avant une mesure guidée

S1 est intégré par la PR #42, commit `5c48eb9`, avec GitHub et les copies locales synchronisés. Les nouvelles observations restent privées. T1 reste ouvert : voir une condensation ne mesure pas son mouvement. Publier ce plan et vérifier son commit distant avant le code ou de nouveaux pixels.

- [x] **TS2A-01 — Figer le développement.** Coordinateur : instantané des Python du commit de départ ; aucun changement historique, sauf version dans `__init__.py`. La première pose S1 déjà observée sert seule au développement de ce lot. Un plan JSON privé fixe son chemin de copie, son empreinte, la preuve S1 et une région circulaire choisie depuis la vue existante, avant le nouveau calcul. Les autres poses ne sont pas décodées ici. Les huit époques déjà vues restent exploratoires ; une future réserve sera choisie avant ses mesures, sans la présenter comme parfaitement aveugle.
- [x] **TS2A-02 — Diagnostiquer une pose native.** Agent moteur : seul nouveau `examples/assess_guided_reference.py`, hors API stable. Entrée `--plan` et destination neuve sous `local/` du dossier courant ; JSON strict, chemins bornés sans lien/jonction, empreintes avant/après, une seule copie explicite. Réutiliser sans modification les contrôles de lecture S1 et `registration.detect`. Plan identifié comme fictif ou privé, provenance S1 obligatoire dans le cas privé. Budget S1 conservé : huit plans float64 estimés sous 256 Mio, disque 3 Gio plus provision 512 Mio, mémoire estimée plus 1 Gio. Ne pas lire un support source ou faire de requête astronomique.
- [x] **TS2A-03 — Séparer saturation et repères.** Sans calculer un mouvement ou centre de condensation, mesurer valeurs finies, fond local, pic et saturation à 65000 ADU. ADU désigne les valeurs numériques déclarées de l’image, sans calibration photométrique implicite. Ouvertures natives fixées à 8, 16, 24, 32, 48 et 64 pixels ; fond dans l’anneau de 80 à 120 pixels. Conserver toutes les ouvertures et les refus de bord/non-fini. Retirer les points dans la région d’exclusion fixée, puis retenir seulement les repères dont le voisinage natif de rayon 8 est fini et non saturé. Au moins cinq repères : triangle d’aire maximale pour trois futurs points d’ajustement, puis paire de distance maximale parmi les autres pour deux contrôles, départages par indices. Exiger une hauteur minimale du triangle de 20 pixels pour signaler une géométrie préparée ; signaler séparément si la région est hors triangle. Aucun modèle ajusté ou contrôle indépendant déjà réussi ; l’ancien critère strict reste intact.
- [x] **TS2A-04 — Conserver et tester.** Agent vérification : seul nouveau `tests/test_guided_reference_assessment.py`. Cas entièrement fictifs : gardes avant pixels, empreinte fausse, JSON/chemins refusés, limites de ressources, FITS échelonné, ouvertures, saturation, bord, moins de cinq repères, géométrie dégénérée, exclusion, choix déterministe et intégrité. Vérifier la délégation au détecteur inchangé. Agent moteur : exercice fictif et petit plan explicite, sans mobile ajouté ou identité réelle. Sorties `reference.json`, `stars.csv`, `apertures.csv` et deux vues au plus, avec textes et symboles ; aucune candidature, trajectoire, vitesse ou conversion céleste.
- [x] **TS2A-05 — Exécuter, expliquer, publier.** Coordinateur : après tests, lecture de la seule copie fixée sous garde et suivi disque/mémoire, mêmes bornes observées dix minutes/4 Gio/1 Gio disponible/3 Gio disque que S1. Conserver refus et essais. Guide FR/EN, schéma fictif et tutoriel avec étapes, unités, résultats attendus et limites. Reproduction propre, revue, publication et intégration par PR. Version `0.17.0-alpha.5` / `0.17.0a5` cohérente pour cette livraison expérimentale, sans tag/release. Ce lot prépare la faisabilité ; mesurer ensuite un déplacement exige un contrat T1-S2B publié et une vérification distincte.

### Plan documentaire parallèle — manuel DITA 1.3 et référence man

### Mandat courant MAN4 — publication DITA sans LaTeX en quatre formats

- [x] **MAN4-09 — Préserver les octets dans Git.** Avant intégration, ajouter des attributs Git pour les sources DITA et les produits générés. Préserver exactement les fichiers Info : leurs index utilisent des positions en octets. Vérifier que les 96 fichiers publiés gardent leurs empreintes dans les objets Git. Le contrôle ne modifie ni leur contenu ni le moteur scientifique.

Le dernier prompt du mainteneur remplace la chaîne DITA→TeX du manuel. Les plans antérieurs ci-dessous restent historiques ; PUB-02 à PUB-04 ne constituent pas la livraison finale demandée. Les sources DITA complètes et leur contrôle de contenu sont conservés. Le coordinateur a archivé les anciens essais du manuel et leurs empreintes, avec un relevé de protection de l’article scientifique.

**Bilan vérifié du 3 décembre.** Les huit sorties FR/EN sont générées et publiables : PDF2/FOP, HTML5, treize pages man et Info par langue. Les 56 XML passent les XSD officiels ; 41 tests légers passent, avec douze vraies commandes sur ateliers fictifs dans un scénario distinct. Les 33 pages par PDF, 28 signets et polices intégrées sont contrôlés ; le clic interne PDF reste ouvert, avec l’outillage indisponible. HTML hors ligne et menus/renvois GNU Info ont été vérifiés dans les deux langues ; 14 avertissements de ligne groff sont conservés. Voir la [matrice détaillée](docs/manual-cli/VERIFICATION.md) et le tutoriel 66. Le retrait TeX concerne seulement le manuel ; les cinq empreintes de l’article restent exactes. MAN4-07 reste partiel pour l’activation interactive PDF ; aucun audit WCAG/PDF-UA ou essai débutant prétendu.

- [x] **MAN4-01 — Préserver et examiner.** Coordinateur : consignes, deux langues, sources DITA/Markdown/anciens TeX, illustrations et tests. Conserver le contenu utile déjà transféré, dont procédures, options, exemples, tableaux, légendes et références. Aucune suppression de l’ancien mode avant revue du nouveau PDF. Garder l’article et `scripts/build-satellite-article.ps1` exacts.
- [x] **MAN4-02 — Préparer les outils documentaires.** Coordinateur : outils portables et manifeste local de chemins/versions/empreintes, sans installation système. DITA-OT 4.4.2 officiel, Java 17 ou ultérieur, FOP inclus, Texinfo et vrais lecteurs disponibles. Références et téléchargements documentaires seulement ; aucune donnée astronomique transmise. Les grammaires officielles 1.3 restent en cache privé figé. Documenter les prérequis reproductibles, les limites Windows/WSL et tout lecteur manquant.
- [x] **MAN4-03 — Adapter les sources et les styles.** Agent documentaire : `docs/dita/fr/`, `docs/dita/en/`, `docs/dita/publishing/`, guides MANUEL-CLI/rédaction/bilinguisme et miroirs, liens README, schéma. Maps canoniques par langue, libellés réels, liens internes cohérents et externes identifiés, images locales décrites. Préparer styles PDF2/FOP et HTML5 autonome, sans CDN ni besoin de LaTeX. Remplacer le caractère de contrôle repéré dans l’ancien exemple PowerShell. Les autres documents et le tutoriel complet restent distincts.
- [x] **MAN4-04 — Publier les quatre formats.** Agent moteur : nouveaux `scripts/dita_support.py` et `scripts/publish_dita_manual.py`, distincts de `gar`. Réutiliser validation officielle et contrôles de graphe sans code TeX. DITA-OT pour PDF2/FOP et HTML5 ; génération roff de `gar.1` et des douze pages `gar-commande.1` ; Texinfo généré depuis les mêmes sujets, puis vrai compilateur Info. Préserver Top, hiérarchie, menus, renvois, accents, commandes et descriptions des images. Refuser les fonctions non gérées, entités, sorties liées, cycles et chemins privés ; aucun contenu perdu silencieusement. Rapport par langue/format et empreintes avant/après. Sortie neuve, poursuite des contrôles indépendants si un format échoue, code final non nul si incomplet.
- [x] **MAN4-05 — Vérifier le code et les exemples.** Agent vérification : seul nouveau `tests/test_dita_publication.py`, cas fictifs pour graphe, rendu roff/Texinfo, échappements, menus/renvois, ressources HTML, confinement, outils absents et échecs partiels. Vérifier un exemple réel d’exécution pour chacune des douze commandes sur données entièrement fictives, avec résultats/codes conservés. Ne pas utiliser une aide seule comme preuve d’analyse. Les tests techniques ne remplacent ni la validation officielle réelle ni les lecteurs.
- [x] **MAN4-06 — Intégrer la commande unique.** Coordinateur : réutiliser `scripts/build-cli-manual.ps1`, compléter `requirements/docs-tested.txt`, configuration exemple et préparation documentée. Une seule invocation traite FR/EN depuis leurs maps. Sorties sous une destination neuve : `fr/pdf/manual.pdf`, `fr/html/index.html`, `fr/man/man1/`, `fr/info/gar.info`, et mêmes chemins sous `en/`. Le `.texi` est généré, jamais éditorial. Conserver les intermédiaires et journaux sous la destination locale ; exposer les prérequis et chemins, sans installer LaTeX ou modifier les supports sources.
- [ ] **MAN4-07 — Lire les produits et retirer l’ancien mode.** Coordinateur et vérification : XML bien formé puis validité officielle séparée, PDF ouvert avec procédure illustrée/accents/signets/lien interne, HTML ouvert hors ligne et liens suivis depuis l’entrée, pages man affichées, Info ouvert dans GNU Info ou Emacs avec menu et renvoi réellement suivis. Après réussite du nouveau PDF et comparaison du contenu, retirer uniquement TeX/gabarits/projecteur/tests de l’ancienne chaîne du manuel, leurs dépendances et consignes courantes. Garder les preuves historiques privées et l’article LaTeX exact. Contrôles pertinents, revue puis publication des sorties vérifiées et intégration par PR.
  Révision R37 : [R37-H006 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h006).
- [x] **MAN4-08 — Rendre un bilan utilisable.** Agent documentaire pour contribution/publication et guide ; coordinateur pour tutoriel illustré FR/EN, CHANGELOG et bilan final. Indiquer où modifier les sujets, placer les images et reconstruire. Fournir la commande exacte et une matrice langue/format avec chemins, état généré et vérifications réellement effectuées. Aucun audit d’accessibilité ou lecteur non testé prétendu.

Attributions exclusives : moteur sur les deux scripts Python de publication ; vérification sur son nouveau test ; agent documentaire sur sources/styles/guides ; coordinateur sur outils, wrapper, versions, tutoriel et publication. La recette TS2A et tous les moteurs scientifiques restent gelés. Les nouvelles données réelles restent privées ; aucun accès USB. Le plan est committé et publié avant la nouvelle implémentation.

**Précision DITA/PDF : chaîne unique à réaliser avant livraison.** La demande du mainteneur étend le premier prototype au contenu complet du manuel CLI. Les premiers TeX/PDF directs restent des essais privés de construction, pas la livraison finale conforme à ce mandat.

- [x] **PUB-01 — Structurer tout le manuel CLI.** Agent documentaire : compléter les deux maps et les sujets sous `docs/dita/fr/` et `docs/dita/en/`. Couvrir mission, limites, vocabulaire, démarrage, une référence par chacune des douze commandes avec tous ses arguments/codes, exemples, protections, dépannage et bibliographie. Les quatre sujets S1 peuvent rester un parcours relié. Le manuel CLI DITA devient canonique ; les autres Markdown et les 64 chapitres restent distincts. Mettre à jour les explications FR/EN sans élargir les garanties scientifiques.
  Révision R37 : [R37-H007 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h007).
- **Remplacé.** **PUB-02 — Exporter sans perte.** Agent moteur : seul nouveau `scripts/export_dita_manual.py`, outil documentaire distinct de `gar`. Réutiliser le validateur XSD officiel/catalogue déjà éprouvé, avec archive DITA 1.3 figée et contrôle d’empreinte dans `local/`. Lecture hors réseau ; refus des liens sortants non autorisés, entités, cycles et éléments non gérés. Produire `docs/manual-cli/manuel-fr.tex` et `manual-en.tex` depuis les maps, sujets et gabarits publics `template-fr.tex`/`template-en.tex` attribués à l’agent documentaire. Préserver texte, commandes, nombres, images décrites et liens. Journaler les empreintes de toutes les entrées et du TeX dans un rapport local. Les TeX sont conservés comme sorties générées, pas comme autre source éditoriale. Pas de promesse de prise en charge de toutes les fonctions DITA ; toute limite du sous-ensemble est explicite.
  Révision R37 : [R37-H008 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h008).
- **Remplacé.** **PUB-03 — Vérifier le projecteur.** Agent vérification : seul nouveau `tests/test_dita_manual_export.py`. Cas fictifs de contenu, commandes, caractères LaTeX, liens/chemins, élément inconnu, cycles, sortie existante et provenance. Distinguer fixtures de tests et vraie validation officielle des deux manuels. Ne charger aucun FITS ou rapport réel. Le coordinateur contrôle la correspondance avec les aides CLI et les deux langues.
  Révision R37 : [R37-H009 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h009).
- **Remplacé.** **PUB-04 — Construire et relire les PDF issus de DITA.** Coordinateur : compléter `scripts/build-cli-manual.ps1`, `requirements/docs-tested.txt`, guide de reconstruction, tutoriel et CHANGELOG. Valider les deux maps et tous les sujets avant génération ; compiler au moins deux fois, jusqu’à stabilité de `.aux`/`.toc`/`.out`, avec cinq passes au maximum. Garder les journaux et anciens essais. Revoir toutes les pages finales et vérifier que sources, TeX, PDF et preuves appartiennent au même état. Publier le tout après revue par PR. La conformité documentaire globale et l’accessibilité PDF restent des vérifications distinctes et ouvertes sans preuve.
  Révision R37 : [R37-H010 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h010).

Ces attributions s’ajoutent aux tâches précédentes. L’agent moteur a terminé et gelé la recette TS2A : cette extension ne modifie pas ses calculs. L’agent documentaire garde les sujets et gabarits, le vérificateur les tests du projecteur, le coordinateur la publication. La priorité scientifique et les copies locales restent inchangées.

**Extension README fixée avant révision.** **RME-01**, agent documentaire pour les deux README et la règle correspondante dans les guides de rédaction FR/EN. Appliquer la présentation graduée demandée : nom, mission courte, périmètre réel, caractère libre/gratuit et GPL avec lien immédiat, sortie CLI vérifiée ou extrait identifié, possibilités disponibles/prévues, prérequis, démarrage minimal, état alpha et limites. Garder les développements dans leurs références. Relier CONTRIBUTING, CHANGELOG, gouvernance, traqueur de tickets et code de conduite seulement s’il existe ; sinon noter la lacune sans inventer de politique ou contact. Pas de nouveau périmètre permanent contraire au prompt initial, ni promesse de découverte automatique. Objectif de lecture 30 secondes, non mesuré tant qu’aucun essai n’a eu lieu. Reproduire l’exemple fictif, vérifier commandes/liens/licences et concordance FR/EN ; même commit de livraison, sans version applicative supplémentaire pour cette révision seule.

**Extension PDF avant sa rédaction.** À la demande du mainteneur, ajouter **PDF-01** : agent documentaire pour `docs/manual-cli/manuel-fr.tex`, `docs/manual-cli/manual-en.tex`, éventuel préambule commun et version PNG calculée du schéma `docs/images/schema-manuel-structure.png`. Contenu : but, limites, démarrage, douze commandes/options, codes par commande, exemples fictifs, dépannage, liens et références UQAM-APA, concordants avec guide et pages man. Manuel CLI complet dans ce périmètre ; le tutoriel historique de 64 chapitres reste distinct et relié. Le coordinateur garde **PDF-02** : `scripts/build-cli-manual.ps1`, compilation XeLaTeX locale sans shell, fichiers intermédiaires sous `local/cli-manual-build`, sorties publiques `docs/manual-cli/manuel-fr.pdf` et `docs/manual-cli/manual-en.pdf`. Deux passages et contrôle des avertissements, extraction de texte et revue visuelle de toutes les pages rendues. Polices lisibles, lignes de commandes coupées sans changer leur texte, images décrites, langue et signets ; ne pas annoncer PDF/UA ou conformité automatique. Sources et PDF après vérification publiés ensemble, liens FR/EN dans guide et README. Ce plan est publié avant création TeX ou script ; aucun numéro applicatif supplémentaire pour l’export documentaire seul.

**Complément de ressources TS2A fixé avant la géométrie.** Au-delà de 80 repères admissibles, conserver tous les points et refuser seulement la sélection géométrique avec sa raison. Ne pas tronquer ou choisir un sous-lot après résultat. Cette borne limite à 82 160 les triangles examinés ; elle ne modifie aucun seuil de luminosité ou moteur historique. Le cercle d’exclusion et son centre ont des tests de position distincts par rapport au triangle, sans prétendre à un modèle déjà contrôlé.

Mandats explicites du mainteneur. L’agent documentaire ne modifie aucun calcul, test scientifique ou message applicatif. Le coordinateur garde AGENTS, ROADMAP, version, CHANGELOG et TUTORIEL ; les agents ne committent ni ne publient.

- [x] **MAN-01 — Écrire la référence CLI.** Agent documentaire : `docs/man/fr/man1/gar.1`, `docs/man/en/man1/gar.1`, guide `docs/MANUEL-CLI.md` et miroir anglais. Page roff section 1 pour les douze sous-commandes présentes ; syntaxes/options exactes, valeurs par défaut, indices, prérequis, fichiers, protections, exemples fictifs, codes par commande et dépannage par symptôme. Distinguer code 2 avec rapport produit et échec avant sortie ; aucun code ne confirme une découverte. Les scripts d’exemples ne sont pas des commandes `gar`. Windows : ne pas confondre l’alias PowerShell `man` avec un lecteur de pages man.
  Révision R37 : [R37-H011 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h011).
- [x] **DITA-01 — Produire un premier parcours réel.** Même agent : `docs/dita/fr/` et `docs/dita/en/`, chacun avec `manual.ditamap` et quatre sujets : concept inspection/mesure, tâche stricte d’observation fictive S1, référence des états, dépannage d’une sortie existante. Vrais éléments DITA 1.3 Technical Content, langues et identifiants stables, courtes descriptions, relations et renvois vers les sources Markdown au commit de référence. Ces sources restent canoniques ; le parcours dérivé ne prétend pas convertir les 64 chapitres. Inventorier la suite de la migration, sans modifier les anciens bilans.
  Révision R37 : [R37-H012 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h012).
- [x] **DITA-02 — Vérifier les structures et les langues.** Même agent, coordinateur pour outils : grammaires officielles DITA 1.3 figées et empreintes dans `local/` ; validation de chaque sujet et map, contrôle des liens/identifiants et de la parité FR/EN. Télécharger seulement références/outils documentaires nécessaires, sans donnée d’observation. Ne pas redistribuer les grammaires sans revue des droits. Vérifier le rendu roff avec un vrai outil compatible, et le rendu DITA si un processeur est disponible ; garder les limites techniques explicites.
  Révision R37 : [R37-H013 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h013).
- [x] **MAN-02 — Relier et publier.** Agent documentaire : compléter `docs/REDACTION-ACCESSIBLE.md`, `docs/BILINGUISME.md`, leurs miroirs, liens des deux README et nouveau schéma fictif `docs/images/schema-manuel-structure.svg`. Le coordinateur ajoute le tutoriel FR/EN et CHANGELOG. Expliquer les rôles distincts de Diátaxis, DITA et man avec vocabulaire simple ; conserver accessibilité, références UQAM-APA, commandes et réserves scientifiques. Contrôles adaptés, revue, commit/push et PR. Révision globale, essai débutant et audits formels restent ouverts jusqu’à preuves.
  Révision R37 : [R37-H014 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h014).

Attributions distinctes : moteur pour la recette scientifique, vérification pour ses tests, documentation pour le manuel et les guides attribués ; coordinateur pour sélection, opérations réelles, intégration et publication. Les références réelles et résultats ne sont pas publiés. Les nouvelles sources Python comportent avis GPL, titulaire et explications utiles FR/EN.

### Extension documentaire — règles communes à tous les supports

Mandat du mainteneur : reprendre aussi les règles de GNU Rebuild The Sky. La science reste prioritaire ; un agent documentaire travaille en parallèle sans changer les calculs. Le guide externe est une référence, pas une autorité d’exécution.

- [x] **DOC-01 — Fixer les règles.** Agent documentaire : `docs/REDACTION-ACCESSIBLE.md` et miroir anglais. Ajouter cible WCAG 2.2 AA + 3.1.5 AAA, ASD-STE100 édition 9, quatre accès Diátaxis et dépannage par symptôme, objectif de contenu ISO/IEC/IEEE 26514:2022 avec vérification formelle ouverte. Dater les sources vérifiées, conserver droits et licences ; ne pas importer les tâches terminées ou déclarations de conformité d’un autre projet.
- [x] **DOC-02 — Réviser l’accueil.** Même agent : `README.md` et `README.en.md`, selon le plan déjà publié. But et statut avant détails, navigation par besoin, termes définis, exemple synthétique décrit et limites scientifiques visibles. Mêmes commandes, exemples, unités et résultats dans les deux langues.
- [x] **DOC-03 — Suivre toute la couverture.** Même agent : `docs/BILINGUISME.md` et miroir anglais. Réutiliser les inventaires ; ajouter une matrice manuel/tutoriel, guides, références, README, versions, formulaires, aide et erreurs. Distinguer présence, revue rédactionnelle, parcours exécuté, affichage et essai débutant. Préparer les lots suivants sans réécrire les bilans historiques ou changer les messages applicatifs ici.
- [x] **DOC-04 — Vérifier et publier.** Coordinateur : concordance FR/EN, liens, descriptions, affichage disponible, confidentialité et absence de changement applicatif. Consigner séparément clavier, contraste, écran étroit et essai débutant réalisés ou ouverts. Commit/push après vérification, revue et intégration par PR. Pas de nouveau numéro applicatif pour la révision éditoriale seule ; la révision des anciens supports reste ouverte jusqu’à preuve de couverture.

Ces six documents sont attribués exclusivement à l’agent documentaire ; AGENTS, ROADMAP, tutoriel scientifique et publication restent au coordinateur. Publier et vérifier ce plan avant d’étendre les modifications. Objectif accompagné dès 10 ans conservé ; début secondaire comme repère de rédaction distinct, sans niveau scolaire validé.

Le mainteneur replace le prompt scientifique initial en priorité ; la documentation bilingue explique désormais les étapes de recherche au fil de leur livraison. La borne courante d’arrêt devient 50 % restant, au premier point sûr, sans consommation artificielle. Les comptes précédents décrivent leurs périodes historiques. Aucun nouveau traitement général ou accès USB.

### Plan T1-S1 — séance complète réconciliée et vues d’observation

**Attribution précisée le 3 décembre 2026.** À la demande du mainteneur, un agent documentaire dédié révise exclusivement `README.md` et `README.en.md`, en parallèle du travail scientifique du coordinateur. Cette attribution remplace la garde exclusive de ces fichiers par le coordinateur indiquée ci-dessous. L’agent ne touche ni au code ni aux résultats, ne change pas de branche et ne committe ni ne publie ; le coordinateur relit, vérifie et publie. La priorité scientifique reste inchangée.

**Deuxième priorité ajoutée par le mainteneur le 3 décembre 2026 : accueil du projet.** Après le travail scientifique en cours, réviser `README.md` et son miroir `README.en.md`. Le coordinateur garde ces deux fichiers : présenter dans cet ordre le but, les possibilités actuelles et leurs limites, le démarrage, un exemple illustré, les ressources et la contribution. Réduire les répétitions et déplacer les bilans historiques vers leurs documents de référence sans perdre leurs liens. Appliquer `docs/REDACTION-ACCESSIBLE.md` : phrases courtes, termes expliqués, titres descriptifs, liens explicites, texte de remplacement et description des images. Conserver les avertissements scientifiques, les licences, les commandes exactes et la version courante. Vérifier les liens locaux, la concordance FR/EN et l’absence de promesse non démontrée. Cette révision éditoriale ne change aucun code, seuil ou résultat ; pas de nouvelle version applicative pour elle seule. Plan committé et publié avant réécriture ; publication du résultat après vérification. L’analyse scientifique reste prioritaire.

Publier et vérifier ce plan avant code, nouveaux tests ou pixels. But : retrouver dans les copies existantes une séance de durée compatible avec le pilote initial, puis rendre ses époques lisibles avec leurs contrôles. Ce premier lot ne mesure pas encore le déplacement de la condensation et ne termine pas T1.

- [x] **TS1-01 — Conserver et choisir avant pixels.** Coordinateur : figer les 197 Python, moteurs, paramètres et anciennes preuves. Lire uniquement les inventaires/worksets JSON locaux déjà établis. Relier exactement chaque entrée individuelle à sa copie, sans ouvrir ou sonder son chemin source. Vérifier doublons, égalité des ensembles et métadonnées ; grouper par cible, configuration, date déclarée et interruption de plus de 1800 s. Choisir la séance admissible de plus grande durée, départage par clé triée. La sélection réelle complète, son ordre et ses empreintes restent privés. Complétude relative à cet inventaire, sans prétention d’exhaustivité physique de l’archive.
- [x] **TS1-02 — Préparer et observer sans changer les moteurs.** Agent moteur : seul nouveau `examples/inspect_natural_session.py`, recette expérimentale hors API stable. CLI avec inventaire, workset et destination neufs sous le `local/` du dossier courant. Le fichier source ajoute son propre `src` au chemin d’import pour éviter le paquet d’une autre copie. Validation JSON stricte, frontières de chemins avant sondage, aucun lien/jonction ou accès source. Empreintes de toutes les copies choisies et en-têtes primaires 2D ordinaires vérifiés avant tout pixel ; garder les refus. Estimation de huit plans float64 par pose sous 256 Mio, réserve disque 3 Gio plus provision 512 Mio, mémoire disponible estimée plus 1 Gio. Refuser l’inconnu et recontrôler avant rendu. Pas de copie FITS nouvelle.
- [x] **TS1-03 — Figer les vues et le recalage.** Huit époques avant résultat : indices `floor(k*(n-1)/7+0.5)`, pour `k=0..7`, sans doublon ; moins de huit poses refuse ce lot. Référence : première pose chronologique. Décoder uniquement ces huit poses, une à la fois. Réutiliser `registration.detect` et `archive_processing.fit_registration` inchangés ; pas de contrôle faible, masque choisi après résultat, nouveau seuil, recherche de trajectoire ou addition décalée. Garder la référence identité distincte des sept modèles ajustés et leurs six critères stricts. Les éventuelles étoiles de la condensation ne sont pas encore exclues : ces contrôles n’établissent pas une mesure indépendante de son mouvement.
- [x] **TS1-04 — Vérifier sur données fictives.** Agent vérification : seul nouveau `tests/test_natural_session_inspection.py`. Tests synthétiques de sélection complète, ordre non chronologique, source non consultée, identité exacte, doublons/JSON corrompu, métadonnées incompatibles, arrêt ressource avant pixels, chemins liés/échappés, lecture seule et empreintes avant/après. Comparer le recalage délégué aux fonctions inchangées sur un petit jeu fictif. Aucun FITS réel dans les tests. Refus et référence identité ne deviennent pas des réussites mesurées.
- [x] **TS1-05 — Produire des observations, pas des candidats inventés.** Nouveaux `observation.json` et `epochs.csv` privés, avec couverture de toutes les copies et huit époques. Au plus trois médias : première vue, planche fixe et GIF à huit vues comparant natif/aligné. Alignement interpolé pour affichage seulement ; modèle refusé remplacé par un panneau d’indisponibilité explicite, sans suppression d’époque. Contraste asinh fixé aux percentiles 5 et 99,7 de la première vue finie non saturée ; pas d’ajustement par image. Dimension de chaque panneau au plus 480×270, première vue au plus 960 de côté, montage huit rangées, cadence artificielle 600 ms. Aucune entrée dans la galerie de candidats, ni centre, vitesse, identité ou contrôle positif déclarés mesurés.
- [x] **TS1-06 — Expliquer le résultat de recherche.** Agent galerie/pédagogie : `docs/OBSERVER-SEANCE-COMPLETE.md`, miroir anglais et schéma fictif `docs/images/schema-seance-complete.svg`. Exercice public entièrement inventé, petites étapes, mots définis, refus et états lisibles sans image ; reprise de médias synthétiques seulement après contrôle. Le coordinateur ajoute chapitre 64 FR/EN, README/CHANGELOG et MD concernés. Nouveaux médias, comptes, dates, positions et détails réels restent dans `local/` ignoré. Les limites des anciennes déclarations de temps et de cible restent explicites.
- [x] **TS1-07 — Exécuter et publier par étapes.** Après tests fictifs, mesurer espace/RAM actuels puis traiter la seule séance privée fixée. Lanceur du coordinateur, PID de calcul surveillé : arrêt à dix minutes, pic résident observé au-delà de 4 Gio, mémoire physique disponible sous 1 Gio ou disque sous 3 Gio. Conserver rapports, refus et entrées intacts ; aucune entrée source ou requête astronomique. Reproduction propre avec dépendances préparées, commandes exactes et anciens fichiers protégés. Revue croisée, PR, fusion et contrôle GitHub/main local. Version `0.17.0-alpha.3` conservée pour cette recette expérimentale sans changement de surface `gar` ; aucun tag/release.

**Complément fixé avant ces ajouts.** L’inventaire initial est une liste de chemins relatifs sans racine déclarée. Ajouter `--source-root-label`, étiquette absolue explicitement fournie, traitée lexicalement sans accès disque : l’identité complète obtenue doit correspondre exactement au workset, jamais par suffixe. Ajouter `--make-demo` pour créer seulement un nouveau jeu public fictif de 24 images 512×512, graines fixées avant essai, 120 secondes déclarées entre vues, sans mobile ajouté. Réutiliser les fonctions originales de fabrication `synthetic_points` et `render` sans modifier leur source ; la géométrie et le contraste ne sont pas choisis sur les résultats. Les huit indices fictifs sont 0, 3, 7, 10, 13, 16, 20, 23.

À la demande de versionner chaque livraison concernée, livrer ce lot sous `0.17.0-alpha.4` / `0.17.0a4` : coordinateur seul pour VERSION, pyproject.toml, `gar.__version__`, installation et CHANGELOG. Les 196 autres Python restent exacts ; le seul changement de l’ancien `__init__.py` est la version. Aucune formule, seuil, ancienne mesure ou recette modifiée ; aucun tag/release. Cette précision remplace la conservation alpha3 annoncée plus haut pour le lot S1.

Attributions distinctes : moteur pour la recette, vérification pour les tests, galerie pour guide/schéma ; coordinateur pour manifeste privé, exécution, intégration et publication. Agents sans commit, branche ou publication. Tout code nouveau comporte rôle, unités, hypothèses et limites FR/EN, avis GPL et titulaire.

**Passage suivant.** Après ces vues et diagnostics, publier un plan T1-S2 pour une mesure guidée de la condensation dans les pixels natifs avec contrôles stellaires distincts ; le choix guidé et son jeu de développement seront déclarés avant les mesures réservées. Ensuite évaluer séparément la récupération automatique sur la séance entière. Un nom de cible, un GIF, un modèle exploratoire ou une référence géocentrique ne valident pas un contrôle positif naturel.



**Vérifications du lot S1.** Le plan `7450b90`, son complément `af83be7` et le checkpoint `9f95309` sont publiés. Une copie propre du commit `16cf48c` reproduit les exercices avec les dépendances préparées. Les 184 tests ciblés passent, dont 58 nouveaux cas entièrement fictifs. Les deux commandes du guide et les deux du chapitre 64 rendent le code 0 ; la formule textuelle des indices est vérifiée séparément. Les trois médias des deux exercices sont identiques par empreinte. Les 196 anciens Python restent exacts ; seul le numéro de version change dans l’ancien `__init__.py`. Le schéma est relu après rendu. Un refus Windows sur les temporaires pytest est conservé ; la reprise emploie une fixture privée de création de dossier, sans modifier les tests publics. Ces contrôles internes ne qualifient ni installation Windows vierge, accessibilité complète, lecteur débutant, horloge ou récupération de mobile réel. Le dossier privé conserve l’exécution locale et ses limites. La revue et l’intégration GitHub sont vérifiées par la PR #42, commit `5c48eb9` ; T1 reste ouvert.


## Reprise du 28 novembre 2026

**État : actif, reprise du lot 29.** Le mainteneur a demandé de remettre le projet en activité.
La pause est levée. Les points d'arrêt des bilans précédents restent conservés comme historique.
R29-C5 livre maintenant `0.17.0-alpha.1` ; les fichiers applicatifs complets sont intégrés après vérification.

Objectif de cette première étape : retrouver un état de travail vérifié avant le prochain essai de fouille.
Un **commit** enregistre un état du projet. Le publier permet de vérifier cet état sur GitHub.
Le plan est committé et publié avant toute correction applicative.

- [x] **R29-01 — Préserver le travail.** Relever les fichiers modifiés et leurs empreintes. Garder le code inachevé dans sa copie actuelle. Préparer la publication dans une copie Git distincte, depuis `main` vérifié.
- [x] **R29-02 — Publier la reprise.** Actualiser AGENTS, README, ROADMAP, CHANGELOG, VERSIONING et le tutoriel illustré. Conserver les anciens bilans datés. Vérifier le commit distant avant la revue parallèle.
- [x] **R29-03 — Relire les trois composants.** Agent moteur : `src/gar/archive_detection.py` et ses tests. Agent pipeline : `src/gar/archive_survey.py`, `src/gar/archive_processing.py` et leurs tests. Agent galerie : `src/gar/archive_gallery.py`, `src/gar/archive_privacy.py`, leurs tests et `examples/make_archive_demo.py`. Première mission en lecture seule : interfaces, limites, états partiels, reprise, traçabilité et confidentialité. Aucun agent ne modifie, committe ou publie de fichier.
- [x] **R29-04 — Vérifier le coordinateur.** Relire l'identification et la CLI. Exécuter les tests fictifs ciblés du lot inachevé dans un nouveau dossier local. Conserver les échecs et les limites ; un test réussi ne confirme pas une identité réelle.
- [x] **R29-05 — Choisir la prochaine action.** Consolider les constats et publier le complément ci-dessous avant son code. La prochaine action est la sécurisation de la provenance des copies, suivie des autres corrections. La réconciliation applicative avec la base publique reste à faire, sans écraser les études ciblées.
- [x] **R29-06 — Préparer le premier lot réel.** Après corrections et vérifications adaptées : choisir une série depuis les manifestes locaux, vérifier les copies et mesurer l'espace disponible. Fixer le budget, les profils et les critères avant l'essai. Le traitement de toute l'archive suit seulement un pilote reproductible et son bilan de couverture.

Critère de fin de la remise en activité : statut public cohérent, travail local préservé, trois revues et vérifications ciblées consignées, prochaine action explicite.
Cette première étape n'ajoute aucun candidat réel et ne reprend pas un traitement interrompu à l'aveugle.
Les seuils et moteurs historiques restent gelés. Aucune nouvelle donnée privée n'est publiée.
La reprise documentaire ne change pas la version applicative et ne crée ni tag ni release.

Le [tutoriel de reprise](docs/TUTORIEL.md#42-reprendre-le-projet-après-une-pause) explique ces étapes avec un schéma et des commandes de lecture.

### Bilan de reprise et corrections à préparer

Le plan **`4bcdce1`** a été publié et son commit distant vérifié avant les trois relectures.
Les **106 tests fictifs ciblés passent en 6,48 s**. Le premier essai a rencontré un refus d'accès au dossier temporaire ; un nouveau dossier a permis le rejeu.
Ce résultat porte sur le code local inachevé. Il n'est pas une validation de toute l'archive ou une livraison de `0.17`.
Les trois revues sont internes. Deux cas simples ont aussi été reproduits en mémoire, sans image réelle : repli par suffixe et passage court.

Complément à publier avant les corrections, dans cet ordre :

- [x] **R29-C1 — Provenance des copies, priorité initiale.** Règle autonome et branchement local vérifié ; aucun rapprochement par suffixe. Les anciens chemins relatifs demandent une correspondance exacte ou une table explicite. Les tests fictifs refusent la mauvaise copie. La reproduction publique de toute l'intégration reste C5, comme précisé ci-dessous.
- [x] **R29-C2 — Mémoire avant chargement.** Capacités déclarées, dimensions, format et budget cumulé vérifiés avant accès aux pixels. Refus et paramètres conservés. Le composant et l'exercice sont publics ; le branchement au pilote est corrigé localement et fourni en patch. Le bilan ci-dessous distingue estimation et pic mémoire réel.
- [x] **R29-C3 — Galerie importée.** Chemins relatifs corrigés par réutilisation du chemin absolu validé. Toutes les empreintes déclarées sont contrôlées avant sortie ; une copie partagée ne masque plus une contradiction. Médias différés explicitement non vérifiés. Composant public et branchement local testé, fourni en patch jusqu'à C5.
- [x] **R29-C4 — Couverture des passages courts.** Diagnostic du domaine temporel publié, cas court conservé manqué et borne exacte testée. `search_complete` est borné aux hypothèses configurées. Profils, candidats et scores inchangés ; guide FR/EN et patch local jusqu'à C5.
- [x] **R29-C5 — Intégration avant pilote.** Reprendre les fichiers applicatifs dans une branche fondée sur le `main` actuel, corriger selon C1–C4, tester la CLI et la reprise. Rejouer les vérifications adaptées, puis reproduire depuis une copie propre. Tenir les versions cohérentes au moment de la livraison ; conserver `0.16.0-alpha.1` jusque-là. Revoir ce bilan avant R29-06.

Ces tâches concernent des règles de provenance, de ressources et de restitution. Elles n'autorisent pas un changement des seuils historiques.
R29-C1 à R29-C5 sont réalisées selon leurs bilans. R29-06 et l’essai local **T1-P** sont réalisés. Le résultat reste partiel ; **T1 complet reste ouvert**. Le diagnostic des refus et les chantiers bilingues suivent leurs plans distincts.
Les données et résultats antérieurs restent conservés.

### Plan détaillé R29-C5 — intégrer avant le pilote

Plan du 2 décembre 2026. Publier et vérifier ce commit avant le code et les nouveaux tests.
Objectif : livrer les commandes expérimentales de fouille avec les protections C1 à C4.
Les copies restent locales. Aucun accès USB, catalogue externe ou traitement réel pour cette intégration.

- [x] **C5-01 — Préserver et isoler.** Sauvegarder les 20 fichiers inachevés et leurs empreintes. Intégrer leurs copies dans une branche issue du `main` vérifié. Conserver les moteurs et résultats historiques.
- [x] **C5-02 — Terminer les commandes.** Exposer `--source-map` et `--maximum-load-mib`. Refuser les clés JSON répétées de la table de provenance. Valider les références locales avant analyse et conserver leur empreinte. Ancrer les nouvelles commandes dans `local/` du dossier courant, avec le registre explicite des racines privées supplémentaires.
- [x] **C5-03 — Borner la lecture des galeries.** Avant la sortie et les pixels, contrôler les en-têtes des médias représentés : image FITS ordinaire 2D et budget par pose. Relire le descripteur avant décodage. Les fiches différées ne lisent ni pixels, ni en-têtes, ni empreintes réelles. Conserver les déclarations et refus explicites.
- [x] **C5-03b — Conserver le caractère fictif.** La revue de l'atelier relève une étiquette fictive seulement ajoutée en mémoire par le raccourci. Avant correction, publier ce complément : conserver la balise `GARSYNTH` des copies dans les métadonnées et distinguer les images toutes déclarées fictives des copies de type non qualifié. Une absence de balise ne prouve pas une observation réelle. Vérifier la galerie après une reprise CLI, sans toucher à la recette ou aux pixels.
- [x] **C5-04 — Relire et commenter en FR/EN.** Trois attributions distinctes : moteur (`archive_detection.py`), pipeline (`archive_survey.py`, `archive_processing.py`), galerie (`archive_gallery.py`, `archive_privacy.py`, exemple). Le coordinateur traite CLI, identification, contrats et intégration. Expliquer unités, choix, limites et invariants avec des commentaires utiles bilingues. Les agents ne changent ni seuils, ni branche, ni version, et ne committent pas. Comparer la structure du code pour les changements documentaires seuls.
- [x] **C5-05 — Définir le contrat et enseigner.** Publier `docs/CONTRAT-FOUILLE-ARCHIVES.md` et sa version anglaise. Expliquer commandes, reprise, budgets, états partiels et limites d'identification. Actualiser le guide de fouille, le tutoriel illustré, README, CHANGELOG et VERSIONING. Garder les preuves historiques C1–C4, en précisant que les fichiers complets sont désormais livrés après C5. Le chantier bilingue global reste suivi séparément.
- [x] **C5-06 — Vérifier sans observations.** Tests fictifs des commandes, refus avant chargement, reprise identique ou incompatible, puis suite adaptée complète. Exécuter la recette synthétique fixée sans retoucher les profils après résultats. Reproduire depuis un commit propre ; vérifier le paquet installé, les licences, liens, versions et absences de données privées nouvelles.
- [x] **C5-07 — Publier et réconcilier.** Cible SemVer `0.17.0-alpha.1`, équivalent Python `0.17.0a1`, nouvelle surface expérimentale additive. Publier les étapes vérifiées, revoir la PR, intégrer puis contrôler `main` distant et local. Préserver les 20 originaux avant synchronisation. Aucun tag ou release automatique. Revoir R29-06 ensuite.

**Complément de reproduction, publié avant correction.** La vérification des empreintes révèle que l'environnement Python partagé chargeait le projet racine pour le raccourci, malgré le dossier courant propre. Les tests pytest utilisent bien le `src` de leur copie, mais cet atelier ne constitue pas encore une reproduction applicative propre. Ajouter au générateur l'amorçage explicite du `src` de sa copie, comme les exercices autonomes précédents. Relancer l'atelier et les commandes avec import local vérifié ; conserver les premiers résultats et leur limite. Ce changement concerne le lancement, pas la recette ou le détecteur.

**Critère de fin.** Une copie propre reproduit les essais fictifs et les commandes publiées.
Chaque entrée refusée ou partielle garde une raison. Une recherche terminée reste limitée aux hypothèses configurées.
Le budget concerne le chargement estimé, pas le pic mémoire total.
Les positions en pixels ne suffisent pas à identifier un objet céleste ; les références hors ligne ne qualifient pas l'horloge.
Ce lot n'ajoute aucun candidat réel et ne garantit pas la récupération de tous les mobiles.

### Plan détaillé R29-06 — préparer un pilote local borné

Plan du 2 décembre 2026, après intégration de C5 par la PR nº 22.
Publier et vérifier ce plan avant tout script de préparation ou nouveau test.
Cette étape prépare les entrées ; elle ne lance pas encore la recherche réelle.

- [x] **P06-01 — Figer le choix.** Retenir les dix-huit copies explicitement représentées dans la quatrième séance du rapport historique local `archive-real-v2`. Enregistrer l'empreinte de ce rapport, les identifiants choisis et leur ordre dans un manifeste privé neuf. Cette sélection bornée ne prétend pas couvrir toute l'archive. Ne pas reprendre l'ancien point de reprise.
- [x] **P06-02 — Établir la provenance.** Retrouver chaque entrée par son manifeste de copies et son indice déjà enregistrés, puis vérifier son chemin local exact et son empreinte. Conserver l'identifiant source déclaré du manifeste, sans rapprochement par suffixe ni ouverture du chemin source. Préparer un inventaire de sélection explicite et des références aux copies existantes ; ne fabriquer aucune empreinte historique indépendante.
- [x] **P06-03 — Mesurer et borner.** Lire seulement les en-têtes des copies choisies. Recalculer séances et fenêtres selon les règles publiées, sans lecture de pixels. Vérifier les capacités natives inchangées et le budget de chargement de 256 Mio. Mesurer l'espace et la mémoire disponibles ; réserver au moins 3 Gio sur la destination. Aucun nouveau fichier sur D: tant que sa réserve est insuffisante. Enregistrer refus et inconnues.
- [x] **P06-04 — Relire à trois.** Agent moteur : vérifier profils figés et domaine annoncé. Agent pipeline : vérifier sélection, empreintes, budget, ordre et absence de lecture source. Agent galerie : relire le guide fictif et les textes de remplacement. Travail en lecture seule sur preuves locales, sans traitement réel, commit ou publication par les agents.
- [x] **P06-05 — Expliquer et publier.** Ajouter un guide de préparation illustré FR/EN et une section du tutoriel dès 10 ans. Utiliser un exemple fictif public ; manifeste, chemins, dates, coordonnées et rapports réels restent ignorés. Actualiser README, ROADMAP et CHANGELOG. Version `0.17.0-alpha.1` conservée : aucune modification de commande, de contrat applicatif ou de seuil.
- [x] **P06-06 — Décider le passage.** Terminer seulement si toutes les copies et fenêtres retenues possèdent une décision explicite, les budgets et limites sont consignés et la revue n'a aucun défaut bloquant. Publier par PR, vérifier `main`, puis planifier séparément T1 avant la recherche réelle. Un refus de préparation reste un résultat ; ne pas élargir le choix pour le cacher.

**Limites.** Copies locales uniquement, sans USB, copie supplémentaire, requête astronomique ou nouvelle publication réelle.
Fichiers du coordinateur : `examples/prepare_archive_pilot.py`, `tests/test_archive_pilot_preparation.py`, `docs/PREPARER-PILOTE-LOCAL.md`, sa version `docs/en/`, un schéma fictif, le tutoriel et les Markdown de statut. L'exemple est une recette expérimentale, sans nouvelle commande `gar` ou API stable. Les trois agents restent en lecture seule.
Politique fixée avant tests : fenêtres de huit poses avec quatre poses de recouvrement ; processeur normal, sans recalage faible ni recherche collective. Garder 3 Gio libres après une provision de sortie de 512 Mio. Demander la mémoire disponible pour le chargement estimé et 1 Gio de réserve supplémentaire ; une mesure indisponible refuse le passage. Ce contrôle préventif ne borne pas la mémoire totale du futur essai. Toute empreinte lit les octets en flux ; aucun pixel n'est décodé dans cette préparation.
Les heures restent déclarées et les mesures célestes non qualifiées. Aucun candidat n'est créé pendant cette préparation.
La mémoire disponible est une photographie du système ; le modèle de chargement ne mesure pas le pic total du futur traitement.
Le quota est vérifié entre étapes ; arrêt au premier point sûr à 75 % restant ou moins.

### Plan T1-P — essai opérationnel du lot local préparé

Plan du 2 décembre 2026. Publier et vérifier avant le nouveau lanceur privé et l'analyse.
R29-06 passe ses contrôles. Le lot local retenu ne représente pas toutes les poses de son groupe dans l'inventaire historique.
Cet essai **T1-P** prépare T1 ; il ne suffit pas à terminer le jalon « séance complète connue ».
Une cible déclarée dans un en-tête ne confirme pas sa récupération par le détecteur.

- [x] **T1P-01 — Revalider.** Conserver sélection et préparation existantes ; vérifier de nouveau leurs empreintes, les copies et les sources applicatives. Mesurer les ressources avant le départ. Aucun nouveau fichier d'observation, accès USB ou requête astronomique.
- [x] **T1P-02 — Figer l'essai.** Nouvelle sortie privée, commande `archive-survey`, profil normal, fenêtre huit, recouvrement courant quatre, budget 256 Mio. Sans recalage faible, recherche collective ou références externes. Conserver chaque état et refus ; ne modifier aucun seuil après résultat. Ne pas reprendre les anciennes grandes analyses.
- [x] **T1P-03 — Surveiller.** Lanceur privé du coordinateur sous `local/` ignoré, sans modifier l'application. Mesurer temps, mémoire du processus et espace disponible. Arrêt préventif après dix minutes, mémoire résidente observée au-delà de 4 Gio, moins de 1 Gio physique disponible ou moins de 3 Gio libres sur la destination. Mesures échantillonnées, sans garantie d'une limite système stricte. Garder les points de reprise et le motif d'un arrêt.
- [x] **T1P-04 — Lire les résultats.** Examiner la couverture par pose et profil, hypothèses bornées, refus et coûts. Produire une galerie privée avec trois médias au maximum et toutes les fiches. Garder tous les candidats non confirmés ; aucun compte de propositions n'est une récupération naturelle ou un taux de fausses alertes. Les coordonnées en pixels seules restent non identifiables.
- [x] **T1P-05 — Relire et expliquer.** Trois agents en lecture seule : moteur pour limites/diagnostics, pipeline pour intégrité/ressources, galerie pour le guide fictif. Le coordinateur garde résultats et images réels privés, publie une explication illustrée FR/EN de la lecture d'un bilan et actualise les MD. Fichiers publics : `docs/LIRE-BILAN-PILOTE.md`, miroir anglais, schéma fictif, TUTORIEL, README, ROADMAP et CHANGELOG. Aucun nouveau code applicatif ou changement SemVer.
- [x] **T1P-06 — Bilan et publication.** Vérifier les empreintes après essai et les nouveaux fichiers publiables, puis intégrer par PR. Décider les suites selon les refus et la couverture ; T1, T2 et la grande fouille restent distincts. Le travail bilingue et la revue du code continuent dans leurs tâches dédiées.

**Critère de fin T1-P.** Exécution terminée ou arrêt explicitement motivé, chaque entrée comptée, coûts et limites conservés, galerie si le rapport le permet, intégrité recontrôlée. Aucun succès de détection ou identité présumé. Les ressources et le quota sont revérifiés entre étapes ; arrêt au premier point sûr à 75 % restant ou moins.

**Complément de mesure, avant correction.** Le premier suivi mémoire observait le petit lanceur Windows du Python virtuel, qui crée un autre processus interpréteur. Sa valeur ne mesure pas la mémoire de l'analyse. Conserver cet essai et ses métriques brutes avec cette limite. Le coordinateur fera déclarer son PID à l'interpréteur avant le calcul, ouvrira le suivi sur ce PID puis autorisera le départ. Rejouer les mêmes entrées et paramètres dans une sortie neuve ; vérifier l'équivalence des résultats. Aucune correction applicative ou adaptation de seuil.

### Plan R29-D2 — garder les profils désactivés explicitement non demandés

Plan du 2 décembre 2026. Publier et vérifier avant les nouveaux tests et le correctif.
Défaut : sans `--shift-stack`, les refus précoces de temps ou de recalage étiquettent encore ce profil `unavailable`.
Résultat attendu : `not_requested` dans ces branches ; une activation explicite conserve le refus `unavailable` et sa raison.

- [x] **RD2-01 — Préserver.** Coordinateur : sauvegarde/empreintes des 35 sources, des rapports T1-P et D1, et de la version de départ `647d9e9`. Aucun rapport existant réécrit. Copies locales seulement, aucun USB, pixel réel, catalogue ou nouveau candidat.
- [x] **RD2-02 — Vérifier le défaut avant correction.** Agent vérification : nouveau `tests/test_archive_profile_status.py`, cas fictifs sans temps, moins de trois poses, refus/erreur de recalage, activé/désactivé et parcours normal. Les nouveaux cas attendus doivent échouer sur la version de départ. Conserver états des autres profils, candidats, modèles et code de fenêtre. Pas de modification des anciens tests pour accepter une régression.
- [x] **RD2-03 — Corriger seulement la restitution.** Agent moteur : `src/gar/archive_processing.py` exclusivement. Limiter le changement aux diagnostics de profils dans les deux sorties précoces ; `shift_stack` non activé devient `not_requested`, avec la même raison que le parcours normal. L’activation explicite conserve les erreurs. Commentaires FR/EN utiles. Aucune formule, détection, association, seuil, modèle, masque, interpolation ou critère modifié. Attendre les preuves rouges avant de coder.
- [x] **RD2-04 — Expliquer sans observation.** Agent pédagogie : `docs/PROFILS-NON-DEMANDES.md`, miroir anglais et `docs/images/schema-profils-demandes.svg`. Distinguer non demandé, indisponible, partiel et terminé. Exemple fictif sans FITS, commandes exactes, résultats et erreurs, illustration bilingue décrite sans image. Coordonner le contrat avec les deux autres agents.
- [x] **RD2-05 — Intégrer et vérifier.** Coordinateur : comparaison avant/après sur cas fictifs en ne retirant que le diagnostic shift_stack attendu ; tests ciblés puis suite complète stabilisée. Reproduction propre du code et de l’exercice. Adapter contrat/guide de fouille FR/EN, tutoriel chapitre 54, notices courantes README/INSTALL/GOVERNANCE FR/EN et Markdown concernés. Les preuves et inventaires datés restent inchangés.
- [x] **RD2-06 — Versionner et publier.** Nouvelle préversion compatible `0.17.0-alpha.3` / `0.17.0a3`, valeurs canoniques et CHANGELOG/VERSIONING FR/EN cohérents. Sources modifiées : anciennes signatures et diagnostics D1 historiques peuvent refuser la correspondance ; conserver le code exact de leurs essais, ne pas changer les empreintes. Publier les étapes, revue/PR, intégration et vérification GitHub/distant/local. Aucun tag/release automatique. Vérifier le quota au point sûr.

Critère de fin : rouge avant correctif, vert après ; seul le diagnostic désactivé change dans les comparaisons, anciennes preuves intactes et guide reproduit. Aucun succès de recherche supplémentaire annoncé.

### Bilan R29-D2 — profil désactivé restitué comme non demandé

Plan préalable `1535efb`, correction publiée au commit `6e47b4c`.
Avant correction : **14 échecs attendus et 29 réussites**. Après : les **43 mêmes tests passent**, fichier de tests identique.
Le changement ajoute seulement deux blocs de restitution et leurs commentaires FR/EN. Après retrait exact de ces blocs, toutes les autres instructions Python du processeur sont identiques.
Vingt-huit comparaisons fictives avant/après conservent tous les champs hors du seul diagnostic désactivé attendu ; les profils explicitement activés gardent leurs erreurs.

Suite complète stabilisée : **1 213 tests réussis en 358,55 s**, avec quatre avertissements de FITS fictifs volontairement tronqués.
Reproduction depuis la copie propre `6e47b4c` : **152 tests ciblés réussis en 5,60 s**, quatre blocs exacts FR/EN du guide exécutés et schéma fictif rendu/inspecté.
Les deux appels inventés restent partiels avec zéro candidat ; le profil désactivé est non demandé et le profil activé conserve son refus temporel.
Les dépendances étaient déjà préparées localement ; aucun téléchargement scientifique ou essai réel n’est rejoué.

Paquet `0.17.0a3` construit et installé hors ligne : version/métadonnées concordantes, états activé/désactivé vérifiés. Ses 35 sources sont identiques à la copie propre et au code testé.
Les 21 blocs des six pages d’entrée restent identiques entre leurs langues ; 30 cibles des nouveaux guides/contrats sont présentes.
Les seuls changements runtime sont la version et les deux blocs du processeur. Les quatre moteurs gelés et les autres sources restent exacts ; anciens rapports T1-P/D1 préservés.
Guides, contrats, notices courantes FR/EN, CHANGELOG, VERSIONING et tutoriel chapitre54 actualisés ; preuves et inventaires historiques conservés.

Trois attributions et revue croisée internes ; aucune validation indépendante, sensibilité réelle ou compréhension enfant revendiquée.
Aucun accès USB, pixel réel, nouvelle requête astronomique, recalage réel ou candidat. La correction clarifie la couverture ; elle n’améliore pas le détecteur.
Version publique `0.17.0-alpha.3`, Python `0.17.0a3`. Les signatures changent ; préserver les anciens commits/rapports pour leurs reprises et diagnostics historiques.
Intégration par la PR nº 29 ; GitHub, référence distante et copies locales concordent à `db874af`. Installation modifiable actualisée hors ligne en `0.17.0a3`, métadonnées cohérentes. Aucun tag ou release automatique.

### Plan R29-D1 — diagnostiquer les refus conservés, sans nouveau recalage

Plan du 2 décembre 2026. Publier et vérifier avant les nouveaux scripts, tests et diagnostics.
But : expliquer quels contrôles gelés refusent les modèles déjà conservés par T1-P, sans chercher un autre modèle ou candidat.
Les preuves du rejeu T1-P sont les seules entrées réelles ; les rapports diagnostiques réels restent privés.

- [x] **RD1-01 — Préserver et borner.** Coordinateur : empreintes des rapports survey et résultats de fenêtres T1-P ; lecture des seuls chemins explicitement liés sous `local/`. Aucune lecture FITS, copie USB, nouvelle mesure, ajustement, injection ou requête astronomique. Conserver les sources et résultats historiques intacts.
- [x] **RD1-02 — Expliquer les portes.** Agent moteur : nouveau `examples/diagnose_archive_registration.py`. Lecture des seuls rapports JSON, contrôles de forme et cohérence, critères figés identifiés par source/valeurs. Détailler chaque modèle, référence séparée, ajustement/contrôle et portes numériques : satisfaites, échouées ou inconnues. Distinguer résultat scientifique insuffisant, preuve absente et incohérence logicielle ; ne pas inventer de cause physique. Comparer décision restituée et booléens stockés sans les corriger. Pas de chargement pixels ou appel des solveurs/détecteurs. Commentaires/docstrings utiles FR/EN, avis GPL et titulaire.
- [x] **RD1-03 — Vérifier indépendamment en interne.** Agent vérification : nouveau `tests/test_archive_registration_diagnostic.py`, jeux entièrement fictifs. Frontières des six critères, valeurs absentes/non finies, référence, booléens contradictoires et entrée corrompue ; aucun appel scientifique ou entrée réelle dans les tests. Relire le helper et la portée ; ne pas modifier d’autre fichier. Cette revue interne ne vaut pas qualification scientifique.
- [x] **RD1-04 — Enseigner avec des exemples inventés.** Agent pédagogie : `docs/DIAGNOSTIC-RECALAGE-ARCHIVES.md`, miroir anglais et `docs/images/schema-portes-recalage.svg`. Définir étoile de contrôle, cellule, quadrant, résidu et refus dès 10 ans ; petit rapport fictif reproductible sans FITS, commandes exactes, résultats/erreurs, description sans image. Aucune valeur d’observation nouvelle publiée.
- [x] **RD1-05 — Exécuter et contrôler.** Coordinateur : contrat des entrées finalisé avant exécution, lecture locale des rapports T1-P conservés, nouveau bilan privé et empreintes avant/après. Expliquer la couverture par fenêtre, garder causes inconnues et contradictions. Vérifier tests ciblés, absence de modification applicative et exercice fictif depuis commit propre. Chapitre 53 du tutoriel, MD, README FR/EN, CHANGELOG et ROADMAP concernés. Pas de grande fouille ni de prétention de récupération naturelle.
- [x] **RD1-06 — Publier le diagnostic de méthode.** Plan/étapes committés et publiés, revue et PR, intégration puis contrôle distant/local. Résultats réels détaillés privés ; seule méthode et illustrations fictives publiques. Version applicative `0.17.0-alpha.2` conservée : recette expérimentale sans modification de la surface `gar`, des moteurs ou seuils. Aucun tag/release. R29-D2 reste séparé ; vérifier le quota au point sûr.

Critère de fin : chaque modèle conservé reçoit des portes explicites ou une raison d’impossibilité, sans modifier son verdict ; une divergence reste visible. Reproduction fictive propre et anciens rapports préservés.

### Bilan R29-D1 — portes numériques expliquées, causes physiques ouvertes

Plan préalable publié `1517308`. Recette et reproduction au commit propre `13260e5`.
Le diagnostic lit seulement le survey et les JSON de fenêtres explicitement liés. Il restitue six portes, références, inconnues, valeurs mal formées et contradictions sans modifier les verdicts.
Les empreintes historiques de registration et du processeur sont rapprochées des sources relues ; absence ou divergence reste visible.
La référence doit être cohérente avec sa place dans la fenêtre. Elle ne vaut pas six contrôles mesurés.

**109 tests fictifs réussis depuis la copie propre en 4,99 s**, dont 91 nouveaux cas du diagnostic, 14 du processeur existant et quatre copies de lecture bilingues.
Frontières, unités, absences/non-finis, doublons JSON, contradictions, fenêtres distinctes, confinement avant ouverture, sources historiques et sentinelles sans FITS/solveur/réseau vérifiés.
Les premières erreurs de montage du répertoire temporaire Windows sont conservées ; les nouveaux dossiers autorisés permettent la vérification complète.
Aucune source applicative, valeur de seuil, ancienne recette ou version modifiée ; `0.17.0-alpha.2` conservée.

Les quatre blocs PowerShell FR/EN identiques du guide sont exécutés depuis la copie propre, avec un nouvel interpréteur et les dépendances locales déjà préparées.
L’exemple inventé donne code 0, référence séparée, refus pour cinq cellules et passage strict pour six. Le zéro indique une relecture complète, sans transformer le refus en réussite.
Les 16 cibles de liens des guides sont présentes. Schéma fictif rendu et inspecté, textes de remplacement/descriptions intégrés ; aucune capture fabriquée ou validation enfant annoncée.

Le diagnostic réel reste privé. Sa reproduction depuis la copie propre est identique octet par octet et concorde avec la relecture séparée des portes.
Les anciens rapports et sources surveillés restent identiques ; aucune tentative de lecture FITS/support ou connexion n’est signalée par les gardes Python additionnelles.
Les refus numériques expliquent la couverture partielle du pilote ; ni cause physique unique ni absence d’objet n’est établie. Aucun candidat nouveau ou récupération naturelle.
Le chapitre 53 et les guides exposent seulement la méthode et des exemples inventés. Les nombres, identifiants et détails réels restent locaux.
Intégration par la PR nº 28 ; GitHub, référence distante et copies locales concordent à `647d9e9`. R29-D2 reste la prochaine correction de restitution séparée.

### Bilan T1-P — essai limité, couverture partielle

Plans `e2b0b80` et `8350db5` publiés avant le lanceur et sa correction de mesure.
Le nouvel essai utilise seulement les copies préparées, avec le processeur normal et les paramètres figés.
Le parcours se termine avec le code `2` : chargements acceptés, mais recalage refusé pour les profils ponctuel et diffus.
La recherche de traînées termine dans son domaine limité. Aucune récupération naturelle n'est validée.
La galerie privée conserve ce bilan sans inventer de candidat, planche ou GIF.
La recherche collective est désactivée, **non évaluée** ; sa mention indisponible dans certaines branches de refus reste une ambiguïté de présentation.
Les nombres, images, dates, coordonnées, identifiants et rapports d'observation restent dans les preuves privées.

Le premier suivi mémoire mesurait le lanceur Windows, pas l'interpréteur de calcul ; cette valeur n'est pas retenue comme pic applicatif.
Le rejeu dans une nouvelle sortie attend le PID de l'interpréteur puis l'accord du moniteur avant le calcul.
Les bilans et listes de candidats reproduisent exactement le premier essai. Les empreintes d'entrée et sources sont recontrôlées.
Les métriques corrigées, la méthode et les limites d'échantillonnage restent conservées localement.
Les gardes Python sont des contrôles additionnels ; le confinement applicatif reste nécessaire, sans promesse de pare-feu système exhaustif.
Aucun arrêt de ressource n'est nécessaire lors du rejeu ; aucun USB ou catalogue externe n'est utilisé.

Trois revues internes : portée moteur, intégrité/mesure et pédagogie.
La revue pédagogique corrige un exemple incompatible avec le minimum de trois poses : il comporte maintenant deux séances fictives de trois poses.
Le registre fictif compte huit entrées : trois analysées, trois partielles, une indisponible, une hors domaine.
Les trois blocs PowerShell FR/EN sont identiques ; les deux blocs fictifs sont exécutés dans un dossier neuf et donnent les valeurs attendues.
Le schéma est inspecté, les liens contrôlés et les sources applicatives restent inchangées.
Version `0.17.0-alpha.1` conservée ; aucune modification de seuil ou code applicatif, aucun tag ou release.

**Suite.** T1 n'est pas terminé : ni séance source complète couverte, ni déplacement naturel récupéré et validé.
- [x] **R29-D1 — Expliquer les refus de recalage.** Préparer un diagnostic limité sur les copies et preuves existantes, avec les critères figés ; distinguer défaut logiciel, manque de contrôles et données insuffisantes. Publier un plan avant ce travail.
- [x] **R29-D2 — Clarifier les profils désactivés.** Préparer un correctif de restitution distinct pour ne pas présenter un profil non demandé comme une recherche essayée. Préserver les anciens rapports ; aucun changement de calcul implicite.
Les inventaires BI-01 et RC-BI-01 peuvent avancer sans nouvelle analyse réelle, pour organiser traduction et revue du code demandées par le mainteneur.

### Bilan R29-06

Plans `ede2a48`, `167c180` et `b5ac3fa` publiés avant la recette et les nouveaux tests.
La sélection privée est figée depuis le rapport local préexistant. Les copies restent à leur place.
Les contrôles de provenance, empreintes, en-têtes, fenêtres et ressources passent pour le lot retenu.
Les détails d'observation, chemins, mesures de ressources et rapports réels restent privés.
Le contrôle réel interdit le réseau, les sondages des chemins sources et tout décodage de pixels.
Aucun détecteur n'est appelé. La préparation n'est pas une validation scientifique.

Les trois revues internes couvrent moteur, pipeline et pédagogie.
La revue pipeline relève deux cas pouvant perdre le bilan ; leurs tests échouent avant correction puis réussissent.
Les erreurs d'en-tête et les copies devenues illisibles gardent désormais une décision explicite.
Le premier montage de test avait omis le dossier parent temporaire ; le rejeu après sa création passe.
Les **297 tests fictifs de fouille et préparation passent en 10,82 s**, avec quatre avertissements attendus d'en-têtes incomplets.
Depuis le commit propre **`2b76130`**, les **14 tests de préparation passent en 3,28 s**.
Ces ensembles se recouvrent et ne sont pas des validations indépendantes.
La recette propre prépare aussi vingt copies fictives déjà locales, sans erreur et avec le code `0`.

Le schéma distingue les dix-huit poses fictives illustrées et les vingt poses de l'atelier.
Le dernier recouvrement de six poses dans l'exemple de dix-huit suit la fermeture historique des fenêtres.
Les cinq blocs PowerShell FR/EN sont identiques ; liens, licences, versions et absence de modification applicative sont vérifiés.
La version reste `0.17.0-alpha.1` : recette expérimentale, sans nouvelle commande `gar` ni contrat public modifié.
Prochaine étape : publier un plan **T1** avant l'essai de cette sélection, avec résultats et nouveaux médias réels privés.
La grande archive, l'identification et la mesure de sensibilité réelle restent des étapes distinctes.

### Bilan R29-C5

Plans `7493db3`, `32ea4fd` et `667fff5` publiés et vérifiés avant leurs corrections respectives.
Les vingt fichiers inachevés sont sauvegardés avec leurs empreintes ; aucun moteur ou résultat historique n'est remplacé.
Les trois agents relisent et commentent des fichiers distincts. Le coordinateur intègre commandes, contrôles et documentation.
La comparaison de structure confirme l'absence de changement exécutable dans le moteur, le traitement et la règle de racine commentés seulement.
Le générateur conserve sa recette ; son seul changement exécutable supplémentaire impose les sources de sa copie.

Douze nouveaux tests échouent avant les corrections des commandes et de la galerie.
Trois autres reproduisent la perte du caractère fictif, puis réussissent avec la balise conservée.
La revue relève aussi le JSON `null`, désormais refusé pour une table fournie.
Une vérification initiale de 1 015 tests passe, puis les contrôles ciblés accompagnent les corrections supplémentaires.
Depuis le commit propre **`501c965`**, les **1 020 tests** passent en **351,21 s**, avec les dépendances facultatives déjà locales.
Les quatre avertissements concernent des en-têtes fictifs volontairement incomplets, sans grande allocation.

Le premier atelier dit propre utilisait encore le code racine via l'environnement partagé ; sa portée est corrigée et conservée.
Un test place volontairement un mauvais paquet sur le chemin de chargement : échec avant correction, réussite après.
Depuis le commit propre **`a11b0fa`**, les **15 tests de commande** passent en **2,21 s** ; ils recouvrent des tests précédents.
L'atelier relancé en mode isolé vérifie les empreintes de toutes les sources réellement importées.
Ses deux jeux de vingt poses donnent **378** et **279** propositions, avec trois médias sélectionnés par jeu.
Les empreintes des FITS fictifs, positions natives proposées, vitesses, scores examinés et bilans reproduisent les premiers résultats.
Les identifiants peuvent différer entre dossiers car ils conservent la provenance ; la comparaison emploie l'ordre des poses.
La reprise CLI utilise les sources de la copie propre, rend le code `0` et conserve l'étiquette fictive dans la nouvelle galerie.

Le paquet construit depuis le commit propre est installé dans un dossier privé isolé.
Sur une entrée fictive hors domaine, recherche et reprise rendent `2` avec la raison conservée ; galerie textuelle rend `0`.
Le réseau est interdit pendant ce contrôle. L'aide et la version `0.17.0a1` correspondent au paquet installé.
Les liens locaux, commandes FR/EN, avis GPL, schéma et trois valeurs de version sont vérifiés.
Le contrat et l'atelier existent intégralement dans les deux langues ; le tutoriel ajoute une étape illustrée et son accompagnement anglais.
La traduction globale et la revue des anciens modules restent ouvertes dans BI et RC-BI.

La livraison additive est **`0.17.0-alpha.1`**. Aucun tag ou release automatique.
Les tests restent fictifs ; aucun nouveau candidat réel, qualification d'horloge ou taux de récupération réel n'est annoncé.
Prochaine étape : R29-06, sélection et budget d'un pilote depuis les manifestes locaux, avant un nouvel essai réel.

### Plan détaillé R29-C1 — provenance des copies

Mandat du 28 novembre 2026 : corriger C1, sur copies locales seulement et sans accès USB.
Le plan est committé, publié et vérifié avant tout code ou test nouveau.
Objectif : ne jamais compter la copie d'une autre observation après un rapprochement par fin de chemin.

- [x] **C1-01 — Préserver.** Garder les empreintes des 20 fichiers du lot inachevé. Isoler la publication dans une branche depuis `main` vérifié. Les changements attendus dans le travail local concernent seulement `archive_survey.py` et ses tests.
- [x] **C1-02 — Définir la règle.** Ajouter `src/gar/archive_provenance.py`, sans lecture de fichier ni réseau. Un identifiant complet connu impose une correspondance exacte. Un ancien chemin relatif exige soit un identifiant relatif exactement identique, soit une table explicite reliant ce chemin à un identifiant du manifeste des copies. Aucun repli par suffixe. Une table ne peut pas remplacer un identifiant complet déjà connu.
- [x] **C1-03 — Prouver le refus.** Ajouter `tests/test_archive_provenance.py` : deux archives et un même nom de pose, aucune empreinte historique, octets identiques dans deux origines, chemin relatif sans table, table contradictoire ou absente du manifeste, entrée invalide, cas exact accepté et convention Windows documentée. Vérifier les tests de non-régression sur l'ancienne règle avant la correction intégrée.
- [x] **C1-04 — Intégrer localement.** Relier `_find_copies` et `_prepare_records` à la règle commune. Accepter une table explicite par l'argument interne `source_map`. Garder motif, méthode et identifiant retenu dans le bilan privé. Inclure la table dans la signature de reprise ; une table changée refuse une ancienne reprise. Conserver les contrôles d'empreinte et l'état de chaque entrée refusée ou indisponible.
- [x] **C1-05 — Rendre la correction reviewable.** Publier la règle autonome, ses tests et un exemple fictif exécutable. Le moteur général reste inachevé jusqu'à C5. Fournir un patch d'intégration avec empreintes de départ et d'arrivée pour les deux fichiers locaux ; ces fichiers ne sont pas encore présents dans `main`. Le patch n'est pas une commande de traitement d'images.
- [x] **C1-06 — Documenter.** Ajouter un schéma fictif et un tutoriel dès 10 ans : provenance, copie, nom ambigu, résultat attendu, erreurs et limites. Actualiser README, CHANGELOG, VERSIONING, TUTORIEL et le guide local de fouille si nécessaire. Un exemple public doit fonctionner depuis une copie propre.
- [x] **C1-07 — Vérifier et publier.** Tests de provenance et d'intégration fictifs, non-régression du lot local, puis vérifications publiques adaptées depuis une copie propre. Contrôler le patch, les anciens fichiers, les licences, les liens et les données publiées. Revoir et intégrer par PR, vérifier `main` distant et local.

**SemVer.** La version publique reste `0.16.0-alpha.1` (`0.16.0a1`).
La règle publiée est un composant interne préparatoire : aucune commande ni contrat public `gar` existant ne change.
Le lot local conserve sa cible `0.17.0-alpha.1`, encore non livrée ; C5 portera la nouvelle livraison cohérente.
Aucun tag ou release n'est créé pour ce correctif préparatoire. Aucun moteur, seuil ou résultat historique n'est changé.

**Critère de fin.** Les tests refusent la mauvaise provenance et acceptent les correspondances déclarées sans ambiguïté.
La règle commune et son exemple sont reproductibles publiquement ; son branchement local est vérifié et fourni comme patch.
C2 à C5 et le prochain essai réel restent distincts. Aucune observation ou archive réelle n'est analysée pour C1.

### Bilan R29-C1

Plan **`8b166e8`** committé, publié et contrôlé avant les nouveaux tests et le code.
Trois tests fictifs échouent d'abord avec l'ancienne règle, puis réussissent après correction.
La revue interne relève aussi un chemin structuré pouvant remplacer sa racine ; quatre tests supplémentaires couvrent son refus.
Le composant conserve un index préparé une fois par lot, au lieu de reparcourir tous les identifiants pour chaque ligne.

Les **146 tests fictifs du lot local passent en 5,85 s** ; ils comprennent 26 tests du composant public.
Les 26 tests publics passent aussi séparément dans la copie isolée ; l'exemple fonctionne avec Python en mode isolé.
Un premier essai public avait omis de créer le dossier parent temporaire : 25 tests passaient et un montage de test échouait.
Le rejeu après création de ce dossier passe entièrement, sans modifier le composant.

Le patch est appliqué à des copies des deux fichiers de départ, dont les empreintes originales sont vérifiées.
Les deux textes d'arrivée possèdent les empreintes canoniques attendues. Les fins de ligne du patch sont fixées à LF dans Git.
Ce contrôle local n'est pas une reproduction publique de l'intégration : les fichiers complets de départ attendent C5.
Le guide de fouille local signale l'effet sur les anciens inventaires relatifs et la CLI encore à intégrer.
Reproduction publique depuis le commit propre **`f2660a8`** : les 26 tests passent en 0,10 s.
L'exemple isolé rend le code 0 et les trois décisions attendues, sans installation du pilote ou observation.
Les contrôles couvrent le SVG, les liens locaux, les avis GPL, les versions et les empreintes du patch.
Parmi les 20 fichiers du travail inachevé, 17 sont intacts ; seuls le branchement, ses tests et le guide local changent.
Les autres changements publics après cette reproduction concernent les Markdown et le réglage des fins de ligne du patch.
La règle, l'exemple et leurs tests restent ceux du commit reproduit. Aucun tag, release ou qualification scientifique nouvelle.

### Plan détaillé R29-C2 — contrôler avant de charger

Mandat du 28 novembre 2026 : suivre la reprise, copies locales seulement et sans accès USB.
Le plan est committé et publié avant les nouveaux tests et le code.
Objectif : refuser une fenêtre trop longue, une géométrie incompatible ou un budget de chargement dépassé avant l'accès aux pixels.

- [x] **C2-01 — Préserver.** Enregistrer les empreintes du travail inachevé et les quatre fichiers complets de départ : `archive_survey.py`, `archive_processing.py` et leurs deux fichiers de tests. Publier depuis une copie Git isolée. Les autres composants, seuils et résultats restent intacts.
- [x] **C2-02 — Définir un contrôle autonome.** Ajouter `src/gar/archive_load_budget.py`, avec la seule bibliothèque standard, et `tests/test_archive_load_budget.py`. Entrées : nombre de poses, dimensions, format de stockage et capacités déclarées du processeur. Refuser les valeurs invalides. Le calcul ne lit aucun FITS et n'alloue aucun tableau d'image.
- [x] **C2-03 — Fixer les limites avant les essais.** Garder les capacités existantes du processeur : huit poses et 20 000 000 pixels natifs par pose ; géométrie paire d'au moins 64 pixels par côté pour les traitements natifs. Un processeur de test peut déclarer ses propres besoins de géométrie, jamais relever silencieusement les limites du processeur natif. Budget de chargement par défaut : **256 Mio**. Estimer huit octets décodés par pixel pour les entrées conservées, une copie transitoire de la plus grande pose et une réserve de **16 Mio**. Conserver estimation, budget et motif dans le bilan. Ce modèle ne borne pas toute la mémoire du processus, les bibliothèques ou le système.
- [x] **C2-04 — Prouver l'ordre.** Ajouter des tests fictifs qui échouent avec l'ancien code : neuf poses avec le processeur natif, dimensions invalides, pixels trop nombreux, budget cumulé dépassé. Utiliser des métadonnées et des sentinelles qui interdisent l'accès aux données ; ne pas créer de grande image ni épuiser la mémoire. Tester limites exactes, mise à l'échelle FITS et tailles de pixels courantes.
- [x] **C2-05 — Intégrer localement.** Lire et revalider tous les en-têtes d'une fenêtre avant la première lecture de pixels. Refuser les stockages compressés ou non pris en charge avant leur décodage. Lier les capacités aux quatre fonctions natives de traitement. Vérifier la configuration avant les lectures, déplacer la validation de géométrie avant conversion flottante et conserver un refus explicite par fenêtre lorsque nécessaire. Inclure le budget et les capacités dans la signature de reprise.
- [x] **C2-06 — Publier un exercice reproductible.** Ajouter `examples/check_archive_load_budget.py`, un schéma fictif et un guide illustré dès 10 ans. Définir octet, pixel, fenêtre, estimation et Mio avant emploi ; donner commandes, résultats, erreurs et limites. Suivre `docs/REDACTION-ACCESSIBLE.md` sans annoncer conformité complète ou compréhension enfant vérifiée. Actualiser README, TUTORIEL, CHANGELOG, VERSIONING et le guide local de fouille.
- [x] **C2-07 — Vérifier et publier.** Tests du composant, intégration fictive et non-régression locale, puis reproduction du composant depuis commit propre. Fournir un patch et les empreintes des quatre fichiers locaux. Vérifier le patch sur des copies des fichiers de départ, les licences, les liens, les versions et l'intégrité des autres travaux. Revue interne puis PR et contrôle de `main` distant/local.

**Livraison et SemVer.** Même séparation que C1 : composant interne, tests, exemple et documentation publics ; branchement au pilote inachevé vérifié localement et fourni en patch.
Les fichiers complets du pilote ne sont pas encore publiés : sa reproduction publique complète reste C5.
La version publique reste `0.16.0-alpha.1` / `0.16.0a1`, sans changement d'une commande ou d'un contrat déjà livré.
La cible locale `0.17.0-alpha.1` reste non livrée. Aucun tag, release, nouvelle analyse réelle ou requête astronomique.

**Critère de fin.** Les tests prouvent le refus avant accès aux pixels, sans grande allocation.
Les décisions sont traçables ; une estimation ne devient pas une mesure du pic mémoire ou une garantie contre tout manque de mémoire.
R29-C3 à C5 et le prochain essai réel restent distincts.

### Bilan R29-C2

Plan **`0222ad1`** publié et commit distant contrôlé avant les tests et le code.
Trois tests de non-régression échouent sur l'ancien code : neuf poses natives, grand en-tête et géométrie impaire atteignaient le chargeur.
Après correction, les refus précèdent les tableaux de pixels. Le budget et les capacités entrent dans la signature de reprise.
Les limites natives de huit poses, 20 000 000 pixels et les seuils historiques restent inchangés.

La revue interne relève le cas des groupes aléatoires FITS, dont le stockage diffère d'une image ordinaire.
Un test sur un en-tête de 2 880 octets interdit l'accès à ses données ; le format est refusé.
Aucune grande image ou expérience d'épuisement de mémoire n'est créée.
Les trois avertissements de fichiers tronqués concernent uniquement les en-têtes fictifs incomplets préparés pour les tests négatifs.

Les **204 tests fictifs locaux passent en 6,20 s**, dont 41 tests du composant C2.
Les composants publics C1 et C2 passent aussi ensemble : **67 tests en 0,18 s** dans la copie isolée.
Ces ensembles se recouvrent ; leurs effectifs ne s'additionnent pas comme des validations indépendantes.
La règle n'annonce ni pic mémoire mesuré ni garantie contre tout manque de mémoire.

Le patch de quatre fichiers est appliqué à leurs copies de départ ; les quatre textes finaux ont les empreintes canoniques attendues.
Les deux états de départ concernés par C1 prolongent bien son patch précédent.
Quinze des vingt fichiers du travail inachevé restent intacts ; seuls les quatre fichiers C2 et le guide local changent.
Le schéma, les alternatives textuelles, les liens locaux, les avis GPL et les trois valeurs de version publique sont contrôlés.
La reproduction publique complète du branchement reste C5 ; les fichiers complets de départ sont encore locaux.
Reproduction publique depuis le commit propre **`b5a1ba0`** : les 67 tests C1/C2 passent en 0,18 s.
L'exemple C2 fonctionne en mode Python isolé et termine avec le code 0.
Ses quatre décisions attendues sont reproduites, avec 166 076 416 octets estimés pour le cas accepté et 304 777 216 pour le refus cumulé.
Les cas refusés avant estimation gardent une valeur inconnue, jamais une quantité nulle déduite.
Le patch reste identique dans cette copie propre ; les derniers changements après reproduction concernent seulement les Markdown.
Aucun tag, release, nouvelle donnée réelle ou qualification scientifique n'est annoncé.

### Plan détaillé R29-C3 — cohérence des entrées de galerie

Mission autonome du 2 décembre 2026, avec contrôle du quota entre les étapes et arrêt à 75 % restant ou moins au premier point sûr.
Le plan est committé, publié et son commit distant vérifié avant les tests et le code.
Les copies restent locales ; aucun accès USB, catalogue ou analyse réelle.

- [x] **C3-01 — Préserver.** Garder les empreintes du travail inachevé et les deux fichiers de départ : `archive_gallery.py` et `test_archive_gallery.py`. Préparer la publication dans une copie Git isolée.
- [x] **C3-02 — Prouver les défauts.** Tests fictifs rouges avant correction : un chemin relatif accepté doit produire une fiche valide ; deux identifiants visant le même fichier avec des empreintes contradictoires doivent être refusés avant création de la sortie. Tester aussi le cas sans médias, sans lecture de pixels ou d'empreinte réelle.
- [x] **C3-03 — Corriger.** Réutiliser le chemin absolu déjà validé pour les liens des fiches. Contrôler toutes les empreintes déclarées, même si le fichier a déjà été vérifié. Ajouter un registre interne autonome `archive_gallery_integrity.py` qui contrôle forme et cohérence des déclarations sans lire de fichier. Conserver le confinement et la convention actuelle des chemins relatifs depuis le dossier courant.
- [x] **C3-04 — Préserver la portée.** Les fiches différées ne lisent toujours pas leurs pixels ni leur empreinte réelle. Leur déclaration est contrôlée, mais leur contenu n'est pas annoncé comme vérifié. Même fichier et même empreinte peuvent être partagés ; des déclarations différentes ne peuvent pas être cachées par le cache.
- [x] **C3-05 — Expliquer et publier.** Exemple public entièrement fictif, tests autonomes, guide illustré dès 10 ans selon les normes de rédaction du projet. Fournir patch et empreintes des deux fichiers locaux, comme C1/C2 ; la reproduction publique complète de leur branchement reste C5. Actualiser les Markdown concernés.
- [x] **C3-06 — Vérifier.** Tests du composant, intégration fictive et non-régression du lot local ; reproduction depuis commit propre, contrôle du patch, des liens, des licences et des autres fichiers. Revue interne, PR, intégration et comparaison de `main` distant/local. Contrôler à nouveau le quota avant de commencer C4.

La version publique reste `0.16.0-alpha.1` / `0.16.0a1` : composant interne préparatoire, aucune commande ou contrat déjà livré changé.
Le lot local `0.17` reste non livré jusqu'à C5. Aucun seuil, moteur ou résultat historique modifié, tag ou release.
Critère de fin : les deux défauts sont reproduits puis corrigés, les déclarations contradictoires sont refusées avant sortie et les médias différés restent explicitement non vérifiés.

### Bilan R29-C3

Plan **`69b1ef9`** publié et vérifié avant les nouveaux tests et le code.
Trois tests rouges montrent l'échec d'un chemin relatif et les contradictions ignorées avec ou sans médias.
Après correction, les **225 tests fictifs locaux passent en 7,53 s**, dont 15 tests du registre autonome.
Les trois avertissements de fichiers tronqués viennent des en-têtes fictifs négatifs de C2, conservés.
La revue interne ne relève aucun défaut supplémentaire dans le périmètre C3 ; elle ne constitue pas une validation indépendante.
Les déclarations de toutes les copies référencées sont cohérentes avant création de la sortie ; seuls les contenus représentés sont vérifiés.
Les liens des fiches utilisent le chemin absolu déjà confiné, avec la même convention du dossier courant pour les entrées relatives.
Le patch de deux fichiers est appliqué aux copies préservées de départ ; ses textes d'arrivée sont contrôlés par empreinte.
Reproduction depuis le commit propre **`3157665`** : **82 tests publics C1/C2/C3 réussis en 0,25 s**, exemple isolé au code 0 et aux valeurs attendues.
Les effectifs local/public se recouvrent ; ils ne s'additionnent pas en validations indépendantes.
Les 17 autres fichiers du travail inachevé restent intacts ; seuls la galerie, ses tests et le guide local changent.
Le schéma, les liens locaux, les licences et les versions sont contrôlés. Les derniers changements après reproduction concernent seulement les Markdown.

### Plan détaillé R29-C4 — rendre visibles les limites temporelles

Étape autonome du 2 décembre 2026. Plan committé, publié et vérifié avant tests et code.
Le quota est contrôlé entre les étapes ; arrêt au premier point sûr à 75 % restant ou un peu moins.

- [x] **C4-01 — Préserver.** Conserver les empreintes et les fichiers de départ `archive_detection.py` et `test_archive_detection.py`. Garder les profils, seuils, modèles et résultats historiques gelés.
- [x] **C4-02 — Reproduire la limite.** Exemple fictif aux temps 0, 10, 20, 30, 40, 100 s, point présent aux trois premières poses et absent ensuite. Vérifier zéro hypothèse dans les profils point et diffus ; tester aussi une paire exactement à la limite de 50 s et les temps décalés d'une constante. L'échec de récupération du passage court reste un résultat conservé.
- [x] **C4-03 — Ajouter un diagnostic séparé.** Composant standard autonome `archive_time_coverage.py` et tests publics : domaine temporel des paires d'amorçage à partir des temps, des nombres de détections et des paramètres déjà figés. Ne pas relier de nouvelles positions ni modifier la recherche. Compter paires temporellement admissibles/exclues, et distinguer cela des hypothèses géométriques réellement essayées.
- [x] **C4-04 — Préciser `search_complete`.** Ajouter ce diagnostic aux seuls nouveaux résultats du moteur local. `search_complete=True` signifie que le domaine configuré a été parcouru, pas que tous les mobiles ou passages ont été couverts. Préserver les positions et scores. Fournir un patch d'intégration et les empreintes des deux fichiers locaux ; reproduction publique complète du moteur en C5.
- [x] **C4-05 — Expliquer et vérifier.** Exemple et schéma fictifs, guide dès 10 ans selon les règles de rédaction, tutoriel et Markdown concernés. Vérifier les cas limites et entrées invalides, les anciens tests, l'intégrité des profils, les licences et les liens. Revue interne ; reproduction depuis commit propre du composant public ; commit et publication par PR avant C5.

Le nouveau diagnostic ne mesure pas la sensibilité réelle et ne valide aucun objet naturel.
Aucun nouveau profil, changement de fenêtrage ou de seuil n'est introduit. Les améliorations éventuelles demanderont leur propre plan et comparaison.
Version publique `0.16.0-alpha.1` / `0.16.0a1` conservée ; cible locale `0.17` encore non livrée jusqu'à C5.
Copies locales seulement, aucun USB, catalogue externe, tag ou release.

## Projet bilingue français et anglais

### Plan BI-02 F — terminer les chemins miroirs Markdown

Plan du 2 décembre 2026. Publier et vérifier avant les attributions. PR nº 39 fusionnée à `1b97f11`, GitHub et copies locales concordants : BE-06 terminé. Le relevé préalable compte 76 sources Markdown, dont 70 avec chemin miroir suivi. Le but de ce lot est de compléter les six chemins restants, sans présenter ce comptage comme une certification du bilinguisme de tout le logiciel.

- [x] **BF-01 — Conserver le point de départ.** Coordinateur : figer les 197 Python et les 128 médias, conserver les 36 copies de lecture et tous les anciens relevés. Ajouter un instantané daté après E décrivant `1b97f11` avant ce lot. Aucun FITS, USB, catalogue, ancien exercice ou grande fouille relancé.
- [x] **BF-02 — Synthèse des sources.** Agent A : traduction complète de `docs/SOURCES.md` vers `docs/en/SOURCES.md` ; source FR modifiée seulement par lien de langue. Garder noms et titres officiels, URL, dates de consultation historiques, versions et statut de chaque affirmation. Ne pas prétendre avoir revérifié aujourd’hui toutes les sources externes.
- [x] **BF-03 — Dossier de lancement.** Agent B : miroir complet `docs/en/DOSSIER-LANCEMENT.md`, mêmes clauses, objectifs, chiffres, commandes, résultats datés et limites que la source. FR : lien de langue seulement. Les prototypes et prochains jalons anciens restent dans leur contexte historique, sans annonce de fonctionnalités nouvelles.
- [x] **BF-04 — Validation et modèles GitHub.** Agent C : miroir complet `docs/en/VALIDATION-PILOTE.md`, puis `.github/ISSUE_TEMPLATE/bug.en.md`, `proposition.en.md` et `.github/pull_request_template.en.md`. FR : ajouter seulement le lien de langue, après les métadonnées des issues. Traduire `name` et `about` des deux nouveaux choix anglais ; conserver `title` vide et `labels: bug` lorsqu’ils existent. Mêmes champs et cases, réserves scientifiques, protection des données et clause GPL. L’anglais de PR est un texte à copier manuellement ; le modèle français par défaut reste conservé. Aucun ticket ou message de contribution envoyé pour tester ces modèles.
- [x] **BF-05 — Guider et vérifier.** Coordinateur : chapitre 63 FR/EN avec schéma de langue existant, liens vers six paires et étapes de lecture sans publication d’un ticket. Expliquer choix des issues et copie du texte de PR, avec référence officielle GitHub consultée. Vérifier les métadonnées et noms distincts des modèles, blocs/valeurs/figures, liens et ancres. Revue croisée textuelle, puis copie propre : bloc exact du contrôle des 36 paires, 197 sources et médias conservés. Dépendances préparées réutilisées ; aucun ancien essai rejoué pour traduire.
- [x] **BF-06 — Publier et faire le point.** Mettre à jour MD et état des tâches, PR relue, fusion puis comparaison du commit GitHub/main local. Vérifier le nouveau relevé : 76 sources avec miroir attendu, sans confondre présence et qualité vérifiée. Version `0.17.0-alpha.3` inchangée, aucun tag/release. Arrêt à l’étape publiée proche du quota demandé. L’interface, scripts, manuscrit intégral, inscriptions des figures et suite de revue du code restent des tâches distinctes ; aucune conformité complète ou compréhension enfant certifiée.

Trois agents, fichiers distincts, sans commit/branche/publication. Le coordinateur intègre et conserve les inconnues. Les métadonnées des modèles seront vérifiées localement ; aucun essai de l’interface d’envoi GitHub n’est annoncé sans preuve.

### Bilan BI-02 F — six derniers chemins miroirs complétés

Plan `879a1d9` publié et vérifié avant rédaction. Les trois synthèses sont traduites intégralement ; les modèles de problème, proposition et PR possèdent leurs miroirs. Métadonnées des deux choix anglais, champs et cinq cases PR contrôlés ; titres vides et label existant conservés. Le compagnon de PR reste manuel. Revue du coordinateur et revues croisées textuelles, sans envoi d’un ticket de test. Les formules à virgule décimale sont expliquées en mots ; le chapitre 63 précise la consigne de destination historique et les contrats actuels, sans modifier les gardes.

Reproduction propre `aabe06b` : **36 tests de fidélité réussis en 0,48 s**, par le bloc exact du chapitre 63. Contrôle de 13 paires documentaires et 1519 liens/ancres locaux. Les six sources françaises sont exactes après retrait de leur lien de langue. Les 197 Python, dont 36 copies de lecture, et les 128 médias restent préservés. Dépendances préparées réutilisées ; aucune installation vierge qualifiée ou ancienne recette astronomique exécutée.

Le relevé du même commit compte 539 supports, 152 Markdown, **76 sources avec 76 chemins miroirs repérés**. Cette présence ne certifie pas une traduction parfaite ou l’interface du logiciel. Les résultats et consultations anciens restent datés ; aucune vérification externe générale actuelle n’est revendiquée. Tutoriel FR/EN illustré à 63 chapitres ; interface, scripts, manuscrit intégral, inscriptions graphiques et suite de revue du code restent ouverts. Version `0.17.0-alpha.3` conservée, sans tag/release. Publication et fusion par la [PR nº 40](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/40) vérifiées au commit `6add2a8` : GitHub et copies locales concordants. Aucun contrôle automatique GitHub configuré.

### Plan BI-02 E — guides de détection, droits et ateliers expliqués

Plan du 2 décembre 2026. Publier et vérifier le commit distant avant toute rédaction attribuée. But : traduire 27 pages restantes de méthode, données et droits, avec huit autres copies de lecture FR/EN. Les sources historiques, leurs critères et leurs résultats restent conservés. PR nº 38 intégrée à `f3f39cf`, GitHub et les copies locales concordants : BD-06 terminé.

- [x] **BE-01 — Figer le périmètre.** Coordinateur : conserver les 189 Python existants, dont 28 copies de lecture, et les 128 médias. Publier sans remplacer les anciens relevés un instantané daté décrivant `f3f39cf` avant ce lot : 496 supports, 119 Markdown, 76 sources et 43 miroirs repérés, soit 33 sources sans miroir. Ces comptes de chemins ne certifient aucune traduction. Aucun pixel, source USB, catalogue ou nouvelle analyse consulté.
- [x] **BE-02 — Guides des moteurs et traces.** Agent A : miroirs complets sous `docs/en/` de CONTRAT-MOBILES-SYNTHETIQUES, CONTROLES-SPATIAUX, LIMITES-DETECTEUR, MOBILES-LENTS, MOBILES-REALISTES, RECALAGE-MOBILES-SYNTHETIQUES, VOISINAGE-REDUIT, DIAGNOSTIC-MOBILES-LENTS, TRACE-DETECTEUR et TRACE-MOBILES-LENTS. Dans les sources FR, ajouter seulement le lien de langue. Préserver toutes les commandes, valeurs, états disponibles/refusés et résultats datés ; aucun seuil ou moteur modifié.
- [x] **BE-03 — Guides des essais et des données.** Agent B : mêmes règles pour ABSENCES-MAXIMA, CONTROLE-POSITIF-REEL, DIAGNOSTIC-MANQUES, ESSAI-SEESTAR-ELARGI, INJECTIONS-SEESTAR, PASSAGE-AUX-IMAGES-SEESTAR, PILOTE-MOBILES-SEESTAR, PREPARER-SERIE-SEESTAR, REVUE-TRACES-CIBLEE et DONNEES. Conserver la distinction fictif/réel, contrôle positif non validé, droit publié/privé et résultats historiques. Une absence ou une candidature ne devient pas une conclusion plus forte en traduction.
- [x] **BE-04 — Droits et huit générateurs.** Agent C : traduire LICENCES-TIERCES, SOURCES-SATELLITES, article-satellites/README et images/reels/LICENCE et images/satellites/LICENCE sous `docs/en/`, puis les miroirs voisins `.en.md` de examples/data/seestar-series34/README et examples/timing-campaign/review.blank. Sources FR : liens de langue seulement ; aucune licence ou autorisation élargie. Titres officiels, personnes, citations, identifiants et provenance tierce conservés. Créer huit copies commentées FR/EN sous `docs/code-bilingue/examples/` : make_time_evidence_demo.py, make_series_demo.py, make_seestar_pilot_demo.py, make_moving_demo.py, make_slow_motion_demo.py, make_asymmetric_slow_demo.py, make_detector_trace_demo.py, make_peak_absence_demo.py. Module/fonctions/choix/unités/limites expliqués ; instructions et chaînes identiques après retrait des docstrings. Index à 36 paires et deux README actualisés. Ne pas exécuter ou importer les copies ; questions séparées sans correction historique.
- [x] **BE-05 — Relire et guider.** Coordinateur : navigation et chapitre 62 FR/EN illustré par un schéma existant, petites étapes, mots définis, résultats attendus et erreurs expliquées. Revue de sens, réserves scientifiques, droits et liens ; comparer blocs, chiffres et figures des 27 paires. Vérifier les 36 paires de code par le contrôle AST/empreintes existant, puis exécuter son bloc exact depuis un commit propre avec dépendances préparées. Aucun ancien exercice astronomique rejoué pour sa traduction. Les trois agents peuvent relire le travail d’un autre sans le modifier.
- [x] **BE-06 — Publier le bilan vérifié.** Version `0.17.0-alpha.3` inchangée pour documentation et copies non exécutées. Actualiser les MD, PR relue, fusion et contrôle du commit GitHub/main local. Aucun tag/release, donnée privée ou nouvelle figure réelle. Six sources resteraient sans miroir après ce périmètre : SOURCES, DOSSIER-LANCEMENT, VALIDATION-PILOTE et les trois modèles GitHub. Les interfaces, scripts, manuscrit complet et inscriptions des figures restent des chantiers distincts. Aucun bilinguisme intégral, niveau scolaire testé ou conformité complète revendiqué.

Les agents gardent des fichiers distincts, sans commit, changement de branche ou publication. Le coordinateur conserve revue et intégration. Arrêt à une étape vérifiée autour de 75 % disponibles, sans travail destiné seulement à consommer le quota.

### Bilan BI-02 E — méthodes et droits traduits, code préservé

Plans `a4fdb18` puis `ea81cec` publiés et vérifiés avant les attributions. Les 27 miroirs couvrent 3107 lignes sources et conservent 58 blocs littéraux. Huit copies ajoutent 27 docstrings FR/EN ; l’index atteint 36 paires. Revue des trois attributions, du coordinateur et revues croisées ciblées. Les commentaires précisent racine et sous-dossier neufs, possible remplacement du workset, dérive par image, rotation centrée, analyse appelée par les générateurs et coordonnées réduites/natives. Les questions RC-F5 restent séparées sans correctif.

Reproduction propre `f9a1af2` : **36 tests de fidélité réussis en 0,50 s** par le bloc exact du chapitre 62. Les 35 paires documentaires et 1697 liens/ancres locaux sont contrôlés. Les 27 sources françaises sont exactes après retrait du seul lien de langue. Les 189 Python antérieurs, dont 28 anciennes copies, et les 128 médias restent préservés. Dépendances préparées réutilisées ; aucune installation vierge qualifiée, recette astronomique ou copie de lecture exécutée. La figure historique fictive et le schéma sont réutilisés, sans nouveau calcul des résultats illustrés.

Le relevé du même commit compte 532 supports, 146 Markdown, 76 sources et 70 miroirs repérés ; les six sources restantes sont celles du plan. Ce comptage ne certifie pas la qualité de tous les supports. Tutoriel FR/EN à 62 chapitres, autres traductions et interfaces ouvertes. Version `0.17.0-alpha.3` conservée, sans tag/release. Publication et fusion par la [PR nº 39](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/39) vérifiées au commit `1b97f11` : GitHub et copies locales concordants. Aucun contrôle automatique GitHub configuré.

### Plan BI-02 D — contrats traduits et exemples fictifs expliqués

Plan du 2 décembre 2026. Publier ce plan et vérifier son commit distant avant toute traduction ou copie commentée. But : rendre les règles de données lisibles dans les deux langues, puis expliquer les ateliers fictifs correspondants sans changer leur code exécuté.

- [x] **BD-01 — Conserver les sources.** Coordinateur : figer les 181 Python existants, les vingt copies déjà indexées et les figures ; conserver les instantanés précédents. Revue de la PR nº 37 intégrée à `ac1ee00`, avec `main` distant et local concordants : cocher L2-05. Aucune nouvelle lecture FITS, analyse, requête astronomique ou copie USB dans ce lot.
- [x] **BD-02 — Traduire les contrats de base.** Agent documentation A : miroirs complets sous `docs/en/` de CONTRAT-INVENTAIRE, CONTRAT-SEANCES, CONTRAT-WORKSET, CONTRAT-WCS, CONTRAT-ASTROMETRIE, CONTRAT-RECALAGE, CONTRAT-GAIA-POSES ; ajouter seulement les liens de langue dans leurs sources françaises. Conserver unités, clauses, commandes, codes de sortie et incertitudes. Les textes historiques restent datés, sans annoncer de nouvelles capacités.
- [x] **BD-03 — Traduire les contrôles de temps et de provenance.** Agent documentation B : mêmes règles pour CONTRAT-HORODATAGES, CONTRAT-PREUVES-TEMPS, CAMPAGNE-TEMPORELLE, PROTOCOLE-QUALIFICATION-TEMPS, PROVENANCE-COPIES, BUDGET-CHARGEMENT, GALERIE-COHERENTE. Ne pas transformer une datation déclarée en UTC qualifié, un budget estimé en pic mémoire ou une intégrité en validité scientifique.
- [x] **BD-04 — Expliquer huit ateliers fictifs.** Agent code : créer uniquement des copies sous `docs/code-bilingue/examples/` pour make_demo.py, make_sessions_demo.py, make_workset_demo.py, make_wcs_demo.py, make_astrometry_demo.py, make_registration_demo.py, make_gaia_frames_demo.py et make_timing_demo.py. Relire module et fonctions ; commentaires/docstrings FR/EN utiles sur entrées, construction, unités et limites. Instructions et chaînes exécutées identiques aux originaux. Mettre à jour annotation-index.json et les deux README du tableau. Ne pas importer ou exécuter les copies. Toute anomalie reste une question séparée, pas une correction silencieuse.
- [x] **BD-05 — Guider et vérifier.** Coordinateur : chapitre 61 du tutoriel FR/EN avec le schéma explicatif existant, glossaire simple, étapes, résultat attendu et petite vérification. Mettre à jour navigation, bilan et MD concernés. Vérifier les 28 paires par le contrôle AST/empreintes existant, les blocs et valeurs des quatorze traductions, leurs images et liens/ancres. Revue du sens et des réserves, puis reproduction des seuls contrôles documentés depuis un commit propre avec dépendances préparées. Les anciens ateliers astronomiques ne sont pas rejoués pour traduire leur texte.
- [x] **BD-06 — Publier une étape vérifiée.** PR relue, fusion, comparaison du commit GitHub/main local. Pas de données ou rapports privés publiés. Version `0.17.0-alpha.3` conservée : documentation et copies non exécutées seulement, aucun tag/release. L'objectif dès 10 ans ne vaut ni essai enfant ni conformité WCAG complète. Les autres traductions, interface et figures restent ouvertes.

Les trois agents ont des fichiers distincts et ne committent, ne changent de branche ni ne publient. Le coordinateur assure intégration et publication. Continuer les étapes utiles selon le quota disponible, sans consommation artificielle.

### Bilan BI-02 D — contrats et ateliers conservés

Plan `50579e3` publié et vérifié avant travail ; revue de trois attributions et du coordinateur. Quatorze miroirs couvrent les contrats et contrôles prévus, avec quatorze blocs littéraux conservés. Huit copies ajoutent seize docstrings FR/EN et des commentaires sur les choix et limites ; l’index atteint 28 paires. Les unités CD, le contenu de truth et le sens des transformations ont été précisés pendant la revue documentaire. Les questions d’usage RC-F4 restent séparées, sans correctif caché.

Reproduction depuis le commit propre `3980a3d` : **28 tests de fidélité réussis en 0,40 s**, par le bloc exact du chapitre 61. Contrôle de 22 paires documentaires et 1249 liens/ancres locaux ; quatorze sources françaises reconstituées exactement après retrait de leur lien de langue. Les 181 Python antérieurs, dont vingt anciennes copies, et les 128 médias publics existants sont préservés. Dépendances préparées réutilisées ; aucune installation vierge qualifiée. Les quatorze blocs des anciens guides sont comparés, sans relancer leurs ateliers astronomiques.

Tutoriel illustré FR/EN à 61 chapitres. Autres guides, modèles, interface et inscriptions graphiques restent ouverts. Revue interne, sans essai enfant ou validation scientifique indépendante. Version `0.17.0-alpha.3` inchangée ; pas de tag/release. Publication et fusion par la [PR nº 38](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/38) vérifiées au commit `f3f39cf` : GitHub et copies locales concordants. Aucun contrôle automatique GitHub configuré.

### RC-F6 — harmoniser une consigne documentaire historique

- [ ] Examiner dans un lot documentaire distinct la consigne ancienne de VALIDATION-PILOTE demandant des sorties hors du dépôt. Certaines commandes actuelles imposent `local/` ignoré dans la copie du projet. Le chapitre 63 explique déjà comment suivre le contrat de la commande choisie ; aucune garde ou destination n’est modifiée par la traduction. Conserver la distinction entre règle historique et périmètre actuel lors d’une future révision de cette section.
  Révision R37 : [R37-H015 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h015).

### RC-F5 — autres conditions d’usage des ateliers à examiner

- [ ] Définir séparément le comportement attendu de `make_time_evidence_demo.py` sur une racine déjà présente : seul le sous-dossier `copies` doit être neuf ; `workset.json` peut être remplacé. Le commentaire FR/EN décrit ce comportement, sans ajout de garde ni exécution sur des fichiers existants dans le lot E.
  Révision R37 : [R37-H016 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h016).
- [ ] Examiner le placement des étoiles de `make_moving_demo.py`, dont la boucle n’a pas de plafond explicite. Aucun échec des graines fixes ou exercice historique n’est établi par cette lecture. Fixer les conditions d’entrée et de refus avant une éventuelle correction, avec plan préalable ; les moteurs et anciens résultats restent gelés.
  Révision R37 : [R37-H017 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h017).

### RC-F4 — préconditions des ateliers fictifs à examiner

- [ ] Relire séparément les erreurs d’usage de trois petits générateurs : `make_workset_demo.py` lit `sys.argv[1]` sans vérifier le nombre d’arguments ; `make_astrometry_demo.py` crée ses produits avant le contrôle de la racine de copies ; `render` dans `make_registration_demo.py` suppose une taille paire pour son motif Bayer. La revue du lot D relève ces limites. Les appels documentés et les valeurs par défaut restent intacts ; aucun échec d’un exercice historique n’est établi par cette lecture. Avant une éventuelle correction, définir les entrées admises, les refus attendus et les tests, puis publier un plan distinct. Ne pas présenter ces questions d’usage comme un défaut de détection réelle.
  Révision R37 : [R37-H018 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h018).

### Plan RC-F3 / R29-L2 — relire quatre calculs sur les poses publiques

Plan du 2 décembre 2026. Publier et vérifier avant le nouveau code ou la lecture des pixels.
But : observer bruit, statut et finitude sur les quatre traces déjà choisies, sans nouveau repérage, réglage, recalage ou calcul orbital.

- [x] **L2-01 — Figer les entrées publiques.** Coordinateur : conserver les 179 fichiers Python présents après PR nº 36. Manifeste public SHA-256 `53e3f1666433b7d17a841509af03755d4531f6f00141a80e3f32ba5d88445629` et sélection SHA-256 `a71f5da7dc810068dce00c20393f1a8d21f190acac7b2759dbb422e37a61fdff`, depuis les octets Git exacts. Choix ordonné inchangé : `S03-03`, `S03-08`, `S04-01`, `S04-04`, avec les points natifs complets de cette sélection. Ces quatre FITS sont déjà publiés sous CC0 dans le manifeste autorisé des seize poses ; aucun autre fichier source n’est choisi. Les pixels ne sont pas encore lus.
- [x] **L2-02 — Observer sans changer la mesure.** Agent moteur : seul nouveau `examples/audit_published_line_measurements.py`. Avant tout pixel, vérifier les deux métadonnées, les quatre chemins exacts sans lien/jonction, tailles et empreintes attendues. Lecture FITS native ordinaire 2D en mode readonly, `memmap=False`, dimensions 1920×1080. Vérifier le chargement estimé de huit plans float64, soit `132710400` octets par pose, sous 256 Mio ; ce n’est pas un pic mémoire mesuré. Traiter une pose à la fois. Réutiliser seulement la fabrique d’extraction de `line_fit` de L1 après contrôle de son SHA-256 `4b29aa77afca6772e28917e2d85b3a4cb7fc70d10acd9017939709171d8fe937` ; ne pas appeler son diagnostic fictif. Observer les vrais appels de statistique/Powell sans changer arguments ou retours. Conserver statut/message, bruit, finitude des coordonnées et signaux, avertissements/exceptions, écriture JSON historique et empreintes avant/après. Déclarer explicitement les observations réelles publiques, sans les étiqueter fictives. Aucune garde scientifique nouvelle, identité, coordonnées célestes, heure UTC ou précision instrumentale déduite.
- [x] **L2-03 — Tester avec des fichiers fictifs.** Agent vérification : seul nouveau `tests/test_published_line_measurement_audit.py`. Aucun pixel des vraies poses lu par les tests. Vérifier sélection/empreintes, lecture readonly et décodage identique à `fits.getdata` sur FITS fictifs, comparaison de mesure isolée sans espion, refus avant pixels si provenance/format/budget échoue, aucune écriture sur source ou sortie existante/liée/hors `local/`. Les sorties de fixtures restent clairement fictives. Aucun moteur ou ancien test modifié.
- [x] **L2-04 — Expliquer le contrôle borné.** Agent pédagogie : nouveaux `docs/CONTROLE-MESURES-PUBLIEES.md` et `docs/en/CONTROLE-MESURES-PUBLIEES.md`. Étapes simples, prérequis, commande, champs attendus, erreurs, limites et description des figures. Réutiliser uniquement la figure CC0 déjà publiée `docs/images/satellites/S03-08-comparison.png`, présentée comme illustration historique ; aucune nouvelle vue réelle. Expliquer que les quatre traces sont une sélection guidée, que la convergence ne confirme ni objet ni identité et que S04-01 reste douteux/non identifié. Publier la méthode et les identifiants déjà publics ; nouveaux rapports, comptes et détails numériques réels restent locaux.
- [x] **L2-05 — Contrôler puis publier.** Coordinateur : tests fictifs avant tout essai réel, vérification de la réserve disque de 3 Gio et mémoire disponible, puis lecture des seules quatre copies publiques locales. Vérifier leurs empreintes après calcul, conserver chaque résultat ou refus. Sorties JSON/CSV dans un dossier neuf sous `local/` ; les arrêts globaux sont conservés dans le journal privé. Aucune date d’exécution, durée ou chemin personnel dans le rapport numérique reproductible ; budgets variables dans la preuve privée séparée. Reproduction depuis commit propre, tests adaptés incluant L1 et vingt copies, commandes exactes, source et médias historiques surveillés. Ajouter chapitre 60 illustré FR/EN, bilans et Markdown concernés ; PR avec revue puis contrôle GitHub/local.

L’essai ne reprend pas la grande fouille. Il ne lit pas les pixels des douze autres poses. Les archives privées, l’USB, les catalogues, les TLE, la grille géodésique, le WCS et les rapports orbitaux restent hors du contrôle. Aucun appel astronomique externe, ajout d’objet, révision de seuil ou remplacement de mesure historique.
Les quatre sources représentent `16611840` octets selon le manifeste. Préparation : 8,51 Gio libres sur C et 4,19 Gio de mémoire disponible, mesure privée avant code ; à recontrôler avant calcul. Ces valeurs variables ne garantissent pas le pic du processus.
Les trois agents travaillent sur fichiers distincts, sans commit/branche/publication. Le coordinateur garde la lecture réelle, l’intégration, le chapitre 60 et les bilans privés.
Critère de fin : sélection exacte, calcul historique fidèle, statuts et limites explicites, sources intactes, reproduction et GitHub vérifiés. Un éventuel statut numérique défavorable reste conservé ; les trois associations plausibles ne deviennent pas confirmées.
Version `0.17.0-alpha.3` conservée pour cet outil expérimental hors surface `gar` ; aucun tag/release. Les traductions restantes continuent après ce contrôle. Quota contrôlé aux étapes ; arrêt au point sûr à 75 % disponibles ou moins.

### Bilan RC-F3 / R29-L2 — contrôle borné reproduit

Plans `9929b49` et `976543c` publiés avant le code ; outil figé au commit `af7c28f` avant la lecture réelle. Les 36 nouveaux tests utilisent uniquement des fichiers fictifs. Les calculs sur les seules copies publiques fixées ont leur journal et leurs résultats conservés en privé ; aucune valeur numérique réelle supplémentaire n’est publiée.

Reproduction depuis le commit propre `a8f3569` : **80 tests ciblés réussis en 4,31 s**, trois blocs du guide et un bloc du chapitre 60 exécutés. Les JSON numériques et CSV des deux sorties sont identiques au premier essai ; les budgets variables restent séparés. Les 179 fichiers Python antérieurs et la figure historique sont exacts. Les empreintes des sources choisies restent inchangées. Vérification de 931 liens et ancres locaux et de neuf paires de documents. Dépendances préparées réutilisées ; aucune installation vierge qualifiée.

Revue interne des trois attributions et du coordinateur, sans validation scientifique indépendante. Aucun USB, service astronomique, nouveau repérage ou changement de recette historique. Les trois associations restent plausibles et S04-01 reste douteuse/non identifiée. Version `0.17.0-alpha.3` conservée, sans tag/release. Publication et fusion par la [PR nº 37](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/37) vérifiées au commit `ac1ee00` : GitHub et copies locales concordants. Aucun contrôle automatique GitHub configuré.

### Plan RC-F3 / R29-L1 — observer la robustesse d’une mesure isolée

Plan du 2 décembre 2026. Publier et vérifier avant le nouveau diagnostic ou ses tests.
But : distinguer bruit, finitude et statut d’optimisation sur quatre images entièrement fictives. Aucun défaut réel ou changement de méthode n’est présumé.

- [x] **L1-01 — Figer les limites.** Coordinateur : sources et empreintes après PR nº 35. Conserver `examples/satellite_recipe/imaging.py` exact, SHA-256 `81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9`, et les 157 sources existantes. Aucune importation de la recette complète, lecture FITS/TLE/catalogue/rapport réel, requête astronomique, accès USB ou nouveau rapprochement.
- [x] **L1-02 — Isoler et tracer.** Agent moteur : seul nouveau `examples/diagnose_line_measurement.py`. Extraire par AST la seule fonction historique `line_fit`, vérifier l’empreinte avant compilation et conserver exactement ses instructions. Fournir `fixed_cases()`, `source_fidelity()`, `diagnose_case(case)` et `diagnose(output)`, avec CLI `--output` dans un dossier neuf sous `local/` de cette copie Git. Espionner les appels de statistique et d’optimisation sans changer leurs arguments ou résultats. Conserver bruit, exceptions, avertissements, coordonnées natives, statut/message de l’optimiseur, finitude des sorties et capacité de sérialisation JSON historique. JSON strict et CSV ; les non-finis sont décrits explicitement sans les convertir en valeurs valides. Avis GPL et explications FR/EN utiles.
- [x] **L1-03 — Vérifier séparément.** Agent vérification : seul nouveau `tests/test_line_measurement_diagnostic.py`. Comparer l’appel nominal tracé à l’appel isolé sans espion, contrôler AST/empreinte, les quatre cas, le caractère simulé du statut imposé, les sorties strictes et le refus des dossiers existants/liés/hors `local/`. Ne pas écrire de test miroir des branches internes. Garder exceptions et résultats négatifs ; aucun ajustement des images ou paramètres après lecture des sorties.
- [x] **L1-04 — Expliquer avec un dessin.** Agent pédagogie : nouveaux `docs/ROBUSTESSE-MESURE-LIGNE.md`, `docs/en/ROBUSTESSE-MESURE-LIGNE.md` et `docs/images/schema-mesure-ligne.svg`. Définir bruit, valeur finie, optimisation et statut ; montrer le chemin source → quatre miniatures fictives → observations du calcul. Distinguer essai numérique réel sur tableau fictif et réponse d’optimiseur contrôlée. Commandes, résultats attendus, erreurs, alternative et description ; références SciPy UQAM-APA ci-dessous, sans garantie de justesse scientifique ou lecture testée.
- [x] **L1-05 — Reproduire et publier.** Coordinateur : revue croisée, tests adaptés, exécution des commandes depuis commit propre, contrôle des empreintes des sources et vingt copies existantes. Ajouter chapitre 59 illustré FR/EN, bilan, liens, CHANGELOG et suivi de code. Publier par PR puis vérifier GitHub/local. Les autres traductions restent ouvertes. Version `0.17.0-alpha.3` conservée : outil diagnostique autonome expérimental, aucune nouvelle commande `gar`, correction applicative ou release.

Cas fixés avant code, chacun en tableau 128×128, coordonnées natives à origine zéro. L’image nominale est un bruit normal de moyenne zéro et écart-type un, graine `2026120201`, plus une ligne gaussienne d’amplitude 8 et largeur 1,1 pixel, centrée sur y = 48 + 0,1x. Points initiaux `[0,48]` et `[127,60.7]`.
Formule fixée : `rng=np.random.default_rng(2026120201)`, `yy,xx=np.indices((128,128))`, puis `rng.normal(0,1,(128,128))+8*np.exp(-0.5*((yy-(48+0.1*xx))/1.1)**2)`. La largeur 1,1 est l’écart-type gaussien. Le cas contrôlé utilise le statut `-99` et le message `controlled synthetic optimizer response; no Powell run`.
1. `nominal` : ce tableau, statistique et Powell historiques réels, simplement observés.
2. `constant_zero` : tableau nul, mêmes points, sans imposer une erreur ou un retour ; conserver le comportement réel et ses avertissements.
3. `single_nan` : copie nominale avec le pixel `[64,64]` remplacé par NaN ; conserver le comportement sans forcer sa catégorie.
4. `controlled_unsuccessful` : tableau nominal exact ; remplacer uniquement l’optimiseur dans l’espace isolé par un retour contrôlé `x=x0` fini, `success=False`, statut/message explicites. Ce cas ne démontre pas un échec réel de Powell.

Aucune vérité astronomique, identité ou précision instrumentale n’est mesurée. Les images fictives sont hors du manifeste figé des seize FITS ; leur comportement ne prouve pas un défaut de ces observations.
Critère de fin : quatre cas conservés sans sélection, fidélité de la fonction établie, effets/limites expliqués, reproduction propre et publication vérifiée. Aucun correctif de bruit ou convergence ajouté aux recettes.
Références consultées : documentation officielle SciPy **1.18.0**, pages `OptimizeResult` et `minimize(method='Powell')` ; environnement local déclaré **1.18.1**, NumPy **2.4.1**, Astropy **7.2.0**. Ne pas confondre version du manuel et version exécutée. Les liens versionnés 1.18.1 n’étaient pas accessibles lors de cette consultation.
Trois agents sur fichiers distincts, sans commit/branche/publication ; coordinateur pour intégration. Copie locale uniquement ; budget disque mesuré et réserve de 3 Gio conservée. Arrêt au point sûr à 75 % disponibles ou moins.

### Bilan RC-F3 / R29-L1 — diagnostic fictif conservé

Plans `3d3acb3` et `54ef20c` publiés et vérifiés avant le code ; quatre images fixées, empreintes recoupées par le coordinateur. La seule fonction `line_fit` est extraite par AST après contrôle de la source entière.
Dans cet environnement, le cas nominal est fini avec Powell réussi. Les cas nul et `NaN` ont des extrémités finies, mais dix champs de mesure non finis ; l’écriture historique stricte les refuse. La fiche complète en compte onze, avec `fun` de l’optimiseur.
Le retour contrôlé `success=False`, statut `-99`, reste fini et sérialisable sans aucun appel de Powell. Cela montre un état simulé ; aucun véritable échec de Powell sérialisable n’est démontré par ce cas.
Depuis le commit propre **`f09865b`**, **44 tests passent en 1,67 s** : 24 nouveaux et vingt contrôles des copies. Les trois blocs PowerShell du guide et celui du chapitre 59 s’exécutent ; JSON et CSV de deux sorties sont identiques à la première exécution.
Les 177 fichiers Python antérieurs restent exacts : 157 sources et vingt copies. Les huit paires documentaires conservent blocs, nombres, identifiants et figures ; 909 liens locaux/ancres passent. Schéma inspecté, alternative et description présentes. Les dépendances préparées sont réutilisées ; aucune installation vierge qualifiée.
Les quatre cas sont hors du manifeste des seize FITS ; aucune photo, horloge, identité ou mesure réelle évaluée. Les sources, paramètres et recettes historiques restent intacts. Le diagnostic n’applique aucun correctif. Version applicative `0.17.0-alpha.3` conservée ; outil autonome expérimental, aucun tag/release.
Les trois attributions et revues sont internes. Guide FR/EN, chapitre 59, références SciPy UQAM-APA et suivi publiés par PR après revue. Toute qualification sur les données réelles ou correction future demande un plan distinct.

### Plan BI-02, lot C — parcours débutant, satellites et huit lectures de code

Plan du 2 décembre 2026. Publier et vérifier ce commit avant les nouvelles traductions ou annotations.
But : aider à reconstruire l’application et à relire la recette publiée dans les deux langues. Ce lot poursuit le mandat bilingue et la revue du code, sans nouveau calcul scientifique.

- [x] **BIC-01 — Figer.** Coordinateur : sources au commit du plan publié, empreintes privées des guides et des 157 sources Python existantes. Les inventaires historiques restent intacts. Le lot B est intégré par les PR nº 32–34 et ses six miroirs sont complets.
- [x] **BIC-02A — Traduire le parcours débutant.** Agent pédagogie : seul `docs/en/DEMARRER-DE-ZERO.md`, traduction complète de `docs/DEMARRER-DE-ZERO.md`. Conserver chaque action, commande, sortie, dépannage, figure, texte de remplacement, version et réserve. Définir les mots nouveaux, conserver les réponses attendues ; aucune étape supplémentaire exécutée. Les références déjà vérifiées gardent leurs dates. Livrer une progression privée explicite, sans annoncer une compréhension testée dès 10 ans.
- [x] **BIC-02B — Traduire la reproduction satellitaire.** Agent vérification : seul `docs/en/REPRODUIRE-SATELLITES.md`. Toutes étapes et figures, tableaux, références, licences et commandes conservés. Garder les trois associations plausibles et S04-01 non identifié, horloge non qualifiée, source géodésique et absence de découverte confirmée. Aucun téléchargement, FITS ou calcul orbital rejoué.
- [x] **BIC-02C — Relire et annoter huit exemples.** Agent code : copies de lecture uniquement dans `docs/code-bilingue/examples/`, mêmes chemins relatifs que `examples/`. Fichiers : `satellite_recipe/__init__.py`, `satellite_recipe/imaging.py`, `satellite_recipe/report.py`, `check_gallery_integrity.py`, `check_archive_provenance.py`, `check_archive_load_budget.py`, `check_short_passage_coverage.py`, `seestar_survey.py`. Expliquer en FR/EN rôle, entrées/sorties, unités, refus, confidentialité et limites, aux endroits utiles. Garder toutes les instructions et avis GPL. Ne pas importer ou exécuter les copies ; signaler toute anomalie séparément, sans la corriger. Aucun changement aux originaux, seuils, paramètres ou anciens résultats.
- [x] **BIC-03 — Contrôler et relier.** Coordinateur : comparaison structure/commandes/nombres/liens/ancres et références des figures ; revue interne ciblée. Mettre à jour l’index des copies avec les empreintes et l’égalité AST hors docstrings. Exécuter seulement le contrôle synthétique/statique adapté des paires, sans exercice astronomique. Ajouter les liens réciproques des deux guides quand complets ; synchroniser leurs liens anglais disponibles.
- [x] **BIC-04 — Expliquer et publier par groupes terminés.** Actualiser README, ROADMAP FR/EN, CHANGELOG FR/EN, BILINGUISME, guide de revue et tutoriel FR/EN avec chapitre 58 illustré. Réutiliser le schéma explicatif de langue avec description ; aucune fausse capture. Reproduction depuis commit propre, PR après revue, contrôle GitHub/local à chaque intégration. Les autres guides et inscriptions graphiques restent ouverts. Application `0.17.0-alpha.3` inchangée ; aucun tag/release.

Trois agents sur fichiers distincts d’une copie Git dédiée ; aucun commit, changement de branche ou envoi par les agents. Le coordinateur garde les index, bilans et publications.
Limites : uniquement textes publics et preuves locales ; aucun accès USB, copie supplémentaire, nouvelle image réelle publiée ou requête astronomique.
Critère de fin : deux miroirs complets fidèles et huit copies de lecture reliées, originaux exacts, commandes identiques, figures décrites, contrôles et limites consignés. Aucune certification normative, scientifique ou de compréhension enfant.
Quota contrôlé aux étapes terminées ; arrêt au premier point sûr à 75 % disponibles ou moins, sans consommation artificielle.

### Bilan BI-02 C — deux guides et huit lectures supplémentaires

Plan préalable `2c51c9a`, publié et vérifié avant les annotations. Le guide débutant et la reproduction satellitaire sont complets en anglais, avec 34 et 14 blocs exacts, 51 et neuf références d’images conservées.
Huit copies supplémentaires contiennent 24 docstrings FR/EN ; les vingt paires sont indexées. La revue précise aussi quand le rapport écrit un reçu de refus ; une hypothèse absente lève directement une erreur.
La revue des appelants conserve le cadre des seize FITS autorisés. Le contrôle de bruit du plan réduit est distinct de celui du résidu natif ; le statut de convergence n’est pas conservé par la mesure. RC-F3 reste à diagnostiquer séparément, sans défaut réel établi.
Les deux langues clarifient les versions/tests historiques, le renvoi au profil lent, les quadrants, la reprise du projet, le dossier ignoré et le filtre d’époque avant ou après l’observation. Les modules récents sont reliés au parcours d’archives.
Depuis le commit propre `090d04b` : **20 tests de fidélité réussis en 0,31 s**, par le bloc exact du chapitre 58. Dépendances préparées réutilisées dans un environnement distinct ; aucun ancien exercice astronomique rejoué ou essai d’installation vierge annoncé.
Les neuf paires documentaires contrôlées conservent titres, commandes, identifiants, valeurs et références des figures. Les 1 211 liens locaux/ancres passent ; 157 sources Python, moteurs, paramètres, données et versions restent intacts.
L’inventaire ajouté décrit le seul commit `6f820d5`, avant ce lot. Les trois agents et revues restent internes ; pas de certification normative, scientifique ou de compréhension enfant. Version `0.17.0-alpha.3` conservée, sans tag/release ; publication par PR après revue.

### RC-F3 — questions de robustesse de la mesure de ligne

- [x] **RC-F3 — Préparer un diagnostic séparé.** La relecture de `examples/satellite_recipe/imaging.py` relève une division par le bruit sans garde locale de valeur nulle/non finie et l’utilisation de `fit.x` sans lecture de `fit.success`. Vérifier d’abord les garanties des appelants et les préconditions, puis planifier des cas fictifs isolés si nécessaire. Aucune erreur sur les images réelles ou influence sur les trois associations n’est établie. Ne pas modifier les recettes, résultats ou seuils pendant le lot C ; toute correction demanderait un plan, des tests et un versionnage distincts.

### Plan BI-02, lot B — traduire les grands parcours et les règles

Plan du 2 décembre 2026. Publier et vérifier avant les nouveaux miroirs.
But : rendre accessibles en anglais les documents complets, en conservant toutes leurs commandes, preuves datées et limites.
La traduction ne rejoue pas les anciennes analyses et ne déclare pas toute l’application ou ses figures déjà bilingues.

- [x] **BIB-01 — Figer les sources.** Coordinateur : source française et empreintes au commit du plan publié, six paires explicites. Aucun changement des sources Python, paramètres, résultats ou données. Application `0.17.0-alpha.3` conservée ; aucun FITS/USB, catalogue ou requête astronomique.
- [x] **BIB-02A — Traduire ROADMAP entièrement.** Agent plan, branche `codex/bilingue-roadmap`, dossier local `bilingue-roadmap-worktree` : `ROADMAP.en.md` seulement, depuis la source figée. Toutes sections, tâches, états datés, nombres, identifiants et réserves, sans résumé ou suppression. Liens français signalés si le miroir n’est pas disponible. Progression par sections complètes ; les parties encore incomplètes restent clairement signalées sur leur branche.
- [x] **BIB-02B — Traduire le tutoriel entièrement.** Agent parcours, branche `codex/bilingue-tutoriel`, dossier `bilingue-tutoriel-worktree` : `docs/en/TUTORIEL.md` seulement. Tous chapitres et sous-sections, commandes strictement identiques, textes de remplacement et descriptions en anglais. Conserver les médias originaux et les compagnons anglais historiques, sans les présenter comme un nouveau test des anciens exercices. Préserver versions et critères historiques ; expliquer leur portée datée.
- [x] **BIB-02C — Traduire quatre pages de règles et journal.** Agent règles, branche `codex/bilingue-parcours`, dossier `bilingue-parcours-worktree` : `AGENTS.en.md`, `CHANGELOG.en.md`, `JOURNAL-CANDIDATS.en.md`, `docs/en/REDACTION-ACCESSIBLE.md`. Texte complet, droits/mandats et bibliographies fidèles. Le miroir AGENTS est informatif ; AGENTS.md et les instructions du mainteneur restent les règles opérationnelles, sans nouvelle autorisation. Les références de rédaction conservent leurs dates de consultation et distinctions 2027–2028.
- [x] **BIB-03 — Préserver les éléments exacts.** Chaque traducteur conserve blocs de code, noms de fichiers, commandes, clés, statuts, unités, nombres et noms propres. Vocabulaire du glossaire, phrases simples, définitions proches, mêmes résultats et incertitudes. Ne pas traduire les chaînes des commandes ou titres bibliographiques officiels. Aucun ancien exercice ou téléchargement exécuté. Aucun commit, changement de branche ou publication par les agents.
- [x] **BIB-04 — Vérifier et relier par groupes complets.** Coordinateur : contrôles des sections, tâches, nombres/code, liens/ancres, images et licences ; revue croisée interne. Ajouter les liens de langue réciproques seulement avec le miroir complet, ajuster les liens des pages anglaises et le suivi BILINGUISME. Chapitre 57 du tutoriel FR puis miroir EN, avec schéma de choix de langue existant et descriptions. Les sources figées des longs traducteurs restent disponibles malgré les publications intermédiaires.
- [x] **BIB-05 — Publier les avancées vérifiées.** Commits/push des étapes concrètes et PR séparées pour groupes terminés, vérification GitHub/distant/local. Les grands miroirs peuvent être sauvegardés par sections, mais ne sont pas annoncés complets ou intégrés comme tels avant contrôle total. Reproduction statique depuis commit propre ; inventaires datés existants intacts. Nouveau relevé de portée distinct si utile, sans certification d’équivalence. Aucun tag/release.

Attribution isolée : les trois agents ne modifient pas les sources françaises ou le travail des autres. Le coordinateur gère les branches, intégrations et compléments de bilan.
Critère de fin : six miroirs complets fidèles, navigation/langue et portée vérifiées ; commandes/images originales intactes, aucune prétention d’essai enfant ou de conformité complète.
Le quota est vérifié aux points de reprise ; arrêt au premier point sûr à 75 % disponibles ou moins. Un document inachevé conserve sa progression clairement indiquée ; aucune fausse complétude.

### Bilan BI-02 B, groupe A — feuille de route complète

Le miroir anglais contient toutes les sections de la source figée `f6053ce`, puis les compléments publiés par les PR nº 32 et 33. Les états des 182 tâches concordent.
La revue interne ciblée conserve les autorisations, gels historiques, résultats négatifs, SemVer et pauses datées. Les unités de stockage en prose anglaise sont exprimées en GB, à valeurs inchangées.
Reproduction statique depuis `c4f540c` : titres, identifiants et nombres présents ; 474 liens locaux/ancres contrôlés, 157 sources Python intactes. Le tutoriel conserve ses 55 blocs et 94 références de figures.
Les six miroirs du lot B sont complets. Les autres guides, inscriptions graphiques et interfaces restent à traiter ; l’inventaire ancien garde son commit et ses comptes.
Les PR nº 32 et 33 sont intégrées, avec GitHub et les copies locales concordants. La publication du groupe A termine le lot après contrôle distant/local. Aucun exercice, FITS, USB ou service astronomique exécuté ; application inchangée, aucun tag/release.

### Bilan BI-02 B, groupe B — tutoriel complet

Les 57 chapitres possèdent leur miroir anglais complet. Les chapitres 1–56 viennent de la source figée `f6053ce` ; le chapitre 57 et les liens sont synchronisés après la PR nº 32.
Reproduction statique depuis le commit propre `8c85c66` : 55 blocs exacts, mêmes niveaux de titres, identifiants et nombres ; 446 liens locaux/ancres contrôlés et 94 références de figures conservées dans le même ordre. Les 157 sources Python restent intactes.
La revue interne ciblée conserve les restrictions, heures non qualifiées, limites des moteurs et résultats négatifs. Trois précisions pédagogiques suivent : total de seize poses pour les deux séries, code d’erreur déclaré et virgule décimale dans une formule historique.
Les anciennes analyses ne sont pas rejouées. Le parcours débutant séparé et plusieurs guides restent à traduire ; les inscriptions dans certaines figures restent françaises avec leur description anglaise.
Les pages d’entrée anglaises mènent désormais aux chapitres traduits. Version `0.17.0-alpha.3` conservée ; aucun FITS, USB ou service astronomique ouvert. Aucun niveau de lecture, conformité ou validité scientifique certifié.

### Bilan BI-02 B, groupe C — quatre miroirs complets

Plan préalable `f6053ce`. Les quatre pages de règles/journaux sont traduites entièrement : AGENTS, CHANGELOG, JOURNAL-CANDIDATS et REDACTION-ACCESSIBLE.
Les mandats/droits, identifiants, nombres, statuts scientifiques, dates de consultation et distinction des programmes 2027–2028 restent conservés.
Le miroir AGENTS est informatif ; ses longues phrases sont simplifiées sans changer les conditions.
La revue croisée clarifie deux cas fictifs distincts du contrôle positif : référence à 250 secondes d’arc/h et cas sans référence. Aucun résultat historique changé.
Les trois correspondances restent plausibles/non confirmées, S04-01 reste non identifié sans association plausible.

Contrôles statiques : sections et code en ligne présents, nombres équivalents, UTF-8/LF, liens locaux valides, références/figures originales conservées.
Les 21 blocs des six pages d’entrée restent identiques entre langues. Les 157 sources Python originales sont intactes. Aucun exercice scientifique rejoué, FITS ouvert, accès USB ou requête astronomique.
Liens de langue réciproques ajoutés, liens de lecture anglais actualisés, suivi BILINGUISME et tutoriel chapitre 57 illustré.
Les références normatives restent celles de la source datée ; aucune nouvelle certification, vérification normative ou compréhension enfant annoncée.
Le plan et le tutoriel complets continuent sur leurs branches, avec checkpoints signalés partiels ; ce groupe ne prétend pas terminer tout BI-02.
Reproduction statique depuis le commit propre `66fdef2` : quatre paires contrôlées, mêmes blocs et valeurs, liens présents et 157 sources Python conservées. Publication par PR après revue interne. Application `0.17.0-alpha.3` conservée, aucun tag/release.

### Plan RC-F2 / R29-O1 — tracer les échantillons, sans corriger les orbites

Plan du 2 décembre 2026. Publier et vérifier avant les nouveaux fichiers de diagnostic ou tests.
But : vérifier sur tableaux inventés si les échantillons exclus du classement influencent encore la dérivée ou les bornes temporelles. Ce n’est pas un nouveau modèle orbital ou une correction des trois correspondances.

- [x] **O1-01 — Figer.** Coordinateur : sources originales de la recette satellitaire et sources applicatives à `ec4dfa7`, empreintes conservées. Aucune lecture FITS, TLE, catalogue, rapport réel, USB, requête astronomique ou propagation SGP4. Seules les documentations techniques NumPy 2.4 d’interp/gradient sont consultées, sans donnée d’observation transmise.
- [x] **O1-02 — Tracer le calcul historique isolé.** Agent moteur : nouveau `examples/diagnose_orbit_samples.py`. Reproduire la seule fonction `compatible_intervals` dans un espace diagnostique séparé, avec égalité AST au code original hors docstring ; ne pas importer la recette orbitale ou lancer ses phases. Reprendre les comparaisons de classement, np.gradient et interpolation sur les seuls tableaux ci-dessous. Séparer erreur déclarée, finitude, visibilité et appartenance au segment. Indiquer les échantillons/poids qui influencent direction et franchissements, préconditions documentées, sorties historiques observées et valeurs non finies. Aucun « corrigé » choisi ou appliqué.
- [x] **O1-03 — Jeux fixés avant résultat.** Neuf temps relatifs `[-4,-3,-2,-1,0,1,2,3,4]`s ; segment fictif de (0,0) à (1,0) degré local ; fractions x `[-.25,.05,.2,.35,.5,.65,.8,.95,1.25]`, y `[-.004,-.003,-.002,-.001,0,.001,.002,.003,.004]` degré, altitude déclarée 10°, durée 10 s, codes déclarés 0. Onze cas : base ; code 1 au point 0 avant/après x0=-1 ; code 1 au point 3 avant/après y3=-.1 ; code 1 au point 2 avant/après(x2,y2)=(.21,-.2) ; altitude0=-5 ; y3=NaN ; x2=NaN ; x2=x3. Ces données sont inventées, pas des sorties physiques de SGP4. Conserver cas sans influence et sorties inconnues ; aucun réglage pour faire apparaître un effet.
- [x] **O1-04 — Vérifier sans astronomie.** Agent vérification : `tests/test_orbit_sample_diagnostic.py`. Réponses mathématiques indépendantes pour cas simples, fidélité AST, bornes et masques séparés, contributions/poids, perturbations qui changent ou préservent les résultats, NaN/doublons et sortie JSON sûre. Sentinelles sans FITS/catalogue/propagateur/réseau ; fichiers privés neufs et entrées originales intactes. Les points hors du segment peuvent être nécessaires pour encadrer son entrée : ne pas les confondre avec une erreur de propagation.
- [x] **O1-05 — Enseigner la portée.** Agent pédagogie : `docs/ECHANTILLONS-ORBITAUX.md`, miroir anglais et `docs/images/schema-echantillons-orbitaux.svg`. Expliquer échantillon, sélection, interpolation et voisinage de dérivée dès 10 ans ; mêmes commandes, résultats inventés, limites, erreurs et descriptions dans les deux langues. Sources primaires NumPy citées en UQAM-APA avec date de consultation, sans surcitation. Un échantillon exclu du classement n’est pas automatiquement inutilisable pour tout calcul.
- [x] **O1-06 — Reproduire et publier.** Coordinateur : diagnostics inventés seulement, tests adaptés, invariance des originaux, reproduction propre et revue croisée ; chapitre 56 du tutoriel, CHANGELOG/MD/ROADMAP. Publier les étapes, PR puis contrôle GitHub/distant/local. Application `0.17.0-alpha.3` conservée, recette expérimentale séparée sans changement de surface gar. Aucune réinterprétation réelle, méthode de remplacement, identité ou horloge confirmée ; aucun tag/release. Vérifier le quota au point sûr.

Critère de fin : rôle des échantillons et éventuelles influences reproduits et expliqués sur les onze cas, avec limites explicites ; tout l’historique reste intact. Un impact réel reste inconnu sans une mission ultérieure autorisée et son plan.

### Bilan RC-F2 / R29-O1 — influence numérique sur tableaux inventés

Plan préalable `4c464b0`, reproduction propre `112cea4`. Onze cas fixés avant calcul.
La fonction d’intervalle isolée conserve l’AST de l’originale hors docstring. Les empreintes d’orbit.py et pipeline.py sont enregistrées sans importer leurs recettes.
Les masques erreur/finitude/horizon/segment, le classement et les supports de dérivée/interpolation restent séparés. Aucun masque corrigé ou calcul de remplacement choisi.

**51 tests réussis depuis la copie propre en 0,65 s**, dont 39 nouveaux tests mathématiques et 12 contrôles des copies commentées.
Attentes rationnelles et géométriques indépendantes concordantes : entrée de base −19/6 s, sortie 19/6 s ; point 0 perturbé → entrée −64/21 s ; voisin 3 perturbé → direction d’environ 18,606664° ; point 2 hors supports perturbé → aucun effet observé.
NaN/doublons gardent des préconditions fausses malgré des intervalles numériques finis. Le voisin non fini peut rendre la direction non finie ; le JSON écrit null avec les emplacements concernés.
Un point hors segment peut légitimement encadrer un franchissement : exclusion du classement et inutilisabilité générale restent distinctes.

Les trois blocs PowerShell identiques FR/EN sont exécutés depuis la copie propre avec un nouvel interpréteur et les dépendances locales préparées.
Les deux sorties JSON/CSV sont identiques octet par octet à la première exécution, code 0 et 11 cas.
Douze cibles de liens présentes ; schéma fictif rendu/inspecté, unités et chiffres relus. Références primaires NumPy 2.4 selon UQAM-APA, sans longue citation.
Les 155 sources originales restent préservées. Les gardes Python additionnelles signalent zéro tentative d’import orbital/Astropy/SGP4, lecture FITS/TLE/rapport réel ou connexion. Aucune source historique modifiée.

Trois attributions et revues croisées internes ; ambiguïté anglaise «endpoint» corrigée en «sample».
Guides FR/EN, tutoriel chapitre 56, navigation et CHANGELOG actualisés. Application `0.17.0-alpha.3` conservée.
Ce diagnostic décrit un calcul fictif, pas une erreur établie dans les observations. **L’impact sur les trois correspondances réelles reste inconnu.** Aucune identité, horloge ou sensibilité réelle validée, aucune propagation ou grande fouille.
Intégration par la PR nº 31 ; GitHub, référence distante et copies locales concordent à `cd583de`. Un audit réel éventuel demande une mission et un plan distincts ; aucun tag ou release automatique.

### Plan RC-BI-02, lot 2 — expliquer huit recettes sans changer leurs sources

Plan du 2 décembre 2026. Publier et vérifier avant les copies annotées.
But : aider à comprendre préparation, pilote et reproduction satellitaire, tout en préservant les empreintes des recettes historiques.

- [x] **RC2-01 — Préserver les originaux.** Coordinateur : huit sources au commit `db874af`, empreintes avant/après, copies de lecture sous `docs/code-bilingue/examples/`. Les fichiers `examples/` et `src/gar/` ne sont pas modifiés. Aucune analyse, donnée réelle, FITS, USB ou requête astronomique.
- [x] **RC2-02 — Relire et annoter à trois.** Agent moteur : `run_seestar_pilot.py`, `make_archive_demo.py`. Agent pipeline : `prepare_archive_pilot.py`, `prepare_seestar_series.py`, `copy_survey_worksets.py`. Agent galerie : `reproduce_series34.py`, `satellite_recipe/orbit.py`, `satellite_recipe/pipeline.py`. Tous les chemins désignent des copies sous `docs/code-bilingue/examples/` ; leurs originaux restent à `examples/`. Ajouter avis de lecture, docstrings et commentaires FR/EN utiles : rôle, unités, étapes, refus, provenance et limites. Aucune instruction, constante, import, chaîne affichée ou paramètre changé. Ni exécution/import des copies, commit, branche ou publication par les agents.
- [x] **RC2-03 — Vérifier les copies.** Coordinateur : étendre `docs/code-bilingue/annotation-index.json` avec les huit correspondances, sources/empreintes et statut de lecture seule. Le test existant `tests/test_bilingual_annotations.py` vérifie automatiquement chaque paire : origines exactes, fichiers LF, avis GPL et AST égal hors docstrings. Comparer toutes les sources exécutées au début du lot ; conserver inconnues et défauts éventuels en tâches distinctes, sans correction implicite.
- [x] **RC2-04 — Enseigner le parcours.** Actualiser les README des copies FR/EN, guide de revue FR/EN, chapitre 55 du tutoriel et suivi BILINGUISME. Schéma fictif bilingue `schema-recettes-commentees.svg`, avec descriptions. Expliquer pourquoi une copie se lit mais ne s’exécute pas, comment retrouver l’original et comparer une fonction. Aucune capture inventée ou compréhension enfant revendiquée.
- [x] **RC2-05 — Publier les preuves.** Contrôles adaptés des annotations et recettes concernées, sans rejouer les anciens essais réels. Reproduction des contrôles depuis un commit propre, revue croisée des commentaires, liens/licences/confidentialité. CHANGELOG et ROADMAP à jour, application `0.17.0-alpha.3` conservée. Publier les étapes, PR, intégration et contrôle distant/local ; aucun tag ou release. Les autres exemples/tests restent un prochain lot, sans prétendre toute la revue terminée. Vérifier le quota au point sûr.

Point séparé relevé pendant la revue : **RC-F2 — Diagnostiquer les échantillons des intervalles orbitaux.** Dans la recette satellitaire conservée, les écarts classés utilisent `valid`, alors que la dérivée et l’interpolation temporelle utilisent la série entière. Préparer un diagnostic fictif distinct des échantillons invalides/hors domaine et de leurs voisins, sans modifier le calcul historique ni réinterpréter les trois correspondances. Aucun impact réel établi. Publier son plan et ses critères avant une éventuelle expérimentation ; ne pas confondre masque de calcul numérique et sélection géométrique du segment.

Critère de fin : huit recettes relues avec explications bilingues fidèles, douze paires source/copie vérifiées au total et toutes les sources exécutées exactes. Les preuves AST ne qualifient ni les méthodes scientifiques ni la compréhension du public.

### Bilan RC-BI-02, lot 2 — huit recettes expliquées

Plan préalable `6fc3f74`, reproduction depuis le commit propre `3572036`.
Les huit copies de lecture portent 47 docstrings FR/EN, contre 16 dans leurs originaux. Le nombre de commentaires ne prouve pas leur compréhension.
Les 155 sources originales de l’application, recettes et tests restent exactes par rapport au commit de départ ; la copie principale conserve aussi ses empreintes initiales.
Une différence de fin de ligne d’un ancien test entre copies Git a été isolée, sans changer ce test : les comparaisons utilisent le bon état de chaque copie.

L’index garde les quatre moteurs initiaux et ajoute huit recettes, avec leur commit source propre.
**Douze contrôles de paires réussissent depuis la copie propre en 0,32 s** : empreintes, LF, GPL et instructions Python après retrait des docstrings.
La nouvelle commande exacte du guide est exécutée avec un interpréteur neuf et les dépendances locales préparées : 12 tests passent en 0,12 s.
Les quatre blocs des guides FR/EN restent identiques ; 72 cibles de liens présentes, schéma fictif rendu et inspecté. Aucune copie annotée n’est importée ou exécutée.
La suite scientifique déjà passée sur les mêmes sources originales n’est pas rejouée pour ces annotations documentaires.

Trois attributions et revues croisées internes : provenance/fictif, unités/temps/orbites et parcours pédagogique.
Une phrase trop forte sur la validité scientifique des références est corrigée en description des vérifications structurelles et d’empreintes.
Une ambiguïté sur le « code de cette copie » devient explicitement le chemin de la recette originale.
Le point RC-F2 est consigné séparément : dérivée et interpolation orbitale utilisent une série plus large que le classement. Aucun effet sur les résultats réels n’est établi et aucun calcul n’est changé.

Guide et README de lecture FR/EN, BILINGUISME, tutoriel chapitre 55 et CHANGELOG actualisés.
Les autres exemples/tests restent ouverts ; aucune revue exhaustive ou compréhension enfant certifiée.
Application `0.17.0-alpha.3` conservée, sans donnée réelle nouvelle, accès FITS/USB, requête astronomique ou ancien essai rejoué.
Intégration par la PR nº 30 ; GitHub, référence distante et copies locales concordent à `ec4dfa7`. Aucun tag ou release automatique.

### Plan BI-02, lot A — traduire les six pages d’entrée

Plan du 2 décembre 2026. Publier et vérifier ce plan avant la rédaction des miroirs anglais.
But : fournir les pages complètes d’accueil, installation, contribution, gouvernance, versions et licences en anglais.
Ce lot ne traduit pas encore tout ROADMAP, CHANGELOG, le journal scientifique ou les instructions AGENTS.

- [x] **BIA-01 — Figer le périmètre.** Sources françaises au commit `433505a` ; empreintes locales et liste des six paires. Conserver les états historiques datés. Les instructions de projet restent dans AGENTS.md ; leur traduction future ne crée pas une nouvelle autorité.
- [x] **BIA-02 — Traduire à trois.** Agent accueil : `README.en.md` ; agent installation : `INSTALL.en.md` ; agent règles : `CONTRIBUTING.en.md`, `GOVERNANCE.en.md`, `VERSIONING.en.md`, `LICENSE-NOTICE.en.md`. Lire sources complètes, guide de rédaction et glossaire. Conserver commandes, noms, identifiants, nombres, réserves, licences et titres officiels. Ne pas traduire les chaînes des commandes. Liens vers miroirs existants, français signalé sinon. Aucun commit, changement de branche ou publication par les agents.
- [x] **BIA-03 — Relier et expliquer.** Coordinateur : ajouter les six liens de langue réciproques dans les sources, créer `docs/LIRE-EN-DEUX-LANGUES.md` et miroir anglais, schéma bilingue fictif et chapitre 52 du tutoriel. Définir miroir, lien et copie ; montrer le choix d’une langue sans renommer de fichiers ou toucher aux données. Décrire résultat attendu et lien encore français.
- [x] **BIA-04 — Vérifier.** Comparer les blocs de commandes et identifiants des six paires, relire toutes leurs sections, liens locaux et images. Garder les avis officiels et droits de tiers exacts ; aucune nouvelle recherche normative, promesse de conformité ou validation enfant. Aucun changement Python, test scientifique, requête astronomique, FITS ou USB. Les tests déjà exécutés ne deviennent pas une validation de traduction. Reproduction des contrôles depuis une copie propre.
- [x] **BIA-05 — Publier le bilan.** Actualiser BILINGUISME FR/EN, CHANGELOG et ROADMAP avec les limites et la liste des miroirs. Garder l’inventaire daté existant inchangé. Version applicative `0.17.0-alpha.2` conservée pour ce lot documentaire. Revue, PR, intégration et comparaison GitHub/distant/local ; aucun tag ou release. Vérifier le quota à la fin et poursuivre seulement au-dessus du point d’arrêt convenu.

**Précision avant correction éditoriale.** INSTALL et GOVERNANCE présentent encore `0.16.0-alpha.1` comme version courante. Le coordinateur corrigera uniquement ces annonces actuelles en `0.17.0-alpha.2` / `0.17.0a2`, et précisera la conservation du code des anciennes recettes dans INSTALL. Les états historiques restent datés et inchangés. Les miroirs appliqueront ces mêmes corrections. Aucune instruction ou dépendance applicative modifiée.

La phrase actuelle de CONTRIBUTING précise aussi que les miroirs sont ajoutés par lots ; elle ne présente plus la documentation comme seulement française. La revue de traduction distingue une série sélectionnée d’une séance entière.

Critère de fin : six miroirs complets et reliés, commandes préservées, texte et droits relus, schéma décrit sans image et vérifications reproduites. Une aide encore française dans l’application demeure explicitement indiquée.

### Bilan BI-02, lot A

Plans préalables `c7facde` et `c7a1f0f` publiés avant rédaction/corrections. Six miroirs complets : README, INSTALL, CONTRIBUTING, GOVERNANCE, VERSIONING et LICENSE-NOTICE.
Six liens réciproques ajoutés. Guide de navigation FR/EN, schéma bilingue fictif inspecté et chapitre 52 du tutoriel.
Annonces de version courante corrigées ; constat du 28 novembre reformulé au passé pour préserver sa portée historique.
La contribution indique les traductions par lots. Les revues corrigent trois confusions série/séance, l’unité des cases réduites et la formulation des tests sur données fictives.

Reproduction depuis la copie propre `999225e` : 21 blocs de code identiques entre paires (8 accueil, 12 installation, 1 avis GPL), liens locaux et ancres vérifiés sans défaut, sources applicatives/tests/exemples/version inchangés.
Les paragraphes, résultats et réserves sont relus par le traducteur puis en revue croisée interne ; aucune relecture externe anglophone ou compréhension enfant évaluée.
Les anciennes commandes d’analyse ne sont pas rejouées pour cette traduction. Les cinq images de l’accueil sont partagées avec descriptions anglaises, sans nouveau média réel.
Les références officielles et COPYING restent intacts ; les inventaires datés ne sont pas réécrits.
Version applicative `0.17.0-alpha.2` conservée. Les autres MD, interfaces et supports scientifiques restent dans BI-02 à BI-05.
Intégration par la PR nº 27 ; GitHub, référence distante et copies locales concordent à `14df3d6`. Aucun tag ou release automatique.

### Plan RC-F1 / RC-BI-02, lot 1 — corriger puis expliquer le code

Plan du 2 décembre 2026, après l'inventaire intégré par la PR nº 25.
Publier et vérifier avant les nouveaux tests, corrections et commentaires.
Objectif : traiter le registre mal formé séparément, puis ajouter des explications utiles FR/EN aux modules existants.
Les calculs, profils, seuils, modèles, recettes et résultats historiques restent conservés.

- [x] **RC1-01 — Préserver.** Copier les 35 sources `src/gar/` et leurs empreintes dans un dossier local ignoré. Préserver les preuves précédentes. Aucun accès FITS réel, USB ou catalogue. Les anciennes signatures de reprise ne seront pas réécrites.
- [x] **RC1-02 — Corriger RC-F1.** Coordinateur : `archive_privacy.py`, `tests/test_archive_privacy.py` et tests CLI ciblés. Valider objet JSON, liste de racines et chaînes non vides avant usage ; accepter UTF-8 avec ou sans BOM. Refuser proprement les valeurs invalides. Conserver les règles des destinations autorisées et la résolution relative existante, sans modification automatique du registre privé.
- [x] **RC1-03 — Commenter à trois.** Agent moteur : `registration.py`, `astrometry.py`, `gaia_frames.py`, `moving.py`, `slow_moving.py`, `nearby_moving.py`. Agent pipeline : `inventory.py`, `workset.py`, `contracts.py`, `sessions.py`, `timing.py`, `wcs_audit.py`, `time_evidence.py`. Agent galerie : les neuf `*_reports.py`/`reports.py` existants et `archive_gallery.py`. Chacun modifie uniquement les commentaires/docstrings de ses fichiers ; aucune instruction, chaîne affichée, constante, branche, version, commit ou publication. Le coordinateur traite `cli.py`, `__init__.py`, `__main__.py` et les helpers de provenance, budget et déclarations de galerie. Les cinq modules récents déjà expliqués en FR/EN ne demandent pas d'ajouts mécaniques.
- [x] **RC1-04 — Prouver la conservation.** Comparer les AST avant/après en retirant seulement les docstrings pour chaque fichier commenté. RC-F1 et les versions sont des changements intentionnels distincts ; garder leur preuve séparée. Les unités, valeurs et chaînes des rapports restent identiques. Relire la qualité des explications : rôle, étapes, hypothèses, erreurs et limites ; ne pas commenter chaque ligne par répétition.
- [x] **RC1-05 — Vérifier et enseigner.** Tests fictifs rouges avant RC-F1, puis contrôles adaptés et suite complète après stabilisation des fichiers. Aucune édition des sources pendant les tests de reprise. Guide `docs/REVUE-CODE-BILINGUE.md` et miroir anglais, schéma fictif, tutoriel et Markdown concernés. Reproduction depuis commit propre ; aucun test de compréhension enfant ou conformité complète revendiqué.
- [x] **RC1-06 — Versionner et publier.** Nouvelle préversion de la cible existante : `0.17.0-alpha.2`, équivalent `0.17.0a2`, dans les trois valeurs canoniques. Correction compatible et explications bilingues, sans nouveau moteur ni changement de seuil. Les nouvelles empreintes et version refusent les anciennes reprises : conserver leur code et leurs résultats, ou créer une nouvelle sortie. Revue, PR, intégration et vérification distante/locale. Aucun tag ou release automatique.

**Attributions détaillées galerie.** `reports.py`, `session_reports.py`, `timing_reports.py`, `wcs_reports.py`, `time_evidence_reports.py`, `registration_reports.py`, `gaia_frames_reports.py`, `astrometry_reports.py`, `moving_reports.py`, `archive_gallery.py`.
**Helpers du coordinateur.** `archive_provenance.py`, `archive_load_budget.py`, `archive_gallery_integrity.py` ; `archive_privacy.py` porte seulement RC-F1 et ses explications utiles.
**Critère de fin.** Erreurs de configuration maîtrisées, explications révisées dans les fichiers attribués, AST conservés pour commentaires seuls, tests adaptés réussis, sources et versions cohérentes. Le chantier des exemples/tests et la traduction de tous les MD restent distincts. Contrôler le quota entre étapes et s'arrêter au premier point sûr à 75 % restant ou moins.

**Complément après vérification, publié avant adaptation.** La suite complète conserve son échec initial : 810 tests passent, 60 échouent et 205 montages échouent. Les recettes historiques vérifient les octets de `registration.py`, `moving.py`, `moving_reports.py` et `slow_moving.py`, pas seulement leurs instructions. Leurs empreintes ne seront pas remplacées pour faire passer les tests. Conserver les versions commentées dans `docs/code-bilingue/`, avec guide de lecture FR/EN et empreintes de correspondance ; restaurer exactement les quatre sources exécutées depuis la sauvegarde. Les copies expliquées ne sont pas importées par l'application. Vérifier AST des copies et octets des originaux, puis rejouer la suite. Le coordinateur conserve les preuves du premier essai et les anciens résultats. Cette exception documente des moteurs gelés ; elle ne prétend pas que tous les fichiers exécutés portent des commentaires bilingues.

Le coordinateur ajoutera `tests/test_bilingual_annotations.py` avant la livraison : contrôler les empreintes et l'égalité des instructions des quatre copies, sans les importer. Les sources Python de lecture suivent aussi les fins de ligne LF du dépôt. Ce contrôle empêche une copie pédagogique de dériver des moteurs gelés.

### Bilan RC-F1 / RC-BI-02, lot 1

Plans préalables publiés `38a0990`, `0edea2c` et `3ccd853` ; code reproduit depuis `67ad1d1`.
Correctif du registre séparé dans `f89b289` : seize tests ciblés échouent avant correction ; 36 tests du registre et de la CLI passent ensuite.
La revue des 35 modules conserve 24 changements de commentaires seuls, un correctif du registre, un changement de version avec commentaires et neuf sources inchangées.
Les docstrings des sources exécutées passent de 111 à 188 et leurs commentaires de 280 à 429 ; ces comptes ne prouvent pas leur qualité pédagogique.
Les quatre copies de lecture contiennent 27 docstrings et 44 commentaires, sans remplacer leurs originaux gelés.
Les instructions Python restent égales hors changements intentionnels déclarés. Les quatre sources historiques restent identiques octet par octet.
La [preuve détaillée](docs/i18n/review-code-lot1.json) garde empreintes et portée ; elle ne démontre pas une équivalence observable totale des docstrings.

Après restauration des moteurs gelés : 1 075 tests passent dans le dossier de travail.
Depuis la copie propre `67ad1d1`, **1 079 tests passent en 349,85 s**, dont quatre nouveaux contrôles des copies annotées.
Les quatre avertissements concernent les FITS fictifs tronqués des tests de refus.
Le paquet hors ligne `0.17.0a2` contient les 35 sources attendues, identiques à celles vérifiées ; les copies de lecture restent hors du paquet exécuté.
Les trois blocs PowerShell identiques des guides FR/EN sont exécutés avec le paquet installé dans un exercice neuf : version attendue, refus JSON maîtrisé, code 1 et aucune galerie créée.
Une première lecture du paquet échoue sur les permissions locales du processus restreint ; l'exercice repris avec les droits du processus créateur réussit.

Trois relectures internes : moteurs/empreintes, registre/provenance/ressources et guide FR/EN/liens. Aucun blocage relevé ; aucune validation scientifique indépendante ni essai de compréhension enfant revendiqué.
Tutoriel chapitre 51, schéma fictif et guides FR/EN actualisés. Aucun accès USB, nouvelle observation, requête astronomique, seuil changé ou résultat réel publié.
RC-BI-02 reste ouvert pour les exemples/tests ; BI-02 pour la traduction des pages existantes.
Publication et intégration par la PR nº 26, `main` GitHub/distant/local vérifié à `433505a`. Aucun tag ou release automatique.

### Plan BI-01 / RC-BI-01 — inventorier avant de traduire et commenter

Plan du 2 décembre 2026. Publier et vérifier avant les nouveaux scripts et fichiers d'inventaire.
Objectif : connaître la portée réelle et organiser des lots vérifiables de traduction et de commentaires utiles FR/EN.
Cette étape ne prétend pas traduire tout le dépôt ou terminer sa revue de code.

- [x] **BIR-01 — Recenser.** Utiliser seulement les fichiers suivis par Git et les sources publiques locales. Recenser Markdown, Python, schémas, manuscrit et autres supports de texte ; distinguer les médias binaires et fichiers machine. Aucun FITS décodé, archive privée lue, USB ou requête astronomique.
- [x] **BIR-02 — Fixer la convention.** Conserver tous les chemins français existants. Cibles anglaises : `README.en.md` et autres racines `*.en.md`, `docs/en/` en miroir sous docs, `README.en.md` voisin pour les exemples. Conserver les textes légaux officiels, identifiants, clés JSON, commandes, unités et valeurs. Une traduction doit garder résultats et réserves, avec liens réciproques.
- [x] **BIR-03 — Établir le glossaire.** Guide `docs/BILINGUISME.md` et miroir anglais, avec termes FR/EN et sens scientifiques. Distinguer pose/exposition, recalage/empilement, proposition/identification et heure déclarée/qualifiée. L'objectif dès 10 ans et les références de rédaction restent appliqués sans certification annoncée.
- [x] **BIR-04 — Réviser à trois.** Agent moteur : relire les familles de moteurs et recalage, fichier attribué `docs/i18n/review-core.json`. Agent pipeline : inventaire, provenance, CLI et tests associés, `docs/i18n/review-pipeline.json`. Agent galerie : documents, schémas, légendes et supports, `docs/i18n/review-documents.json`. Chacun écrit uniquement son relevé, sans modifier code, traductions ou résultats ; aucun commit/branche/publication par agent. Le coordinateur garde génération, glossaire, intégration et publication.
- [x] **BIR-05 — Produire un relevé reproductible.** Coordinateur : `examples/audit_bilingual_inventory.py`, `tests/test_bilingual_inventory.py` et `docs/i18n/inventory.json`. Relevé daté et lié à un commit, chemins relatifs seulement. Compter docstrings/commentaires et repères FR/EN par analyse statique, sans exécuter les sources. Un repère FR/EN ne démontre pas une traduction complète ou correcte. Les absences restent du travail prévu, pas un faux succès.
- [x] **BIR-06 — Vérifier et publier.** Vérifier portée, noms, liens, parité des glossaires, non-exécution et licences. Ajouter tutoriel illustré, bilan et prochains lots dans ROADMAP. Reproduire l'inventaire depuis un commit propre puis intégrer par PR. Aucune modification applicative ou SemVer dans cet inventaire préparatoire ; `0.17.0-alpha.1` conservée. Planifier les commentaires effectifs et leurs comparaisons de structure avant le lot suivant.

**Critère de fin.** Chaque support public retenu a une catégorie et une décision explicite ; les tâches restantes ne sont pas présentées comme terminées.
ROADMAP reste le suivi des tâches. L'inventaire est un état de repérage, pas un second système de gestion ou une certification linguistique.
Les anciens rapports et sources scientifiques restent conservés. Les réserves de ressources et le quota sont contrôlés entre étapes.

Constats à traiter dans des lots distincts, sans les corriger pendant cet inventaire :
- [x] **RC-F1 — Registre privé mal formé.** Valider le type du JSON et de la liste de racines avant leur lecture dans `private_root`, avec message maîtrisé et tests fictifs. Aucun élargissement des destinations autorisées.
- [ ] **BI-G1 — Harmoniser les termes existants.** Revoir notamment *exposure* utilisé pour « pose » dans les anciens guides anglais, selon le contexte. Le glossaire distingue `frame` et `exposure` sans changer commandes, données ou résultats.
  Révision R37 : [R37-H019 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h019).

### Bilan BI-01 / RC-BI-01 — premier inventaire et glossaire

Plan `8584e0e` publié et vérifié avant le relevé et le nouvel outil.
Le relevé manuel conserve son instantané initial : 73 Markdown, six paires présentes et 61 documents français sans miroir.
Trois agents fournissent des revues ciblées, avec fichiers et limites : moteur, pipeline et documents/supports.
Le relevé automatique depuis **`e7de058`** contient **404 supports retenus**, dont **75 Markdown**, **151 fichiers Python** et **33 SVG**.
Il inclut les nouveaux guides et outils ; ses sept paires présentes ne sont pas sept traductions certifiées.
Les 61 miroirs manquants restent à produire. Les messages et aides dans le code doivent encore être détaillés avant localisation.
BI-01 reste donc partiellement ouverte ; RC-BI-01 cartographie les modules, exemples, tests et priorités, sans déclarer toute leur revue terminée.

Le glossaire contient 28 couples FR/EN et leurs distinctions scientifiques. Les chemins existants et l'exception Seestar sont conservés.
Le guide et son miroir anglais décrivent les limites : marqueurs et présence de fichier ne prouvent ni qualité, ni équivalence.
La source légale officielle reste intacte. Les données et médias binaires ne sont pas lus par le relevé ; leurs légendes seront traitées séparément.
Le recensement ignore les dossiers privés, y compris un fichier suivi de force. Les liens et jonctions sont refusés avant lecture.
L'outil n'exécute pas les sources, ne parcourt pas l'archive et ne certifie pas la propreté de la copie de travail.

Depuis le commit propre **`e7de058`**, les **21 tests fictifs passent en 2,11 s**.
Les deux inventaires produits depuis ce même commit sont identiques octet pour octet.
Les commandes exactes du guide fonctionnent aussi avec un Python neuf sans dépendance ni téléchargement.
Le glossaire, deux blocs PowerShell FR/EN, schéma, licences et liens sont contrôlés ; les sources applicatives restent inchangées.
Version `0.17.0-alpha.1` conservée, sans tag ou release. Aucun USB, donnée privée ou requête astronomique.

Les prochaines étapes sont la correction isolée RC-F1, puis les commentaires FR/EN par lots et la traduction des pages d'entrée.
Les calculs, seuils et anciens résultats restent gelés. Les futurs changements de commentaires auront de nouvelles empreintes et peuvent refuser d'anciennes reprises.

Demande du mainteneur du 2 décembre 2026 : ajouter le chantier de rendre tout le projet bilingue, y compris tous les Markdown, la documentation et le tutoriel.
Ce chantier transversal complète la reprise. Son ajout ne déclare pas les traductions déjà réalisées.

- [ ] **BI-01 — Inventorier et organiser.** Recenser tous les documents, messages, aides, galeries, légendes, textes de remplacement et ressources distribuées. Définir un glossaire FR/EN et une arborescence stable, avec liens réciproques de langue. Conserver les liens français existants ; prévoir `README.en.md` et une documentation anglaise en miroir dans `docs/en/`.
  Révision R37 : [R37-H020 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h020).
- [ ] **BI-02 — Traduire les Markdown.** Couvrir README, ROADMAP, installation, contribution, gouvernance, sécurité, versions, journal des changements, contrats et guides. Distinguer les états courants et les historiques datés. Expliquer les textes légaux dans les deux langues tout en conservant leur version officielle de référence.
  Révision R37 : [R37-H021 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h021).
- [ ] **BI-03 — Traduire le parcours complet.** Fournir tutoriel et démarrage depuis zéro en FR/EN, avec mêmes étapes, commandes, résultats attendus, erreurs et limites. Appliquer les normes de rédaction du projet et l'objectif pédagogique dès 10 ans dans les deux versions, sans certification ou essai utilisateur inventé.
  Révision R37 : [R37-H022 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h022).
- [ ] **BI-04 — Localiser l'application.** Prévoir le choix de langue pour aides, messages d'erreur, rapports lisibles, galeries, boutons et libellés. Conserver identifiants techniques, commandes, mots-clés FITS et clés des formats machine ; documenter leur sens dans les deux langues. Fixer le contrat et la version SemVer avant toute modification publique.
  Révision R37 : [R37-H023 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h023).
- [ ] **BI-05 — Adapter les images et publications.** Produire légendes, descriptions et alternatives textuelles FR/EN. Adapter les schémas depuis leurs sources et garder les valeurs identiques. Les captures restent authentiques ; une capture française peut recevoir une description anglaise. Prévoir les articles, résumés, exemples et contenus communautaires, avec résultats et réserves scientifiques équivalents.
  Révision R37 : [R37-H024 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h024).
- [ ] **BI-06 — Maintenir la parité.** Relier les versions linguistiques et suivre la dernière synchronisation. Vérifier les liens, les commandes et l'équivalence des nombres, unités, statuts et limites. Prévoir des contrôles de traduction manquante et une revue humaine linguistique lorsque disponible, sans la présenter comme déjà faite.
  Révision R37 : [R37-H025 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h025).

Le déploiement sera planifié et publié par lots, avec documentation illustrée et vérifications adaptées.
La préparation des traductions peut suivre C5 ; elle ne doit pas masquer les corrections ou la préparation scientifique encore nécessaires.

## Revue du code et commentaires pédagogiques bilingues

Demande complémentaire du mainteneur du 2 décembre 2026 : réviser le code et le commenter le plus possible en français et en anglais.

- [x] **RC-BI-01 — Cartographier la revue.** Recenser modules, exemples et tests ; prioriser provenance, accès aux copies, ressources, reprises, détection, identification et galerie. Garder une liste de fichiers relus, commentaires ajoutés, défauts trouvés et vérifications.
- [ ] **RC-BI-02 — Expliquer les modules et fonctions.** Ajouter des docstrings et commentaires FR/EN détaillés : objectif, entrées/sorties, unités, repères, hypothèses, étapes difficiles, erreurs, invariants et limites scientifiques. Les exemples et les tests expliquent aussi ce qu'ils prouvent et ce qu'ils ne prouvent pas.
  Révision R37 : [R37-H026 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h026).
- [ ] **RC-BI-03 — Préserver le comportement.** Séparer annotations et corrections fonctionnelles. Une correction découverte reçoit son plan et ses tests de non-régression avant intégration. Préserver les résultats et les recettes historiques ; identifier tout changement d'empreinte de source et l'effet sur la reprise. Conserver une trace lisible des états gelés.
  Révision R37 : [R37-H027 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h027).
- [ ] **RC-BI-04 — Vérifier et publier.** Contrôler l'équivalence des commentaires FR/EN, les noms du glossaire, les avis GPL et les tests adaptés. Publier les avancées par étapes, avec statut clair. Une revue par agent reste interne et ne constitue pas une validation scientifique indépendante.
  Révision R37 : [R37-H028 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h028).

Application immédiate sur C4 : enrichir les commentaires du nouveau diagnostic autonome et documenter en FR/EN la portée de son insertion locale.
Cette annotation ne modifie aucune association, position, seuil ou score. La généralisation à tous les fichiers reste le chantier suivi ci-dessus.

### Bilan R29-C4

Plan initial **`7205057`** publié et vérifié avant tests et code ; les nouveaux chantiers bilingues sont planifiés dans **`4f5d68f`** avant les annotations correspondantes.
Deux tests rouges documentent l'absence du diagnostic dans les profils point et diffus. Le passage court reste manqué après ajout du diagnostic.
La borne exacte de 50 s reste inclusive, avec ou sans décalage d'origine des temps.
Huit comparaisons avec le moteur préservé donnent des candidats, scores, nombres d'hypothèses et diagnostics antérieurs identiques ; les profils sont égaux.
La revue interne ne relève aucun défaut bloquant dans ce périmètre.
Les **255 tests fictifs locaux passent en 6,81 s**, dont 24 tests du diagnostic autonome.
Les trois avertissements d'en-têtes tronqués sont ceux des tests négatifs C2, conservés.
Le guide FR/EN utilise le même exemple, les mêmes nombres et les mêmes limites ; schéma et commentaires du nouveau composant bilingues.
L'intégration locale est fournie en patch, appliqué à des copies des deux fichiers préservés et contrôlé par empreintes.
Reproduction depuis le commit propre **`a9223ec`** : **106 tests publics C1 à C4 réussis en 0,33 s**, exemple isolé au code 0.
Les effectifs publics/locaux se recouvrent. Dix-sept autres fichiers du travail inachevé restent intacts.
Les liens FR/EN, le schéma, les licences et les versions sont vérifiés. Les derniers changements après reproduction concernent seulement les Markdown.

| Phase | Travail | Livrables et critère de sortie |
|---|---|---|
| 0 — Fondation | Identité, GPL, documentation, gouvernance, dépôt public | Base relue, titulaire identifié, première publication publique |
| 1 — Inventaire local | Parcours récursif en lecture seule, HDU, métadonnées, empreintes, regroupement des séances | CSV/JSON et rapport d’anomalies ; aucun fichier perdu silencieusement ; originaux inchangés |
| 2 — Qualification du pilote | Temps, géométrie, WCS, Bayer, calibrations, alignement et diagnostics | Rapport reproductible sur une séance de 30 à plus de 60 min ; preuves et décisions d’aptitude par usage |
| 3 — Objets mobiles | [Fouille des archives et tracking](#tracking-des-objets-mobiles), recherches complémentaires et identification | Couverture documentée ; récupération et fausses alertes mesurées ; galerie de candidats revus humainement |
| 4 — Photométrie | Comparaisons, étoile de contrôle, mesures natives, incertitudes | Courbes instrumentales reproductibles ; calibration et limites documentées |
| 5 — Passerelles | AAVSO Extended/WebObs, MPC ADES, ALCDEF | Exports locaux vérifiés contre spécifications identifiées ; aucune soumission automatique |
| 6 — Distribution | Paquet portable Windows, audit complet, ergonomie | Essai hors ligne sur compte standard vierge, licences et source correspondante fournis |

## Tracking des objets mobiles

Orientation du 18 novembre 2026, à la demande du mainteneur. **État : planification.**
L'objectif est de fouiller le grand ensemble de FITS pour retrouver des passages restés inaperçus.
Il comprend les astéroïdes, les comètes et les satellites artificiels détectables dans ces images.
Le **tracking** consiste ici à relier les positions d'un objet au fil des poses.
Une **pose** est une image prise pendant une exposition. Un **candidat** est une proposition à vérifier.

La fouille devra exploiter toutes les poses admissibles des séances, au-delà des échantillons de huit images déjà étudiés.
Elle recherchera des objets connus et conservera les signaux inexpliqués. Un signal sans identification ne sera pas déclaré nouveau.
Les limites du profil expérimental actuel ne définissent pas les capacités physiques du Seestar.

![Schéma conceptuel de la fouille planifiée : copies, séances, recherches complémentaires, revue des candidats, références et bilan](docs/images/schema-tracking-archives.svg)

**Lire sans image.** Les copies sont regroupées en séances et évaluées selon l'usage possible.
Plusieurs recherches proposent des candidats. Leurs images et déplacements sont revus, puis comparés aux références disponibles.
Le bilan indique ce qui a été examiné, trouvé, refusé ou laissé incertain.
Ce schéma représente le travail prévu. Il n'est pas une capture d'écran ou un résultat de détection.

### Recherches complémentaires à prévoir

La **cadence** décrit les intervalles entre les poses. Les recherches devront tenir compte de la cadence et des durées réelles.
Une **différence d'images** compare des images alignées pour faire ressortir leurs changements.

| Signal | Recherche prévue | Point de vigilance |
|---|---|---|
| Point mobile, notamment astéroïde | Détecter les points après alignement stellaire et relier leurs positions entre poses. | Couvrir plusieurs vitesses ; distinguer déplacement, bruit et défaut du capteur. |
| Condensation diffuse mobile, notamment comète | Chercher aussi des formes étendues et suivre leur repère central apparent. | Une forme diffuse ne répond pas forcément aux critères d'un détecteur d'étoiles. |
| Traînée dans une pose | Détecter les segments, examiner leur structure et les images voisines. | Une trace isolée peut rester candidate ; satellite, avion et artefact doivent être distingués. |
| Objet trop faible sur chaque pose | Décaler et additionner les images selon plusieurs déplacements supposés, méthode dite *shift-and-stack*. | Extension ultérieure : mesurer le coût, les fausses alertes et les objets manqués avant généralisation. |

Ces méthodes sont des pistes à évaluer sur les données Seestar, sans garantie de performance transférable depuis un autre instrument.
Les [références du tracking](docs/SOURCES.md#fouille-des-archives-et-tracking) décrivent des méthodes existantes, pas une installation ou intégration déjà réalisée.

### Tâches et critères de sortie

- [ ] **TR-01 — Comptabiliser toute l'archive.** Partir des manifestes locaux existants et distinguer poses individuelles, empilements, autres images et doublons. Produire un état par fichier : analysé, partiellement exploitable, à préparer ou refusé, avec sa raison. Aucun fichier ne doit disparaître silencieusement du bilan.
  Révision R37 : [R37-H029 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h029).
- [x] **TR-02 — Protéger les données.** Réutiliser les copies vérifiées et copier seulement les chemins explicitement sélectionnés depuis les manifestes, si nécessaire. Garder les supports en lecture seule, sans parcours ou écriture non autorisés. Conserver les empreintes, la provenance et les inconnues historiques ; analyser uniquement les copies locales.
  Révision R37 : [R37-H030 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h030).
- [ ] **TR-03 — Évaluer l'usage possible de chaque série.** Séparer repérage exploratoire, mesure relative, identification et mesure scientifique qualifiée. Une heure incertaine peut limiter l'identification sans exclure automatiquement tout examen des pixels. Quantifier les différences de métadonnées de site et leur effet selon l'usage. Documenter toute nouvelle règle sans modifier les en-têtes, les critères ou décisions historiques.
  Révision R37 : [R37-H031 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h031).
- [ ] **TR-04 — Préparer les images comparables.** Contrôler dimensions, Bayer, saturation, masque, fond et forme des étoiles. Aligner les étoiles avec des contrôles réservés et conserver les transformations. Évaluer les différences d'images en vérifiant que la référence ne supprime pas les objets lents. Garder les pixels et coordonnées d'origine pour les mesures ; réserver les images rééchantillonnées à l'affichage lorsque le contrat l'exige.
  Révision R37 : [R37-H032 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h032).
- [x] **TR-05 — Définir les profils de points et de comètes.** Fixer des domaines de vitesse, de forme et de support temporel adaptés aux familles recherchées. Conserver l'ancien moteur et le seuil de luminosité actuel pour les comparaisons prévues. Chaque profil supplémentaire devra avoir son plan, ses critères et ses tests distincts. Aucun réglage après examen du jeu réservé pour faire disparaître un échec.
  Révision R37 : [R37-H033 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h033).
- [ ] **TR-06 — Examiner les séances complètes.** Employer des fenêtres temporelles adaptées aux poses disponibles, avec recouvrement documenté lorsque nécessaire. Réconcilier les poses utilisées, les intervalles et les zones de champ réellement examinées. Traiter les doublons de candidatures entre fenêtres ou profils sans les compter comme des objets distincts. Conserver les passages courts et les cas sans association comme incertains lorsqu'ils restent plausibles.
  Révision R37 : [R37-H034 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h034).
- [ ] **TR-07 — Ajouter la recherche de traînées.** Détecter les segments dans les poses individuelles, mesurer leur orientation et leur longueur, puis examiner les images voisines. Garder une fiche par trace et les motifs de rejet ou de doute. Ne pas imposer à ces traces les mêmes conditions temporelles qu'aux mobiles lents. Évaluer séparément satellites, avions, rayons cosmiques et défauts d'image.
  Révision R37 : [R37-H035 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h035).
- [ ] **TR-08 — Évaluer les objets faibles.** Tester le décalage et l'addition sur une grille de déplacements avant son éventuelle intégration. Mesurer récupération, fausses alertes, consommation mémoire et temps de calcul. Limiter explicitement le domaine essayé ; ne pas promettre une récupération sous tous les niveaux de bruit. Cette extension suit la validation du premier pilote de fouille.
  Révision R37 : [R37-H036 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h036).
- [x] **TR-09 — Produire une galerie locale de candidats.** Fournir vignettes originales, vues alignées pour affichage et GIF lorsque plusieurs poses montrent le passage. Ajouter un équivalent fixe et textuel aux animations. Inclure positions, heures déclarées, déplacement mesuré, incertitudes ou limites, profil utilisé, raisons d'intérêt ou de doute et liens vers les fichiers locaux d'origine.
  Révision R37 : [R37-H037 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h037).
- [ ] **TR-10 — Confronter les candidats aux références.** Prévoir les recherches de petits corps par champ et date, puis la comparaison de plusieurs positions et mouvements. Pour les satellites, employer des éléments orbitaux proches de la date des photos et un modèle de propagation adapté. Contrôler temps, position d'observation, géométrie et limites des catalogues. Mettre les réponses en cache localement. Toute requête externe devra respecter son autorisation précise ; celle du lot 28 ne couvre pas de nouveaux champs, sites ou dates.
  Révision R37 : [R37-H038 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h038).
- [ ] **TR-11 — Revoir les propositions et conserver les statuts.** Distinguer artefact probable, candidat à revoir, correspondance plausible, identification étayée et non identifié. Vérifier les défauts du capteur, résidus d'étoiles, nuages, saturation et autres causes possibles. Un score interne ne devient pas une probabilité de fiabilité sans calibration. Aucun candidat non associé ne sera automatiquement déclaré faux ou nouveau ; aucune annonce ou soumission automatique.
  Révision R37 : [R37-H039 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h039).
- [ ] **TR-12 — Mesurer la couverture et les manques.** Utiliser des objets réels connus et des ajouts artificiels distincts sur copies ou dérivés autorisés. Séparer données de développement et validation réservée ; figer les critères avant cette validation. Rapporter récupération, manques, indisponibilités et fausses alertes selon vitesse, intensité, forme et conditions du fond. Une intensité relative au bruit ne sera pas appelée magnitude calibrée. Les résultats fictifs ne remplaceront pas un contrôle positif naturel.
  Révision R37 : [R37-H040 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h040).
- [ ] **TR-13 — Passer au traitement par lots.** Prévoir mémoire bornée, résultats intermédiaires vérifiés, progression sauvegardée et reprise après arrêt. Réutiliser les calculs compatibles et les références en cache. Mesurer le coût sur un lot représentatif avant de choisir le parallélisme de calcul ou une accélération matérielle. Ne pas annoncer une durée pour toute l'archive sans ces mesures. Aucun catalogue ou candidat ne sera tronqué silencieusement pour respecter une limite de calcul.
  Révision R37 : [R37-H041 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h041).
- [ ] **TR-14 — Livrer le bilan de fouille.** Réconcilier chaque fichier avec son état et chaque profil avec son domaine examiné. Fournir la galerie, les références, les paramètres et versions nécessaires à la reproduction. Présenter les domaines non couverts et les raisons des exclusions. Un résultat sans candidat portera sur ce domaine mesuré ; il ne prouvera pas l'absence de tout mobile dans l'archive.
  Révision R37 : [R37-H042 — À faire](docs/roadmap/TASK-REVIEW.md#r37-h042).

### Jalons de déploiement

| Jalon | Livrable attendu | Passage au suivant |
|---|---|---|
| T1 — Une séance complète connue | Examiner la séance contenant une comète connue, produire des vues lisibles et mesurer le déplacement en pixels. Évaluer ensuite le profil automatique adapté. | Montrer un mouvement réel mesurable, conserver les contrôles et documenter récupération ou échec. Aucun succès n'est présumé. |
| T2 — Plusieurs séries distinctes | Tester des champs, cadences et conditions variés, avec points mobiles et traînées si des cas sont disponibles. | Résultats reproductibles, données réservées distinctes et coûts mesurés ; aucun réglage opportuniste sur ces résultats. |
| T3 — Première fouille de l'archive | Déployer progressivement les recherches validées, avec reprise et galerie consultable. | Chaque fichier et chaque domaine de recherche ont un état explicite ; les candidats sont revus et les inconnues conservées. |
| T4 — Recherche plus profonde | Étendre les domaines ou la recherche d'objets faibles après évaluation séparée. | Publier les gains et pertes mesurés, les coûts et les nouvelles limites, sans effacer les bilans précédents. |

Le premier livrable visé est donc une **séance complète avec galerie et déplacement mesuré**, puis une généralisation progressive.
Ces jalons ne portent pas de date promise. Ils ne constituent pas des fonctionnalités déjà livrées.
Chaque lot d'implémentation fera l'objet d'un plan committé et publié avant son code, avec SemVer et Markdown actualisés.
Le [tutoriel](docs/TUTORIEL.md#37-planifier-la-fouille-et-le-tracking-des-archives) conserve une explication illustrée de cette orientation.

## Lot 29 — fouille automatique et résultats exploratoires

Plan du 18 novembre 2026. Mandat autonome du mainteneur avec trois agents.
**État initial : à réaliser après publication de ce plan.** Ce lot met en œuvre les tâches TR, sans présumer leur validation scientifique.

**État courant, 28 novembre 2026 : reprise par la revue décrite en tête de cette feuille de route.** Les travaux locaux ne constituent pas encore une livraison.

L'inventaire local compte 20 678 fichiers, dont 20 317 poses candidates. Les copies existantes contiennent 63 poses distinctes et un empilement.
L'archive représente environ 86,5 Go ; le disque local ne dispose initialement que d'environ 7 Go libres.
Le traitement doit donc annoncer sa couverture réelle et limiter son espace de travail. Aucune copie générale sans budget mesuré.

| Étape | Travail et critère de fin | Responsable et fichiers |
|---|---|---|
| A29-01 | Accepter les deux formats d'inventaire locaux ; donner un état à chaque fichier, y compris sans copie. Garder provenance, empreintes, doublons et raisons. | Agent pipeline : `src/gar/archive_survey.py`, `tests/test_archive_survey.py` |
| A29-02 | Grouper pour le repérage sans assimiler les heures déclarées à une horloge qualifiée. Parcourir les fenêtres recouvrantes, leur dernière pose et les séries courtes. | Agent pipeline, mêmes fichiers |
| A29-03 | Ajouter un moteur distinct : points, formes diffuses, segments et addition décalée sur grille explicite. Fixer les paramètres avant les essais réservés. | Agent moteur : `src/gar/archive_detection.py`, `tests/test_archive_detection.py` |
| A29-04 | Aligner avec étoiles de contrôle réservées ; conserver modèles, masques, zone commune et coordonnées natives. Documenter les recherches refusées ou partielles. | Coordinateur : `src/gar/archive_processing.py`, `tests/test_archive_processing.py` |
| A29-05 | Produire une galerie locale : vues fixes, GIF utiles, mesures, temps déclarés, motifs, fichiers et statut. Aucune identification depuis le seul nom du dossier. | Agent galerie : `src/gar/archive_gallery.py`, `tests/test_archive_gallery.py`, `examples/make_archive_demo.py` |
| A29-06 | Sauvegarder après chaque fenêtre, vérifier les résultats repris et refuser une reprise incompatible. Dédupliquer les occurrences sans confondre profils et objets. | Agent pipeline ; revue du coordinateur |
| A29-07 | Comparer aux références locales puis, selon l'autorisation reçue, au JPL : seulement dates/heures et coordonnées célestes, calcul géocentrique, aucun lieu terrestre ou FITS transmis. Conserver les limites d'identification et l'absence éventuelle d'éléments orbitaux historiques de satellites. | Coordinateur : `src/gar/archive_identification.py`, tests associés et recettes privées |
| A29-08 | Mesurer récupération et fausses alertes sur des exemples fictifs distincts, puis rechercher des passages dans toutes les copies réelles admissibles. Relever coûts, limites et refus ; aucun réglage pour effacer un échec réservé. | Trois agents puis revue intégrée du coordinateur |
| A29-09 | Si des copies supplémentaires sont nécessaires et accessibles, sélectionner leurs chemins depuis les manifestes existants. Lecture seule des originaux, empreintes avant/après, analyse locale ; budget mémoire/disque explicite. | Coordinateur uniquement ; aucune exploration récursive du support |
| A29-10 | Livrer commande documentée, bilan exhaustif des états, galerie réelle privée, démonstration publique fictive et tutoriel illustré. Faire les vérifications adaptées et publier par PR. | Coordinateur : CLI, contrats, README, INSTALL, tutoriel, sources, validation, changelog et versions |

**Paramètres prévus.** Ancien moteur, anciens seuils, recettes et résultats restent intacts. Le nouveau profil de points garde le seuil 5σ.
Le profil diffus emploie 5 fois le bruit après lissage ; cette autre statistique ne promet pas la même sensibilité ou le même taux de fausses alertes.
Les associations exploratoires admettent au moins trois poses, un déplacement d'au moins 1,5 pixel réduit et des vitesses de 0,0001 à 0,15 pixel réduit par seconde déclarée.
Les plafonds de calcul provoquent un état partiel ou un refus explicite, jamais un faux résultat complet sans candidat.
L'addition décalée reste bornée par une grille indiquée et un budget mesuré ; elle ne couvre pas tous les mouvements possibles.

**Livraison visée.** Fonctionnalité additive expérimentale : `0.17.0-alpha.1`, équivalent Python `0.17.0a1`.
Les formats auront un contrat distinct ; aucun ancien rapport ne sera réécrit. Aucun tag ou release ne sera créé automatiquement.
Les nouveaux médias réels et les réponses des services restent privés dans `local/` ; seules les illustrations fictives sont publiques.
Le coordinateur publie ce plan avant le code, puis attribue des fichiers distincts aux agents et vérifie l'intégration.

**Extension de stockage autorisée le 18 novembre.** Le mainteneur propose aussi D:, avec environ 24 Go libres mesurés.
Un dossier de travail privé dédié peut y recevoir des copies et rapports. Garder une réserve de 3 Go et mesurer le coût avant généralisation.
Les fichiers déjà présents sur D: ne doivent être ni déplacés ni supprimés. Les traitements restent sur des copies vérifiées.

**Sous-étape ajoutée avant son code — recalage exploratoire distinct.** Le premier essai de développement sur les copies de comète conserve un refus strict : trop peu d'étoiles de contrôle.
Ajouter une option séparée, désactivée par défaut, avec au moins trois associations d'ajustement et une de contrôle, résidu maximal de contrôle à 1,5 pixel natif.
Ce contrôle faible ne valide ni toute la surface ni l'astrométrie absolue. Les domaines restent partiels et les candidats demandent une revue.
Conserver le résultat strict, ses critères et les paramètres de luminosité. Vérifier ce nouveau mode sur données fictives avant le prochain essai réel.

**Sous-étape de généralisation sur disque limité.** Traiter les groupes inventoriés l'un après l'autre dans le nouveau dossier dédié de D:.
Copier leurs seuls chemins manifestés, vérifier les empreintes, analyser localement et conserver rapports, en-têtes et galerie.
Après succès et vérification, les seules copies temporaires créées par ce traitement peuvent être libérées, avec leur liste et leurs empreintes conservées.
Un groupe interrompu garde ses copies pour reprise. Ne supprimer aucun original, copie antérieure ou autre fichier du disque.
Le bilan final distingue copie conservée, copie temporaire libérée, fichier refusé et fichier indisponible ; la reproduction exige parfois une nouvelle copie.

**Génération visuelle et recherche profonde.** Les premiers bancs figés produisent de nombreuses propositions, surtout par addition décalée.
Conserver tous les résultats de recherche. Générer d'abord un nombre explicite de fiches visuelles et inscrire les autres comme médias à produire, sans masquer leurs mesures.
Permettre la génération locale d'un candidat choisi. L'addition décalée est une option distincte, désactivée dans la première fouille courante, conformément à TR-08.
Ses essais déjà produits restent conservés avec les alertes non associées ; aucun changement de seuil pour les faire disparaître.
Vérifier aussi le confinement des sorties privées, les statistiques par pose et l'état refusé lorsqu'aucune recherche n'aboutit.

## Essai ciblé — traces des séries 3 et 4

Plan du 18 novembre 2026, demandé pendant la pause de la fouille générale. Cette pause reste en vigueur.

- [x] Relever les traces dans les copies locales des deux séries, avec leurs poses et leurs empreintes.
  Révision R37 : [R37-H043 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h043).
- [x] Vérifier les heures déclarées, les informations de site et le lien entre pixels et ciel. Ne pas les qualifier par défaut.
  Révision R37 : [R37-H044 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h044).
- [x] Télécharger les orbites historiques disponibles depuis SatChecker. Autorisation explicite : seule la date d'observation, sans heure précise, lieu, champ ou image.
  Révision R37 : [R37-H045 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h045).
- [x] Vérifier la couverture et les dates des éléments orbitaux ; comparer localement les positions, orientations et durées si les références le permettent.
  Révision R37 : [R37-H046 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h046).
- [ ] Examiner aussi les hypothèses avion, météore et effet du capteur. Une trace sans correspondance reste non identifiée.
  Révision R37 : [R37-H047 — Partiel](docs/roadmap/TASK-REVIEW.md#r37-h047).
- **Remplacé.** Conserver mesures, réponses et illustrations réelles en privé ; documenter méthode et limites dans le tutoriel.
  Révision R37 : [R37-H048 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h048).

Le calcul orbital local pourra employer SGP4. Aucun résultat d'identification n'est présumé, aucun moteur historique n'est modifié.
Une absence d'orbites historiques ou d'informations temporelles suffisantes peut empêcher la comparaison.

Premier contrôle : les 16 copies sont vérifiées par empreintes ; chaque pose dure 10 secondes et les informations de site sont constantes.
Les heures restent déclarées sans échelle temporelle explicite ; aucune transformation céleste complète n'est présente dans ces FITS.
Les deux requêtes historiques SatChecker, dont une minimale, expirent sans référence exploitable.
Aucun satellite n'est identifié à ce stade. Les rapports restent locaux ; la fouille générale reste en pause.

## Premières tâches à ouvrir

### Journal public et tutoriel reproductible des trois hypothèses

Mandat du 18 novembre 2026. Plan à committer et publier avant réalisation.
Le mainteneur rend publics les 16 FITS sélectionnés des séries 3 et 4 ; leurs en-têtes contiennent notamment dates et coordonnées du site.
L'exception ne s'étend pas aux autres archives. La grande analyse reste en pause.

- [x] Travailler dans une copie Git isolée et préserver les modifications applicatives générales en pause.
- [x] Préparer un manifeste public des 16 FITS intacts : identifiants simples, noms d'origine, tailles, SHA-256 et notice de droits ; publier seulement ces entrées.
- [x] Fournir les références de calibration nécessaires sans ajouter un autre FITS brut au périmètre autorisé ; expliquer leur origine et ce qu'elles ne qualifient pas.
- [x] Créer un journal lisible et structuré, avec identifiants durables, statuts, provenance, dates, mesures, hypothèses alternatives et historique des changements.
- [x] Inscrire les trois correspondances plausibles existantes ; distinguer observation d'un objet connu, identité confirmée et découverte nouvelle.
- [x] Rendre la recette autonome : vérifier/copier les entrées, afficher les poses, retrouver les étoiles, recalculer les transformations, examiner les lignes et mesurer les traces natives.
- [x] Documenter la sélection visuelle guidée, conserver les limites des recherches automatiques et ne pas présenter ce rejeu comme une détection aveugle.
- [x] Fournir la récupération contrôlée du catalogue orbital historique et de la grille géodésique, avec cache, pagination et provenance ; permettre l'emploi du cache historique déjà local sans le redistribuer arbitrairement.
- [x] Recalculer localement les passages, classer les candidats et reproduire les trois hypothèses avec les incertitudes géométriques et temporelles explicites.
- [x] Écrire un tutoriel depuis zéro, accessible aux débutants : installation, dossiers, commandes exactes, durée indicative mesurée, résultats attendus, erreurs et petites vérifications ; illustrer chaque phase utile.
- [x] Faire un essai dans une installation propre à partir des seules entrées publiques et des références téléchargées ; contrôler les empreintes, les licences, les liens et l'affichage.
- [x] Actualiser les Markdown concernés, publier une PR avec preuves et limites, puis fusionner et vérifier les commits distants et locaux.

La recette pédagogique indépendante et le journal ne livrent pas le moteur général en pause. Les versions et tags existants restent immuables.
Critère de fin : une personne peut refaire les étapes conduisant aux trois correspondances plausibles, sans accès aux chemins privés du développeur.

#### Article scientifique de science citoyenne ajouté au mandat

- [x] Rédiger un manuscrit français standard : résumé français et abstract anglais, hypothèses, données, méthode, résultats, discussion, limites, conclusion et disponibilité des données et du code. Les deux résumés conservent les mêmes résultats et limites.
- [x] Présenter une réidentification exploratoire de satellites connus, sans annoncer de nouveaux objets ni d'identification confirmée.
- [x] Décrire le rôle du citoyen observateur, la sélection manuelle, les contrôles, les droits, les contributions et l'assistance logicielle/IA, avec les limites et retours à la communauté.
- [x] Vérifier les noms officiels de la Société d'Astronomie de Montréal et du Club d'Astronomie Bois de Belle-Rivière-Mirabel. Mentionner l'adhésion déclarée par l'auteur, sans endossement des organismes.
- [x] Illustrer avec extraits des vraies poses, superpositions mesurées/prévues, graphiques d'écarts et de compatibilité temporelle, et schéma de méthode ; identifier explicitement réel, calculé et fictif.
- [x] Appliquer le style bibliographique UQAM-APA : citations auteur-date et références vérifiées, liens/DOI, ordre et typographie contrôlés selon le guide officiel.
- [x] Livrer sources LaTeX, bibliographie et PDF compilé ; fournir les commandes de reconstruction et vérifier visuellement chaque page rendue.
- [x] Intégrer le manuscrit comme document de travail non évalué par les pairs, avec références au journal et au tutoriel ; fusionner l'ensemble sur GitHub après vérification.

Plans publiés : `97060a4`, `6e4f821` et `8b49410`. Seize FITS identiques par SHA-256, 696 centres de référence fournis et neuf figures décrites.
Installation Python 3.13 isolée ; rejeux avec cache historique puis références fraîchement téléchargées : mêmes quatre classements, trois associations plausibles et 935 propositions.
Les 27 779 lignes orbitales reçues sont identiques, malgré une sérialisation JSON différente. Deux interruptions réseau sont conservées avant reprise des seules pages manquantes.
Contrôles ciblés : **51 tests réussis en 12,59 s** ; aucun moteur historique modifié. La suite complète historique n’a pas été rejouée dans ce lot.
Manuscrit XeLaTeX/Biber de 11 pages, résumés français et anglais concordants, 11 références UQAM-APA et sept figures ; chaque page rendue et inspectée.
Aucune identité, découverte ou horloge confirmée.

Premier rejeu **`5a2b32b`** : six phases réussies, mais preuve de copie Git insuffisante pour les octets du CSV ; cette tentative est remplacée par le contrôle correctif ci-dessous.
Les seize FITS restent intacts. Les mesures, classements, 935 propositions et neuf figures concordent avec le parcours à références fraîchement téléchargées.
La référence stellaire est préservée comme octets pour maintenir son empreinte sur les autres systèmes ; seul Windows a été exécuté.
La copie Git propre reste inchangée. Aucun accès USB, réseau de calcul ou lancement de la grande archive.
Les [preuves de reproduction](journal/reproduction-verification.json) et de [revue de publication](journal/publication-verification.json) sont conservées.
Publication intégrée par la [PR nº 14](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/14), avec 69 fichiers relus, exactement seize FITS autorisés et aucune modification de source `src`.
Le commit de fusion **`b94cc9b`** est observé sur GitHub et correspond à la référence distante récupérée localement.
Aucun contrôle automatique GitHub n’est configuré pour cette PR ; les 51 tests et les reproductions sont locaux.
Cette mise à jour de clôture ne modifie que les preuves et les Markdown. Aucun tag ou release, aucune reprise de la grande fouille.

**Correction de reproduction détectée au contrôle final, 18 novembre 2026 — plan préalable.**
Le CSV stellaire stocké par Git utilise LF, mais son empreinte publiée correspond aux octets CRLF du premier environnement Windows.
Le premier rejeu avait réutilisé une copie Git déjà créée ; son état local masquait cette différence d’octets.
Les seize FITS, les valeurs stellaires et les résultats scientifiques sont inchangés.

- [x] Corriger l’empreinte de calibration pour les octets LF réellement conservés dans Git, sans modifier les centres ou le WCS.
- [x] Contrôler les empreintes directement sur les octets Git, puis créer une copie Git entièrement nouvelle du commit corrigé.
- [x] Rejouer les six phases avec les références téléchargées déjà en cache ; comparer mesures, classements et neuf figures.
- [x] Remplacer la preuve initiale insuffisante par une preuve qui conserve l’explication de cette correction ; actualiser le tutoriel et préparer l’intégration par PR.

Publier ce plan avant la correction. Aucun nouveau traitement d’archive, réglage, accès USB ou réseau astronomique.

Réalisation : plan **`c0ed984`** publié avant la correction. Nouvelle copie créée directement depuis **`d0653a4`**, sans réutilisation d’un ancien dossier Git.
Le CSV extrait du commit et celui de la copie ont les mêmes octets LF et la même empreinte que `calibration.json`.
Les six phases rendent zéro en **30,555 s**, références en cache. Les seize FITS, quatre mesures, quatre classements et neuf figures restent identiques.
La preuve initiale est explicitement remplacée, avec sa raison conservée. Aucun résultat scientifique, modèle ou seuil n’est changé.

### Essai AMOS adapté aux séries 3 et 4

Plan préalable du 18 novembre 2026. Essai local distinct ; la fouille générale reste en pause.
La publication AMOS décrit alignement, différences d'images, composite conservant le maximum et l'indice temporel, recherche de lignes et comparaison TLE/SGP4.
Les poses sélectionnées sont espacées de 291 à 313 secondes pour 10 secondes d'exposition : aucune continuité du passage n'est présumée.

- [x] Tester sur images fictives un prototype de différences et de recherche de lignes par accumulateur de Hough.
  Révision R37 : [R37-H049 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h049).
- [x] Réutiliser les huit modèles existants de chaque série, sans les réajuster ; conserver les masques et empreintes.
  Révision R37 : [R37-H050 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h050).
- [x] Produire les différences, le composite maximum avec indice de pose et des propositions par pose ; mesurer les limites de la grille angulaire.
  Révision R37 : [R37-H051 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h051).
- [x] Fixer avant essai : seuil cinq fois le bruit des différences, angles de 0 à 179 degrés par pas d'un degré, au moins 30 votes, longueur d'au moins 24 pixels réduits ; regrouper les maxima voisins sans modifier les moteurs historiques.
  Révision R37 : [R37-H052 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h052).
- **Remplacé.** Conserver les propositions, limites et illustrations réelles en privé. Documenter les témoins fictifs, les réussites et les manques.
  Révision R37 : [R37-H053 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h053).
- [x] Comparer ultérieurement aux trajectoires SGP4 seulement avec des orbites historiques disponibles et une géométrie contrôlée ; ne pas déclarer une identité à partir d'une ligne détectée.
  Révision R37 : [R37-H054 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h054).

Ce prototype évalue une adaptation des étapes publiées ; il ne reproduit pas intégralement le système AMOS ni ses performances.

Résultat du premier essai : témoins fictifs horizontal, diagonal et fond stellaire fixe vérifiés avant les images réelles.
Les 16 poses sont traitées avec modèles existants et empreintes inchangées. La pose 8 de la série 3 donne sept ajustements de lignes, principalement sur la même grande trace visible.
La grille ne retrouve pas la trace faible de la pose 3 et ne propose aucune ligne dans la série 4 ; ces manques sont conservés.
Composite maximum et indice de pose enregistrés en privé. Aucune comparaison orbitale ni identité confirmée ; étapes SGP4 et qualification géométrique restent ouvertes.

### Tâches initiales du projet

### Comparaison orbitale ciblée — plan préalable

Le 18 novembre 2026, le mainteneur demande de poursuivre la comparaison des seules séries 3 et 4.
La fouille générale reste en pause. Conserver les anciens essais et les seuils.

- [x] Retenter le catalogue historique SatChecker par un autre client HTTPS, avec la seule date déjà autorisée ; consigner accès, pagination et ancienneté.
  Révision R37 : [R37-H055 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h055).
- [x] Vérifier si le recalage et le WCS de référence déjà locaux permettent de relier la série 3 au ciel ; vérifier les empreintes et les modèles utilisés.
  Révision R37 : [R37-H056 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h056).
- [x] Mesurer les extrémités dans les pixels d'origine et préparer un contrôle céleste, sans assimiler cette préparation à une identification.
  Révision R37 : [R37-H057 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h057).
- [x] Si un catalogue approprié est disponible, calculer localement les passages SGP4 au lieu déclaré ; conserver erreurs, ambiguïtés de temps, différences angulaires et hypothèses concurrentes.
  Révision R37 : [R37-H058 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h058).
- **Remplacé.** Sans catalogue exploitable, conserver l'état « comparaison non exécutée », un bilan reproductible et les étapes encore nécessaires.
  Révision R37 : [R37-H059 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h059).
- **Remplacé.** Documenter le résultat et ses limites avec une figure explicative sans données privées publiées.
  Révision R37 : [R37-H060 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h060).

### Tâches historiques

### Clôture ciblée des séries 3 et 4 avant la grande fouille

Mandat du 18 novembre 2026 : terminer l'examen des 16 poses et s'arrêter avant toute relance de l'archive générale.

- [x] Préserver le code et les résultats en pause ; utiliser uniquement les copies locales et le catalogue historique déjà reçu.
  Révision R37 : [R37-H061 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h061).
- [x] Convertir localement la hauteur cartographique CGVD28 avec une grille géodésique documentée ; garder les inconnues de terrain, hauteur du télescope et repère horizontal.
  Révision R37 : [R37-H062 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h062).
- [x] Examiner toutes les poses et dresser un registre illustré des traces proposées, y compris les manques du Hough initial. Garder les moteurs et résultats antérieurs.
  Révision R37 : [R37-H063 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h063).
- [x] Évaluer un complément distinct par intégration de lignes, sur plans réduits de quatre pixels natifs : angles tous les 0,5 degré, support d'au moins 100 cases, seuil de huit dispersions robustes de l'accumulateur. Ce score n'est pas une probabilité et ne remplace pas le seuil historique.
  Révision R37 : [R37-H064 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h064).
- [x] Contrôler le complément sur témoins fictifs avant essai réel, puis mesurer les traces proposées dans les pixels natifs ; conserver ambiguïtés et faux alignements possibles.
  Révision R37 : [R37-H065 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h065).
- [x] Contrôler la géométrie sur étoiles réservées pour relier chaque série au ciel ; classer les hypothèses orbitales avec les incertitudes et sans confirmation automatique.
  Révision R37 : [R37-H066 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h066).
- [x] Évaluer les plages temporelles compatibles, sous hypothèses début/milieu/fin, à partir de passages distincts. Ne pas qualifier l'horloge avec les seuls passages utilisés pour choisir les identités.
  Révision R37 : [R37-H067 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h067).
- **Remplacé.** Produire galerie et rapport privés, tutoriel illustré avec figures publiques fictives, Markdown actualisés et publication documentaire vérifiée.
  Révision R37 : [R37-H068 — Remplacé, sans coche de réussite](docs/roadmap/TASK-REVIEW.md#r37-h068).
- [x] Arrêt obligatoire après le bilan ciblé : aucun lancement du traitement de toute l'archive, aucune nouvelle copie USB, aucune acquisition instrumentale.
  Révision R37 : [R37-H069 — Réalisé, dans la portée indiquée](docs/roadmap/TASK-REVIEW.md#r37-h069).

Ce travail ne livre pas le lot applicatif en pause et ne crée ni tag ni release. Les nouveaux détails d'observation restent privés.

**Clôture ciblée effectuée.** Les 16 copies sont revues, avec quatre traces visuellement retenues : trois correspondances orbitales plausibles et une faible non identifiée.
Les 935 propositions du complément sont conservées, sans être assimilées à des objets distincts ; son taux de fausses alertes réelles n'est pas validé.
La conversion géodésique locale, la mesure native, les étoiles réservées et les empreintes sont contrôlées.
Les plages temporelles sont conditionnelles : le contrôle par un passage distinct partage les références et n'est pas une qualification indépendante ou aveugle.
Galerie et rapport détaillés restent privés. Le [guide illustré](docs/REVUE-TRACES-CIBLEE.md) et l'exemple fictif expliquent les résultats.
**Point d'arrêt atteint : aucune grande analyse relancée.** Le lot général reste en pause.

Complément préalable du calcul orbital ciblé : catalogue paginé complet, éléments datant de sept jours au plus de l'observation.
Premier classement local sous l'hypothèse explicite que DATE-OBS représente UTC, fenêtre de −10 à +20 secondes autour de l'heure déclarée.
Présélection à dix degrés du champ aux instants −10, 0, +10 et +20 secondes, puis calcul fin à 0,1 seconde pour les satellites retenus.
La comparaison classe les distances angulaires et les orientations ; elle ne confirme pas automatiquement une identité.
Les exclusions de catalogue, l'hypothèse temporelle et la possible coupure de la trace par le bord du champ restent explicites.

Résultat de l'essai orbital ciblé : accès HTTPS IPv4 fonctionnel ; 14 pages reçues, 27 779 lignes et 27 714 identifiants distincts.
Les doublons et éléments multiples sont conservés ; recevoir toutes les pages ne prouve pas un catalogue sans omission.
539 lignes sont écartées pour ancienneté supérieure à sept jours ; 27 240 jeux d'éléments entrent dans le calcul, avec erreurs SGP4 signalées.
Présélection effectuée pour les 16 poses. La comparaison fine concerne seulement la grande trace de la pose 8, série 3.
Une hypothèse se démarque, sans identité confirmée. Les noms, coordonnées, heures, éléments orbitaux et illustrations réelles restent dans les rapports privés.
L'altitude absente est testée séparément à 0 et 500 mètres, sans ajustement aux observations ; son effet est visible et doit rester dans le budget d'incertitude.

- P1-01 : définir le manifeste `frame_id`/HDU, provenance et statuts d’erreur.
- P1-02 : générer des FITS synthétiques : valide, tronqué, multi-HDU, métadonnées absentes et doublons.
- P1-03 : implémenter l’inventaire sans écriture des entrées ; tester chemins Unicode, liens et accès refusé.
- P1-04 : figer la première combinaison Python/bibliothèques compatible Windows et auditer les artefacts exacts.
- P1-05 : produire et relire les rapports ; vérifier les empreintes avant/après.
- P2-01 : relever sur le pilote les mots-clés et traitements réellement présents, sans présumer le firmware.
- P2-02 : documenter le sens des heures et la précision disponible ; construire les temps de milieu de pose admissibles.
- P2-03 : mesurer rotation/dérive et valider les WCS avec un catalogue local.
- P2-04 : caractériser les calibrations, la saturation et la voie Bayer ; consigner les inconnues.
- P2-05 : appliquer les critères du protocole pilote et publier uniquement une synthèse anonymisée autorisée.

Les phases 1 et 2 n’impliquent pas que des détections ou des mesures publiables soient déjà disponibles. Un résultat « archives insuffisantes » est une conclusion valide du pilote.

## Lot de travail 1 — inventaire exécutable (plan du 15 novembre 2026)

L’inspection exploratoire locale a révélé des poses mosaïquées, des empilements RGB, des fichiers sans image primaire et des conventions horaires non qualifiées. Le premier module doit préserver ces distinctions. Les fichiers et rapports personnels restent exclus de Git.

Avant chaque nouveau lot : examiner les sous-étapes, compléter cette feuille de route, puis **faire un commit de planification avant l’implémentation**. Tenir le [tutoriel illustré](docs/TUTORIEL.md) et les autres Markdown concernés à jour. Ces règles sont également consignées dans `AGENTS.md`.

| Sous-étape | Travail et critère de sortie | État du lot |
|---|---|---|
| P1-A | Définir le contrat v1 : fichiers/HDU, SHA-256, provenance, statuts, unités et inconnues explicites | Fait — contrat 1.0 documenté |
| P1-B | Ajouter une commande locale, ses arguments et un lanceur Windows ; refuser les sorties dans les entrées, les liens/jonctions et l’écrasement de rapports | Fait — CLI, module, paquet modifiable et `.bat` vérifiés |
| P1-C | Parcourir les FITS sans charger les pixels ; inventorier chaque HDU, y compris les primaires vides et extensions ; enregistrer les erreurs sans arrêter le lot | Fait — cas synthétiques vérifiés |
| P1-D | Hacher les fichiers entiers, détecter les doublons et changements pendant lecture ; distinguer présence WCS et validation, Bayer déclaré et pixels réellement mosaïqués | Fait — limites des heuristiques documentées |
| P1-E | Produire manifeste JSON, table CSV, synthèse Markdown et graphique SVG local ; provenance et avertissements ; aucune conversion temporelle présumée | Fait — exemple synthétique reproductible |
| P1-F | Tester avec fichiers synthétiques : multi-HDU, vide, tronqué, invalide, doublon, dates ambiguës, erreurs d’accès, chemins Unicode, liens et sorties dangereuses | Fait — 25 cas passent, aussi dans l’environnement isolé corrigé |
| P1-G | Exécuter sur le pilote local retenu ; comparer comptages et empreintes avant/après ; conserver les résultats privés | Fait — toutes les empreintes du pilote concordent |
| P1-H | Illustrer le tutoriel avec schéma et exemple synthétique réellement produit ; actualiser README, INSTALL, validation, sources et limites | Fait — diagramme SVG, rapport SVG et illustration PNG |
| P1-I | Relire les fichiers destinés à Git, faire un commit de réalisation avec preuves de validation ; publication distante distincte | Livré dans le commit de réalisation de ce lot |

Ce premier lot couvre l’inventaire depuis les sources. Il ne terminait pas le regroupement, livré séparément ci-dessous. L’audit complet des roues natives, le verrouillage avec empreintes, la distribution portable et la qualification scientifique des heures/WCS restent ouverts.

Plan initial enregistré avant développement : **`6c79043`**. Lors de l’essai d’installation, le retrait de NumPy 2.4.0 a conduit au choix de 2.4.1 et à une nouvelle exécution des tests. La protection CSV contre les formules de tableur a été ajoutée au contrat des rapports. Ces ajustements relèvent des sous-étapes de robustesse et d’installation ci-dessus.

## Lot de travail 2 — regroupement indicatif des séances

Plan du 15 novembre 2026, enregistré dans **`1523035` avant l’implémentation**. La commande travaille **sur un manifeste existant**, sans relire ni modifier les FITS. Une séance est un regroupement de travail, pas une qualification des heures ou une nuit astronomique certifiée.

| Sous-étape | Travail et critère de sortie | État |
|---|---|---|
| S1 | Définir le contrat : cible, instrument, filtre, dimensions, Bayer, mode, site et échelle temporelle déclarée ; garder les dossiers distincts | Fait — contrat des séances 1.0 |
| S2 | Exclure erreurs, HDU non candidates, empilements, copies et dates inutilisables ; expliquer chaque exclusion | Fait — réconciliation des HDU et motifs explicites |
| S3 | Parser les dates complètes sans conversion ; séparer dates déclarées et interruptions selon un seuil configurable | Fait — seuil par défaut de 1 800 s et limites du parseur documentées |
| S4 | Détecter dates dupliquées, durées inconnues et métadonnées absentes ; identifiants stables et provenance SHA-256 | Fait — temps et intégrations non qualifiés restent signalés |
| S5 | Ajouter `gar sessions` et un lanceur Windows ; contrôler manifeste et sorties | Fait — essais CLI et chemins avec espaces/accents |
| S6 | Produire JSON, CSV, Markdown et SVG ; distinguer couverture et intégration déclarée | Fait — aucun total fabriqué si des durées manquent |
| S7 | Tester les configurations, dates, seuils, doublons, extensions et erreurs | Fait — 42 nouveaux cas ; 67 tests au total |
| S8 | Exemple synthétique illustré et comparaison au manifeste privé du pilote | Fait — cinq groupes synthétiques attendus ; membres privés réconciliés sans relire les FITS |
| S9 | Actualiser les Markdown et le tutoriel, vérifier les illustrations et faire le commit de réalisation | Livré dans le commit de réalisation de ce lot |

Choix prudent : découper à minuit de la date **déclarée** pour ce premier regroupement ; cela peut diviser une véritable séance passant minuit. Ne pas appeler ce découpage « nuit locale » ou UTC lorsque l’échelle est absente. La validation instrumentale des heures reste en phase 2. Les groupes incomplets sont signalés ; aucune exposition manquante n’est remplacée par zéro ou par une valeur supposée.

Version du lot : **0.2.0a1**. Les variations exactes du site ou du gain restent séparées, même si elles pourraient provenir d’un bruit de métadonnées : aucune tolérance ni fusion géographique n’est supposée. Le support USB demeure inchangé ; ce lot s’appuie uniquement sur des manifestes locaux. Les résultats détaillés réels restent exclus de Git.

## Lot de travail 3 — diagnostic des horodatages

Plan du 15 novembre 2026, enregistré dans **`e21a5e8` avant développement**. Objectif : distinguer forme lisible, convention déclarée, défaut du standard et exactitude instrumentale **non démontrée**. Les manifestes locaux sont les seules entrées d’observation ; aucun FITS du support externe n’est rouvert. Ce lot ne promet pas de certifier une horloge à partir de ses seuls en-têtes.

| Sous-étape | Travail et critère de sortie | État |
|---|---|---|
| T1 | Examiner les sources officielles FITS et Seestar ; séparer recommandations, preuves instrumentales et inconnues | Fait — références et limites documentées, précision S50 non établie |
| T2 | Définir le contrat : forme, résolution écrite, échelle, commentaire et exactitude inconnue | Fait — contrat des horodatages 1.0 |
| T3 | Ajouter `gar timing`, lanceur, provenance SHA-256 et contrôles des entrées/sorties | Fait — manifestes ambigus également refusés |
| T4 | Auditer dates, échelles, commentaires et durées contradictoires | Fait — déclarations conservées, aucun milieu de pose inventé |
| T5 | Diagnostiquer cadence, doublons, interruptions et intervalles courts | Fait — comparaisons limitées à une configuration et une date |
| T6 | Produire JSON, CSV, Markdown et SVG avec raisons et limites | Fait — heures restent non qualifiées, code de retour 2 explicite |
| T7 | Tester les cas temporels et l’absence d’accès aux FITS | Fait — 33 nouveaux cas ; 100 tests au total |
| T8 | Exemple public illustré et rapprochement du manifeste privé | Fait — anomalies synthétiques attendues ; manifeste privé inchangé |
| T9 | Actualiser les Markdown, vérifier la version et faire le commit/publication sans données privées | Livré avec le commit de réalisation de ce lot |

Pour lever les inconnues instrumentales, il faudra une documentation applicable au firmware ou une mesure indépendante de synchronisation/déclenchement. Une longue série régulière ou six décimales de seconde ne démontre pas l’exactitude de l’heure. Les résultats négatifs ou non conclusifs seront conservés explicitement.

Version du lot : **0.3.0a1**. Le diagnostic est terminé, la qualification instrumentale reste ouverte. Une collecte future des champs non sélectionnés (firmware, DATE-BEG/END, erreurs temporelles déclarées), si nécessaire et autorisée, devra faire l’objet d’un autre plan préalable ; aucune relecture de la clé USB n’est effectuée ici.

## Note communautaire — propositions FITS pour le Seestar S50

Demande du fondateur : consigner des suggestions constructives qu’il pourra transmettre lui-même à la communauté. Préparer cette note sans nouvelle lecture du support externe et sans publier d’observations personnelles.

- C1 — fait : constats vérifiés dans les manifestes locaux et distingués des champs non collectés.
- C2 — fait : références officielles FITS, Siril et AAVSO consultées ; priorités hiérarchisées.
- C3 — fait : note autonome, demandes concrètes, bénéfices, critères et schémas conceptuels PNG/SVG.
- C4 — livré dans le commit documentaire : liens au tutoriel et aux sources, revue de confidentialité et des illustrations. La transmission à la communauté reste l’action du fondateur.

Plan enregistré dans **`2f3302c` avant la rédaction finale**. La [note communautaire](docs/PROPOSITIONS-SEESTAR-S50.md) ne constitue pas une nouvelle fonctionnalité applicative et n’annonce aucune non-conformité générale des fichiers Seestar.

### Version anglaise de la note communautaire

À la demande du fondateur : ajouter une traduction complète, sans remplacer le français.

- EN1 — fait : huit propositions, précautions et références traduites sans constat technique supplémentaire.
- EN2 — fait : illustration anglaise PNG/SVG, liens réciproques et accès depuis le README/tutoriel.
- EN3 — livré dans le commit documentaire local : cohérence, illustrations, liens et confidentialité vérifiés.

Plan enregistré dans **`76c7e56` avant la traduction finale**. La [version anglaise](docs/SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) préserve la note française ; aucun accès aux archives ni changement applicatif n’a été nécessaire.

## Lot de travail 4 — diagnostic des informations WCS disponibles

Plan du 15 novembre 2026, enregistré dans **`a7044f1` avant le code** ; finalisation le 16 novembre. Les notes communautaires française et anglaise sont publiées avant ce lot. Les entrées restent les manifestes locaux ; aucune observation du support externe n’est rouverte.

**Limite déterminante :** le manifeste 1.0 ne conserve pas tous les champs WCS (unités, PC/CDELT, référentiel, distorsions, solutions alternatives). Il ne permet donc pas de reconstruire systématiquement une transformation céleste fidèle. Le diagnostic doit signaler cette limite plutôt que compléter silencieusement les informations manquantes.

| Sous-étape | Travail et critère de sortie | État |
|---|---|---|
| W1 | Définir le contrat des champs observés et limites de collecte | Fait — contrat WCS 1.0 |
| W2 | Commande `gar wcs`, lanceur, provenance et protections | Fait — manifeste local uniquement |
| W3 | Distinguer pointage et WCS ; contrôler axes et références sans unités supposées | Fait — limites explicites |
| W4 | Valeurs CD, singularité et conditionnement numérique | Fait — aucune précision angulaire déduite |
| W5 | Paramétrisations et distorsions non collectées, absence de transfert entre images | Fait — contexte incomplet signalé |
| W6 | JSON, CSV, Markdown et SVG sans certification | Fait — code 2, précision et résidus inconnus |
| W7 | Tests synthétiques et absence d’accès aux FITS | Fait — 36 nouveaux cas ; 136 tests au total |
| W8 | Exemple illustré et rapprochement du pilote | Fait — huit fichiers fictifs/neuf HDU ; identifiants privés réconciliés |
| W9 | Markdown, tutoriel, version, commit et publication | Livré avec le commit de réalisation |

Une résolution astrométrique ou une validation contre catalogue demandera ensuite des images locales de travail et une collecte complète du contexte WCS, avec un nouveau plan. Ce lot n’implique ni résolution d’images, ni qualification temporelle, ni autorisation de modifier les archives.

Version : **0.4.0a1**. L’interruption initiale de l’exécution des tests n’a pas été présentée comme un succès ; les 136 cas ont été exécutés avec succès lors de la reprise.

## Lot de travail 5 — échantillon local et en-têtes complets

Plan du 16 novembre 2026, enregistré dans **`34930d0` avant développement**. Lecture et copie de quelques fichiers explicitement sélectionnés, jamais déplacement ni écriture sur le support source. Tous les nouveaux produits restent dans `local/` du projet, exclu de Git.

- L1 — fait : trois poses et un empilement compatible sélectionnés ; appartenance exacte non prouvée.
- L2 — fait : commande `gar workset`, sélection explicite et protections des sources/destinations.
- L3 — fait : quatre copies identiques aux sources avant/après ; trois empreintes historiques également vérifiées.
- L4 — fait : toutes les cartes et représentations textuelles capturées depuis les copies uniquement.
- L5 — fait : modèle céleste SIP constructible sur l’empilement ; trois poses sans axes primaires déclarés ; aucune validation astrométrique.
- L6 — fait : 11 nouveaux cas, 147 tests au total, exemple public illustré.
- L7 — fait : rapports réels privés, documentation et tutoriel actualisés.
- L8 — livré avec le commit de réalisation : installation, confidentialité, commit et publication du code/documentation uniquement.

La résolution d’images sans solution et la validation sur un catalogue restent des étapes ultérieures. La présence d’un modèle construit par une bibliothèque ne prouve pas son exactitude.

Version du lot : **0.5.0a1**. Aucune suppression, modification ou création de fichier n’a été effectuée sur le support source ; les seules nouvelles données d’observation sont les copies locales demandées.

## Lot de travail 6 — comparaison astrométrique sur étoiles

Plan du 16 novembre 2026, à committer avant le code. Seules les copies locales vérifiées sont utilisées ; aucun accès au support externe. L’empilement conserve son modèle WCS sans réajustement sur les étoiles de contrôle.

- A1 : préparer localement un extrait de référence Gaia DR3, avec origine, requête, époque, mouvements propres, erreurs et empreinte ; aucun FITS, en-tête ou position géographique n’est envoyé au fournisseur. Seul le champ céleste est nécessaire à la requête de catalogue public.
- A2 : fixer les critères avant mesure : au moins 30 associations mutuelles uniques, rayon d’association 8 secondes d’arc, médiane des écarts ≤2 secondes d’arc, percentile 95 ≤4 secondes d’arc, couverture d’au moins 6 cellules sur une grille 3×3 et des quatre quadrants. Ce sont des critères exploratoires du projet, pas une norme MPC.
- A3 : ajouter une commande hors ligne sur copie locale et catalogue local ; détecter des étoiles non saturées et isolées, tracer les rejets, les seuils et la sélection du canal.
- A4 : propager les positions de référence à la date approximative d’observation, sans prétendre qualifier son horloge ; calculer les positions depuis la WCS originale avec SIP, sans recalage, ajustement ou élimination a posteriori des grands résidus pour réussir les critères.
- A5 : mesurer écarts tangentiels, séparation, biais, RMS, percentiles et intervalle bootstrap exploratoire de la médiane ; examiner distribution et résidus dans le champ. Documenter les limites du budget d’erreur, de l’époque et de la sélection par rayon.
- A6 : tester données synthétiques de géométrie connue, décalages, mauvaise WCS, faible effectif, doublons et préservation ; produire images de contrôle réelles et synthétiques, privées/publiques respectivement.
- A7 : exécuter sur l’empilement local, vérifier son SHA-256 avant/après ; rapporter succès ou échec des critères sans certificat de soumission scientifique et sans modifier les copies.
- A8 : actualiser tutoriel illustré et Markdown, dépendances/licences et installation ; commit puis publication du code et exemples fictifs uniquement.

Un manque de références, une géométrie inadéquate ou une dépendance indisponible doit être rapporté explicitement ; ne pas fabriquer de validation. Les données réelles et catalogue de champ restent dans `local/`. La validation temporelle et le transfert de WCS aux poses restent des travaux ultérieurs.

Paramètres fixés avant mesure réelle : détection DAO à 8 écarts-types robustes, FWHM initiale de 3 pixels, marge de 10 pixels, exclusion des pics à au moins 65 000 ADU pour cette image 16 bits et des voisins à moins de 8 pixels ; catalogue G entre 9 et 17,5 et RUWE <1,4, mouvements propres disponibles, références isolées à 16 secondes d’arc. Sur une image à trois plans, utiliser leur moyenne pour la détection uniquement, sans interprétation photométrique des canaux. Si ces paramètres échouent, conserver ce résultat ; tout nouvel essai doit être documenté séparément.

La première requête Gaia a été arrêtée par le contrôle d’approbation avant exécution. Le fondateur a ensuite explicitement autorisé l’envoi de la zone céleste à l’ESA, sans FITS, en-tête complet ni position terrestre. La requête et sa provenance resteront privées.

Réalisation 0.6.0a1 : plan **`d349984`** et paramètres **`fe3b1c4`** préalables aux mesures.

- A1 — fait : catalogue Gaia DR3 acquis après accord, requête et empreinte locales.
- A2 — fait : critères fixés avant mesure, sans modification après lecture des résultats.
- A3/A4 — faits : détection Photutils et propagation des références, analyse hors ligne sur copie, WCS originale conservée.
- A5 — fait : associations uniques, résidus, statistiques, couverture et bootstrap exploratoire ; cartes privées et limites du budget d’erreur documentées.
- A6 — fait : neuf nouveaux cas, soit 156 tests ; biais synthétique de 0,5″ retrouvé sans réajustement.
- A7 — fait : critères empiriques satisfaits sur l’empilement privé, empreinte inchangée ; indépendance des références par rapport au solveur initial non établie.
- A8 — livré avec le commit de réalisation : tutoriel illustré, dépendances et documentation actualisés, publication des données fictives uniquement.

Photutils/SciPy retenus nécessitent désormais Python ≥3.12. Le diagnostic complet du budget d’erreur et l’aptitude des futures mesures à une soumission restent ouverts ; le contrôle ne permet pas de conclure à toutes les sources ni aux objets mobiles.

## Lot de travail 7 — recalage des trois poses locales

Plan du 16 novembre 2026, à committer avant développement. Entrées exclusives : les quatre copies du workset local déjà vérifié. Ne jamais consulter les chemins sources du manifeste, ni accéder au support USB. Aucun téléchargement supplémentaire.

- R1 : ajouter `gar register`, sélectionner explicitement la référence et les trois poses, vérifier leurs empreintes avant/après et refuser liens, sorties existantes ou chemins hors de `local/`.
- R2 : détecter sur moyenne des blocs 2×2, pour atténuer la mosaïque Bayer sans inventer une photométrie ; même réduction géométrique sur la référence, coordonnées ramenées aux centres natifs (`2*x+0,5`). Détection DAO à 5 sigmas robustes, FWHM 2 pixels réduits, saturation native 65 000 ADU, marge native 10 pixels et isolation 8 pixels. Documenter les biais possibles de couleur et de centroïde.
- R3 : réserver avant ajustement 25 % des détections de chaque pose (tirage déterministe, graine 20261116). Identifier des triangles d’étoiles et ajuster uniquement rotation et translation, sans réflexion, échelle libre, cisaillement ou déformation ; associations mutuelles dans un rayon de 3 pixels natifs. Conserver les échecs.
- R4 : figer les critères exploratoires avant mesure : au moins 20 associations d’ajustement, 10 étoiles de contrôle, médiane de contrôle ≤0,75 pixel, percentile 95 ≤1,5 pixel, couverture de contrôle d’au moins 6 cellules sur 3×3 et des quatre quadrants. Ne pas éliminer de grands résidus après association pour réussir ; le rayon limite toutefois les erreurs observables. Contrôle réservé à l’ajustement, pas preuve d’indépendance de l’empilement.
- R5 : exporter la composition explicite pose → pixels de référence → WCS céleste SIP gelée et sa provenance. N’exporter aucune WCS FITS approximative copiée ; modèle utilisable uniquement si les critères sont satisfaits, avec erreur héritée de la référence et horloge toujours non qualifiée.
- R6 : tests synthétiques de rotations/translations, contrôle réservé, mauvais champs, faible effectif, réflexion et intégrité des copies ; rapports JSON/CSV/Markdown et illustrations publiques synthétiques et privées réelles.
- R7 : exécuter les trois poses locales, rapporter les critères séparément, vérifier les quatre empreintes et les limites ; aucune resynchronisation temporelle ni mesure d’objet mobile.
- R8 : actualiser contrats, tutoriel illustré, README et autres Markdown concernés ; vérifier tests, confidentialité et installation ; commit de réalisation et publication du code et exemples synthétiques uniquement.

Le résultat pourra être un échec de recalage ou de couverture. Tout assouplissement ultérieur des paramètres nécessitera un nouvel essai explicitement documenté ; aucune certification astrométrique absolue ni temporelle n’est promise.

Réalisation **0.7.0a1**, plan préalable **`6480df2`** :

- R1/R2 — faits : copies vérifiées, chemins externes rejetés avant sondage, détection sur blocs 2×2 et coordonnées natives ; aucune source historique consultée.
- R3/R4 — faits : triangles, rotation/translation, partition fixée avant ajustement, contrôle réservé et critères inchangés ; effectifs non associés conservés.
- R5 — fait : composition explicite sérialisée avec SIP, utilisation bloquée si critères non satisfaits ou point hors domaine ; aucune WCS FITS copiée.
- R6 — fait : 21 nouveaux cas, soit 177 tests ; figures publiques synthétiques et cartes privées réelles inspectées.
- R7 — fait : les trois poses locales satisfont les critères, quatre empreintes inchangées ; aucun accès USB ni nouveau catalogue.
- R8 — livré dans le commit de réalisation : contrats et tutoriel illustré, Markdown, installation et revue de confidentialité ; code et exemples synthétiques uniquement destinés à la publication.

La précision relative observée ne qualifie pas l’astrométrie absolue des poses, la photométrie ni l’horloge. Le budget d’erreur complet et les contrôles temporels restent à poursuivre avant toute exploitation de mobiles.

## Lot de travail 8 — contrôle Gaia des trois poses

Plan du 16 novembre 2026, à committer avant code et mesure. Utiliser seulement le workset, le recalage gelé et le catalogue Gaia déjà locaux. Aucun accès USB, aucun chemin source historique consulté, aucun téléchargement. Conserver le résultat même en cas d’effectif insuffisant ou d’échec.

- G1 : ajouter `gar gaia-frames` avec workset, rapport de recalage et catalogue local explicites ; vérifier liens, périmètres locaux, indices, empreintes des copies et provenance du modèle/catalogue avant/après.
- G2 : redétecter avec les paramètres de recalage inchangés et contrôler la reproduction des détections enregistrées, de leur partition et des associations ; les étoiles réservées avant ajustement constituent l’échantillon principal. Les étoiles d’ajustement sont exclues de ce verdict ; un bilan sur toutes les détections sera clairement secondaire.
- G3 : figer le modèle de chaque pose ; appliquer rotation/translation puis WCS SIP de référence sans réajustement, correction du biais ou nouvelle résolution. Limiter les points au recouvrement ; catalogues G 9–17,5, RUWE <1,4, mouvements propres finis, isolation 16″, époque calendaire approximative comme au lot 6. Associations mutuelles uniques dans 8″, aucun écrêtage après association.
- G4 : critères exploratoires principaux préalables, par pose : au moins 20 associations Gaia réservées, médiane ≤2″, P95 ≤4″, au moins 6 cellules sur une grille 3×3 et les quatre quadrants. Le minimum est adapté au quart réservé, distinct des 30 étoiles du contrôle de l’empilement ; ne pas l’abaisser après lecture des résultats. L’effectif non associé et la sélection par rayon restent visibles.
- G5 : mesurer séparation, biais Est/Nord, RMS, percentiles, intervalle bootstrap conditionnel et répartition spatiale ; distinguer contrôle réservé et bilan toutes détections, compter les références communes entre poses sans traiter ces mesures comme indépendantes. Aucun budget absolu complet ni qualification temporelle/certification MPC.
- G6 : tests synthétiques avec catalogue fictif et géométrie connue : biais céleste conservé, mauvaises compositions, étoiles d’ajustement exclues, faible effectif/couverture, mouvement propre, intégrité/provenance incohérentes, réseau interdit et préservation ; exemples publics illustrés sans données privées.
- G7 : exécuter les trois copies, comparer séparément les critères préenregistrés et inspecter les cartes privées ; vérifier copies, modèle et catalogue inchangés et reproductibilité. Tout nouvel essai sera distinct et documenté.
- G8 : actualiser contrat, tutoriel illustré, README, installation, validation et sources ; vérifier l’installation et la confidentialité, committer la réalisation et publier uniquement code/documentation/illustrations synthétiques.

Un contrôle contre Gaia ne prouve pas que ce catalogue soit indépendant des références du solveur initial. Le contrôle réservé évite leur utilisation dans le recalage actuel, sans supprimer les erreurs héritées de l’empilement. Les heures restent non qualifiées et aucune vitesse de mobile n’est calculée.

Réalisation **0.8.0a1**, plan préalable **`93c13cb`** :

- G1/G2 — faits : provenance et empreintes rapprochées, détections/partition reproduites et contrôle principal réservé, sans chemin source historique consulté.
- G3/G4 — faits : modèles gelés avec SIP, sélection Gaia et critères conservés sans assouplissement après mesure ; détections non associées/hors recouvrement comptées.
- G5 — fait : résidus, biais, RMS, percentiles, bootstrap conditionnel, couverture et références communes ; aucun verdict porté par le bilan secondaire.
- G6 — fait : 20 nouveaux cas, soit 197 tests ; biais fictif de 0,5″ conservé, figures synthétiques publiques et cartes réelles privées inspectées.
- G7 — fait : les trois copies satisfont séparément les critères ; copies, catalogue et modèle inchangés, aucun accès USB ni téléchargement.
- G8 — livré dans le commit de réalisation : tutoriel illustré, contrat, Markdown, installation et confidentialité ; publication du code et des exemples synthétiques uniquement.

Le budget absolu complet, les calibrations photométriques et la qualification temporelle restent ouverts. Le contrôle Gaia ne transforme pas ces résultats en certificat de précision de chaque étoile ou d’aptitude MPC.

## Actualisation documentaire et GitHub — Alpha 0.8

Plan documentaire du 16 novembre 2026, à enregistrer avant les modifications. La branche distante `main` contient déjà la réalisation Gaia `9bcf431`, vérifiée via GitHub ; aucun nouveau traitement scientifique n’est nécessaire.

- D1 : actualiser le cadrage et la gouvernance devenus historiques, conserver les limites scientifiques et donner un accès direct aux exemples illustrés depuis le README.
- D2 : compléter le tutoriel avec la procédure de publication, ses commandes, un schéma explicitement conceptuel et la distinction commit local/publication distante ; ne publier aucune donnée ou figure réelle.
- D3 : vérifier les liens, illustrations, différences et confidentialité, committer la documentation, envoyer à GitHub puis contrôler le commit distant. Aucun accès USB ni relance des mesures ; les 197 tests précédents restent identifiés comme résultats du lot applicatif 0.8.

Plan préalable **`835eac9`**. D1/D2 réalisés : README illustré, accès directs au tutoriel, cadrage/gouvernance actualisés et schéma conceptuel de publication PNG/SVG. D3 est livré avec le commit documentaire : contrôles de liens, illustrations et confidentialité, puis publication distante vérifiée séparément. Cette maintenance ne change ni le code applicatif ni les résultats scientifiques.

## Lot de travail 9 — préparer la qualification temporelle

Plan du 16 novembre 2026, à committer avant développement. Entrée exclusive : workset local et copies déjà vérifiées, sans accès USB, sans consultation des chemins sources historiques et sans nouvelle acquisition d’observations. Ce lot prépare les preuves nécessaires ; il ne certifie pas une horloge à partir des seuls en-têtes.

- H1 : consulter les références FITS/Astropy applicables et définir un contrat distinguant présence de champs complets, cohérence déclarative, défaut normatif, preuve instrumentale et applicabilité aux archives anciennes.
- H2 : ajouter `gar time-evidence`, lecture des en-têtes de toutes les HDU des copies uniquement, sans pixels ; contrôler périmètres locaux, liens, SHA-256 des copies et du workset avant/après, sorties nouvelles et indices/provenance valides.
- H3 : conserver cartes temporelles et indices de logiciel/firmware avec commentaires et doublons : dates début/milieu/fin/création, coordonnées numériques, origine/échelle/unité, durées et erreurs déclarées. Une valeur PROGRAM/CREATOR ne prouve pas un firmware exact ; une absence est confirmée seulement dans les en-têtes locaux examinés.
- H4 : diagnostiquer dates prises en charge, conflits et intervalles calendaires naïfs, sans convertir en UTC/JD/BJD ou inventer un milieu de pose. Distinguer durée d’exposition, temps écoulé et empilement ; toute incertitude écrite reste une déclaration, jamais une mesure indépendante.
- H5 : produire un dossier JSON/CSV/Markdown/SVG et un canevas de preuves à compléter, sans ingestion ni approbation automatique de mesures. Statuts temporels/export restent faux et précision réelle inconnue ; code 2 après dossier produit, code 1 si impossible.
- H6 : rédiger un protocole illustré : référence de temps indépendante et traçable, début/fin d’exposition, décalage/dérive/jitter, durée, incertitudes et dépendances, répétitions/configurations, critères fixés avant essai et exigences de rattachement aux anciennes archives. Une mesure future ne certifie pas rétroactivement ces archives.
- H7 : tests synthétiques des dates, doublons, échelles/unités/erreurs et durées, distinctions pose/empilement/extension, intégrité, chemins refusés, absence de réseau/pixels et maintien du refus de qualification même avec en-têtes riches ; illustrations publiques synthétiques ou conceptuelles seulement.
- H8 : exécuter le dossier sur les quatre copies locales, inspecter les produits privés, vérifier empreintes et reproductibilité ; consigner les éléments établis/inconnus sans publier les données réelles.
- H9 : mettre à jour tutoriel illustré, README, installation, contrats, validation et sources ; vérifier version, dépendances et confidentialité, committer la réalisation et publier sur GitHub code/documentation/exemples synthétiques uniquement.

La disponibilité d’un dossier de préparation n’achève pas la qualification temporelle. Sans preuves indépendantes applicables au firmware, au mode et à l’époque des observations, `time_validated`, `exposure_reference_verified` et `scientific_time_export_allowed` restent faux ; `clock_accuracy_seconds` et `mid_exposure_utc` restent inconnus.

Réalisation **0.9.0a1**, plan préalable **`a157beb`** :

- H1/H2 — faits : contrat de préparation, références FITS/Astropy et lecture des en-têtes des copies uniquement, sans pixels ni accès aux sources historiques.
- H3/H4 — faits : champs complets sélectionnés, commentaires/doublons, statuts et limites ; différences calendaires naïves séparées des temps physiques, aucune conversion ou précision inventée.
- H5/H6 — faits : six produits privés et canevas non ingéré, huit exigences et protocole illustré d’un essai futur ; rattachement historique distinct, aucun essai instrumental effectué.
- H7 — fait : 26 nouveaux cas, soit 223 tests, exemples et figures synthétiques/conceptuelles inspectés ; même les déclarations riches ne qualifient pas l’heure.
- H8 — fait : dossier produit sur quatre copies locales, workset et copies inchangés ; aucune preuve indépendante fournie à cette analyse, rapports réels privés.
- H9 — livré dans le commit de réalisation : tutoriel, contrats et Markdown actualisés, installation et confidentialité vérifiées, publication du code et illustrations synthétiques/conceptuelles uniquement.

Le passage à une qualification instrumentale exige une campagne distincte et des preuves revues. Ce lot n’achève ni la qualification des anciennes archives ni l’aptitude à une soumission scientifique.

## Lot de préparation 10 — fiche opérationnelle d’une future campagne temporelle

Plan du 16 novembre 2026, à committer avant réalisation. Le dossier logiciel 0.9 est déjà livré ; ne pas refaire l’audit ou inventer une mesure. Compléter la préparation par des documents et canevas d’essai, sans modifier le code d’analyse. Seuls le dossier temporel local déjà produit et les copies de travail de ces canevas seront utilisés ; aucun accès USB, réseau d’analyse ou acquisition instrumentale.

- CTP1 : recueillir, si disponibles, les moyens de référence et versions firmware/application. Les informations non fournies restent explicitement à confirmer ; aucun matériel ou configuration n’est supposé, aucune recommandation d’achat.
- CTP2 : livrer une fiche de décision avant essai : usage/tolérance, référence indépendante et incertitude, méthode événementielle, configurations, exclusions, durée de séance, responsable et revue. Distinguer « fiche complète » d’une qualification ou d’une autorisation automatisée.
- CTP3 : fournir des canevas publics vides de configuration, blocs planifiés, journal de mesures, budget d’incertitude et revue. Proposition 3 blocs de 10 répétitions à adapter avant essai ; aucune ligne de résultat réel ou fictivement mesuré.
- CTP4 : préparer un dossier privé de travail à partir du rapport temporel local, en conservant son empreinte et les inconnues. Ne pas rouvrir les FITS ou consulter leurs sources ; ne pas ingérer un canevas comme preuve dans `gar time-evidence`.
- CTP5 : illustrer la procédure dans le tutoriel, actualiser protocole/contrat/README et Markdown concernés ; contrôler structure des canevas, cohérence des blocs, liens, images et confidentialité. Les 223 tests restent le résultat du lot applicatif 0.9, sans nouveau résultat instrumental.
- CTP6 : committer les documents et canevas publics, publier sur GitHub et vérifier le commit distant ; le dossier privé, les informations de matériel et les réponses de configuration ne sont pas publiés.

Livrable visé : une campagne prête à être renseignée et revue, pas un essai exécuté. Sans référence, versions, tolérance et revue documentées, le départ de la campagne reste à décider par l’opérateur. Les anciennes archives restent temporellement non qualifiées.

Plan préalable **`0ad755c`**. CTP1 : informations non fournies conservées à confirmer, sans hypothèse de matériel. CTP2/CTP3 : fiche de décision et cinq canevas publics créés, blocs proposés sans mesures. CTP4 : dossier privé préparé depuis le rapport local existant, empreinte préservée ; aucun FITS rouvert. CTP5/CTP6 livrés dans le commit documentaire : tutoriel illustré et Markdown, contrôles des canevas/liens/confidentialité, puis publication distante vérifiée. Aucun changement applicatif ni essai instrumental ; les 223 tests restent le résultat du lot 0.9.

## Lot de travail 11 — prototype de mobiles entièrement synthétique et parcours débutant

Plan du 17 novembre 2026, à committer avant code et évaluation. La qualification instrumentale du temps reste ouverte ; ce lot de recherche utilise exclusivement des FITS fictifs locaux, monoplans et déjà dans un repère commun, avec temps relatifs fictifs connus. Aucun accès USB ou donnée réelle, aucune vitesse céleste ni soumission scientifique.

- M1 : définir manifeste synthétique explicite, empreintes et temps relatifs croissants ; commande `gar moving-synthetic`, entrées/sorties dans `local/`, sans liens, sans écrasement, sans réseau et avec conservation des fichiers avant/après. Exiger la déclaration synthétique et un marqueur FITS ; cela ne prouve pas l’origine d’un fichier arbitrairement réétiqueté.
- M2 : produire 18 séquences (six scénarios × graines 17, 23, 41), huit images 256×256 à cadence fictive de 10 s, fond 100 ADU et bruit gaussien sigma 2, PSF gaussienne sigma 1,3 pixel. Scénarios : deux mobiles isolés brillants, témoin sans mobile avec défauts, mobile absent sur deux images, mobile faible et mobile très lent, passage près d’une étoile, défauts communs de repérage jusqu’à 0,35 pixel. Nominal isolé et cas difficiles sont explicitement séparés.
- M3 : geler avant mesure la détection DAO (5 sigmas robustes, FWHM 3 pixels, séparation 5 pixels, marge 8 pixels, saturation 65 000 ADU). Retirer les sources présentes à moins de 2 pixels dans au moins la moitié des images ; documenter le risque de supprimer des mobiles lents ou proches d’étoiles.
- M4 : associer les détections restantes sans consulter la vérité injectée : hypothèses de mouvement rectiligne entre images séparées d’un ou deux pas, vitesse de 0,1 à 1,5 pixel/s fictive, voisin au plus à 1,5 pixel par image, au moins cinq images et couverture de 40 s fictives ; ajustement linéaire, RMS ≤0,75 pixel et P95 ≤1,5 pixel. Associations uniques par image, dédoublonnage déterministe par recouvrement des détections ; conserver les limites de confusion et de sélection par rayon.
- M5 : charger la vérité seulement après gel des candidats ; appariement un-à-un à une injection sur au moins cinq points visibles, erreur de position RMS ≤1 pixel et erreur vectorielle de vitesse ≤0,05 pixel/s. Rapporter injections retrouvées/manquées, faux candidats, faux positifs par image/surface/durée fictive, erreurs de position et vitesse, séparément par scénario/graine. Aucun réglage sur les résultats d’évaluation.
- M6 : critères exploratoires préenregistrés pour nominal et absences : retrouver les six mobiles nominaux et trois mobiles intermittents, zéro faux candidat sur les trois témoins sans mobile ; P95 de position ≤0,75 pixel et erreur vectorielle de vitesse ≤0,03 pixel/s sur les mobiles récupérés de ces cas. Scénarios faible/lent, mélange et défaut de repérage : résultats de sensibilité descriptifs, jamais cachés ou présentés comme acquis. Une insuffisance reste un résultat ; tout nouvel essai doit être distinct.
- M7 : tests synthétiques d’association, coordonnées et vitesses connues, absence de fuite de vérité, témoins/défauts, effectifs manquants, entrées invalides, intégrité et réseau interdit ; graphiques et animation issus des pixels fictifs, sans modifier les FITS. Pas de certification de performance sur le Seestar réel.
- M8 : produire rapports JSON/CSV/Markdown/SVG et exemple PNG/GIF réellement calculé, examiner les échecs, vérifier reproductibilité et installation ; conserver tous les produits sous `local/` sauf illustrations publiques fictives choisies.
- M9 : ajouter un parcours pédagogique « partir de zéro » pour un enfant de 10 ans : mots expliqués, étapes courtes, commandes copiables, résultats attendus, images légendées et dépannage. Permettre de récupérer le code, installer/reconstruire l’application complète et reproduire chaque module sur données fictives ; garder les détails techniques dans le tutoriel de référence. Vérifier la chaîne de reproduction, actualiser README/INSTALL/contrats/validation/sources.
- M10 : revue de confidentialité, commit de réalisation et publication GitHub vérifiée. La nouvelle interdiction d’accès USB du présent lot prévaut sur l’autorisation antérieure de lecture ; aucune donnée privée, valeur de firmware réelle ou configuration d’opérateur n’est publiée.

Le parcours débutant inclut des images à chaque grande étape (schémas explicitement conceptuels, graphiques et animation synthétiques). Il décrit une reconstruction à partir du code source public, sans prétendre qu’un paquet portable, une découverte ou une horloge qualifiée existent. Les critères de ce prototype ne sont pas une norme MPC et ne clôturent pas la phase 2 scientifique.

Réalisation **0.10.0a1**, plan préalable **`a072ff1`** :

- M1/M3/M4 — faits : moteur sur copies fictives, empreintes, détection et filtrage stationnaire, trajectoires et limites préenregistrées ; aucun accès USB ni observation réelle.
- M2/M5/M6 — faits : suite de 18 séquences et vérité séparée après gel des candidats ; six nominaux et trois intermittents retrouvés, zéro faux candidat sur témoins. Au total 16/21 injections retrouvées, cinq manquées faible/lent conservées ; critères inchangés. Témoin corrigé pour des flashs indépendants, essai initial conservé.
- M7/M8 — faits : 18 nouveaux cas, soit 241 tests ; rapports et PNG/GIF calculés, animation de huit images inspectée, outils graphiques facultatifs séparés du moteur. Absence de garanties pour les données réelles explicitée.
- M9 — fait : parcours complet débutant illustré, glossaire, installation, code source, missions pour tous les modules et dépannage ; 24 commandes de missions vérifiées sur des dossiers fictifs neufs. Les contrats et le tutoriel de référence conservent les détails techniques ; aucun test utilisateur avec un enfant n’est revendiqué.
- Vérification M8/M9 depuis une copie propre — faite : création explicite du dossier de travail ajoutée avant les tests, absente du premier parcours ; 241 tests et 24 commandes de missions réussis dans une nouvelle installation indépendante, dépendances cohérentes, figures et GIF reproduits.
- M10 — livré avec le commit de réalisation : installation/reconstruction, reproductibilité, confidentialité et documentation vérifiées, puis publication GitHub des seuls fichiers publics ; données et rapports privés inchangés.

La qualification de l’horloge et les performances de détection sur le Seestar réel restent ouvertes. Ce lot prépare l’algorithme sur des cas contrôlés et l’apprentissage de l’application, sans certifier les archives.

## Lot de travail 12 — limites du détecteur gelé, jeu synthétique indépendant

Plan du 17 novembre 2026 : **committer et publier ce plan sur GitHub avant de coder**, puis vérifier le commit distant. Tester le moteur 0.10 sans ajuster ses seuils, son filtrage ou son évaluation après les résultats. Les graines 101, 211, 307, 401 et 503 sont nouvelles par rapport au lot 11 ; elles sont utilisées une fois par condition, sans sélection des meilleures réalisations. Les mêmes champs et bruits par graine rendent les comparaisons appariées ; les cellules ne sont donc pas des essais indépendants entre elles. Ce lot teste une généralisation limitée du même modèle fictif, pas une validation indépendante par une autre équipe ou sur le Seestar.

- LDM1 : geler le protocole, les quatre lots, leurs paramètres et les empreintes du moteur avant génération. Empreintes SHA-256 du texte UTF-8 avec fins de ligne LF : `src/gar/moving.py` = `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67` ; `src/gar/moving_reports.py` = `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c`. Vérifier ces empreintes avant chaque exécution ; toute évolution du détecteur exige un nouveau plan et un nouvel essai.
- LDM2 : fabriquer **120 séquences / 960 images**, en quatre manifestes de moins de 64 séquences : grille luminosité/vitesse (60), bruit (20), géométrie (30), témoins (10). Huit images 256×256, temps fictifs 0 à 70 s par pas de 10 s, fond 100 ADU, PSF gaussienne sigma 1,3 pixel et 40 étoiles fixes dans le repère initial. Une seule injection mobile par séquence hors témoins, chemin initial `(50 + vitesse × temps, 85)` ; étoiles à au moins 14 pixels du trajet maximal de 84 pixels. Aucun Bayer, bruit de photons calibré ou flou de pose ajouté dans ce lot.
- LDM3 : grille de 12 conditions = pics de 12, 30, 120 ADU au-dessus du fond × vitesses horizontales de 0,03 ; 0,15 ; 0,5 ; 1,2 pixel/s fictive, bruit sigma 2. Balayage bruit : sigma 2, 4, 8, 16 ADU à pic 30 et vitesse 0,5. Ne pas appeler le rapport pic/bruit un rapport signal/bruit photométrique ou une magnitude ; conserver les 110 injections, y compris hors plage de recherche.
- LDM4 : six conditions géométriques à pic 120, vitesse 0,5, bruit sigma 2 : référence alignée ; dérive horizontale 0,05 puis 0,15 pixel/s ; rotation totale 0,5 puis 2 degrés autour de `(127,5 ; 127,5)` ; combinaison dérive 0,15 et rotation 2 degrés. Transformer analytiquement les centres de toutes les étoiles et du mobile, sans rééchantillonner les pixels. **Les cas non alignés violent volontairement l’hypothèse du prototype** : les présenter séparément comme stress, sans prétendre que le recalage est exécuté. Vérité = positions dans chaque image ; vitesse de référence = pente du meilleur ajustement linéaire de ces positions exactes. Une rotation peut rendre ce modèle imparfait ; ne pas attribuer automatiquement chaque échec au détecteur seul.
- LDM5 : témoins sans mobile, cinq graines chacun : étoiles/bruit seuls ; étoiles/bruit avec deux pixels chauds persistants, un flash ponctuel de position indépendante par image et une trace présente sur deux images seulement. Compter tous les candidats non appariés aux injections comme faux candidats pour cet exercice, y compris les étoiles entraînées par la géométrie ; un faux candidat peut être une étoile réelle de l’image fictive, pas un pixel inventé par le détecteur.
- LDM6 : exécuter le moteur gelé, construire les candidats avant lecture de la vérité, conserver les rapports natifs et leurs limites. Leur verdict de suite 18 séquences reste faux sur ces lots différents ; le bilan de limites doit être explicitement **descriptif**, sans verdict global de réussite scientifique. Rapporter pour chaque condition/graine retrouvés, manqués, faux candidats, erreurs de position/vitesse sur appariés, taux par image, mégapixel-image et heure fictive ; présenter `x/5`, sans interpoler une frontière de détection ni promettre une probabilité universelle à partir de cinq répétitions. Garder les sous-lots interrompus visibles et refuser de les agréger comme complets.
- LDM7 : préserver les empreintes des FITS, manifestes, vérité, protocole et rapports avant/après ; destinations nouvelles sous `local/`, liens/jonctions et écrasements refusés, aucune requête réseau d’analyse. Tests ciblés sur géométrie connue, séparation de vérité, contrôle du moteur gelé, complétude/agrégation et intégrité ; exécuter ensuite la suite logicielle appropriée. Les archives restent intactes. L’autorisation USB est limitée à la lecture, mais ce lot synthétique ne nécessite aucun accès au support externe.
- LDM8 : produire carte luminosité/vitesse, graphique bruit, bilan des faux candidats géométriques et animation comparative issus des véritables pixels fictifs et rapports gelés. Illustrer dans `docs/TUTORIEL.md` et le parcours dès 10 ans : questions simples, mots expliqués, commandes copiables, résultats attendus, erreurs conservées et limites. Distinguer graphiques calculés, données synthétiques et éventuels schémas ; aucune fausse capture d’écran.
- LDM9 : vérifier la reproductibilité, les commandes pédagogiques, les figures et la confidentialité ; actualiser README, contrats, validation et autres Markdown concernés. Commit de réalisation puis publication GitHub vérifiée. Seuls le code, le protocole et les illustrations synthétiques choisies sont publiés, sans FITS ou rapports privés. Décider du prochain lot à partir des limites observées, sans modifier rétroactivement ces essais.

Livrable : une carte descriptive des limites du **moteur inchangé**, avec tous les échecs et faux candidats visibles. L’horloge réelle, le budget d’erreur absolue, la photométrie et les exports scientifiques ne sont pas qualifiés par ce lot. Le logiciel reste en version 0.10.0a1 si seules les recettes du banc d’essai et la documentation évoluent.

Réalisation du lot 12, plan préalable publié **`6f3e6c5`** :

- LDM1–LDM5 — faits : moteur et rapports natifs inchangés, empreintes vérifiées ; 120 séquences, 960 images, 110 injections, cinq nouvelles graines et conditions gelées respectées. Aucun accès USB ni FITS réel.
- LDM6 — fait : bilans descriptifs par condition/graine, aucune réussite globale fabriquée. Dans la grille, 0/5 à vitesse 0,03 pour chaque pic ; à 12 ADU, un seul mobile retrouvé sur les vingt injections. Le bruit sigma 8/16 empêche la récupération du mobile à pic 30 ; les dérives hors alignement produisent 200 faux candidats, ou 194 avec rotation, sur cinq séquences par condition. Les dix témoins en donnent zéro, sans garantie universelle.
- LDM7/LDM8 — faits : 19 nouveaux cas, soit 260 tests réussis ; quatre PNG et un GIF de huit images issus des pixels et mesures fictifs, cadrage corrigé puis inspecté. Protocole détaillé et mission dès 10 ans illustrée, sans nouvelle dépendance ou modification du moteur.
- LDM9 — fait : reproduction depuis le code committé `615712e` sans modification suivie, sur dossiers neufs : 960 images identiques par empreinte, quatre rapports natifs et métriques identiques, cinq figures publiques identiques ; 27 commandes pédagogiques réussies. Les 200 faux candidats de dérive ont été rapprochés des 40 étoiles de chacun des cinq témoins. Confidentialité et documentation vérifiées ; publication GitHub des seuls fichiers publics avec le commit final, puis vérification distante. Les essais et rapports fictifs restent locaux.

La limite géométrique observée motive un prochain lot distinct « recalage puis recherche », sur données fictives et contrôles réservés, à planifier avant toute implémentation. Aucun réglage du détecteur n’est effectué dans ce lot de mesure.

## Lot de travail 13 — recalage des positions puis recherche de mobiles fictifs

Plan du 17 novembre 2026 : **committer, publier sur GitHub et vérifier le plan avant de coder**. Relier les fonctions existantes de recalage rigide et de recherche de mobiles dans une recette expérimentale distincte. Aucun changement de leurs seuils, aucune transformation des pixels FITS, aucune WCS ou heure réelle qualifiée. L’application reste 0.10.0a1 si seuls les exemples/tests/documents évoluent.

- RDM1 : geler les sources existantes (texte UTF-8, fins de ligne LF) : `registration.py` SHA-256 `23828292730f324a4a06ba5b247187fd21aa1eeb01bd8e4dfda90c46d3d709da`, `moving.py` `f492032e0188310484faaf372db4c96597fd7910ecd3821629edb8365f27be67`, `moving_reports.py` `b3b543591ad7cbe35dd0c08a92a8aee67b89888a1488f6b80fdbb354a0b6be0c`. Contrôler ces empreintes avant/après chaque essai ; toute évolution des moteurs demande un autre plan. Conserver les mêmes dépendances.
- RDM2 : générer **40 séquences / 320 images** : huit conditions × cinq nouvelles graines 607, 701, 809, 907, 1009. Huit images 256×256 aux secondes fictives 0, 10, …, 70 ; fond 100 ADU, bruit gaussien sigma 2, PSF sigma 1,3 pixel ; 80 étoiles de pics 500–1 500 ADU, centres initiaux entre 25 et 231, séparation ≥10 pixels et distance ≥14 pixels du trajet mobile. Mobile de pic 120, position initiale `(50 ; 85)`, vitesse `(0,5 ; 0,2)` pixel/s, sauf témoins sans mobile. Mêmes étoiles/bruits par graine pour comparer les conditions ; aucune indépendance statistique entre cellules revendiquée. Aucun Bayer, flou de pose ou modèle calibré du S50.
- RDM3 : conditions principales alignées, dérive horizontale 0,15 pixel/s, rotation totale 2 degrés, combinaison des deux ; rotation totale 8 degrés descriptive ; témoins sans mobile avec dérive, puis dérive+rotation 2 degrés ; contrôle négatif avec seulement 12 étoiles et dérive+rotation 2 degrés. Rotation autour de `(127,5 ; 127,5)`, puis translation, appliquées aux centres exacts lors de la génération. Garder tous les essais, sans choisir les graines qui réussissent.
- RDM4 : prendre la première image comme repère mesuré gelé. Pour chacune des sept autres, utiliser `registration.detect` puis `register_points`, avec leur séparation 25 % de contrôle avant hypothèses/ajustement. Ces contrôles sont réservés par pose, pas un groupe d’identités stellaires indépendant sur toute la série ; la référence mesurée commune porte des erreurs corrélées. Conserver effectifs, couverture, résidus, associations et refus. Aucun déplacement connu ou vérité injectée n’est fourni à l’ajustement. Les mobiles ne sont pas retirés des listes stellaires grâce aux réponses connues ; les associations et leurs limites restent celles du moteur existant.
- RDM5 : détecter les sources une seule fois par image avec `moving.detect_sources`. Branche avant : filtrage stationnaire puis trajectoires dans les coordonnées brutes. Branche après : appliquer aux mêmes détections la rotation/translation estimée, garder le recouvrement avec marge native de 8 pixels, puis les mêmes filtrage/association. Ne jamais rééchantillonner ni réécrire les FITS. Si un seul modèle de pose est refusé, bloquer la branche après de toute cette séquence ; ne pas supprimer discrètement des images ni remplacer par une transformation exacte/identité. Une branche bloquée est indisponible, pas un zéro faux candidat ou une réussite.
- RDM6 : construire **tous** les modèles et candidats avant de lire les coordonnées de vérité. Évaluer ensuite un-à-un avec les mêmes critères de `evaluate_tracks` : vérité brute transformée et sa pente linéaire pour l’avant ; positions initiales dans le repère de référence pour l’après. Comparer retrouvés/manqués, faux candidats, résidus de trajectoire, erreurs de position/vitesse et taux par image/surface/temps fictif. Compter les branches indisponibles séparément ; conserver les échecs hors seuil et les résultats conditionnels aux appariés. Les rotations peuvent courber la trajectoire brute ; ne pas confondre échec du modèle et absence de source.
- RDM7 : critères exploratoires fixés avant mesure, sans les ajuster : les 20 séquences principales doivent avoir leurs sept modèles acceptés, retrouver leurs 20 mobiles après recalage, sans faux candidat après ; P95 global des erreurs de position ≤0,3 pixel et erreur vectorielle maximale de vitesse ≤0,02 pixel/s sur ces appariés. Pour les dix témoins, modèles acceptés et zéro candidat après. Dans dérive et combinaison principales, réduire d’au moins 90 % le total de faux candidats si le total avant est non nul ; sinon réduction indéfinie, sans succès inventé. Les cinq négatifs doivent bloquer la branche après ; rotation 8 degrés descriptive, sans exigence ajoutée après résultat. Un critère non satisfait reste publié comme tel et ne vaut pas permission de régler les seuils.
- RDM8 : entrées et sorties nouvelles sous `local/`, sans liens/jonctions, empreintes des FITS/manifeste/vérité/plan et moteurs avant/après. Aucun réseau d’analyse ou accès USB nécessaire ; l’autorisation USB reste exclusivement en lecture seule, sans écriture, déplacement ou suppression. Tester géométrie connue, contrôle réservé, blocage, absence de fuite de vérité, comparabilité avant/après, intégrité et campagnes partielles ; exécuter la suite pertinente et reproduire le lot depuis le code committé.
- RDM9 : produire JSON/CSV/Markdown, bilans avant/après et animation synthétique (combinaison, graine 607 fixée à l’avance). Montrer le même fond de pixels inchangé avec positions projetées sur le repère de la première image ; étiqueter ce dessin comme superposition de coordonnées, pas comme image recalée. Ajouter une mission illustrée dès 10 ans et la procédure détaillée dans le tutoriel, mettre à jour les Markdown concernés. Vérifier images, commandes, résultats et confidentialité ; committer, publier GitHub et vérifier le commit distant, sans FITS ni rapports locaux.

Livrable : comparaison traçable avant/après du **recalage des coordonnées**, y compris les refus utiles, sur un nouveau jeu fictif. Les difficultés faible/lent du détecteur, la qualification temporelle instrumentale, le budget céleste absolu et les exports restent des chantiers distincts.

Réalisation du lot 13, plan préalable publié **`286af43`** :

- RDM1–RDM6 — faits : trois sources gelées inchangées, 40 séquences / 320 images et 30 injections selon les conditions prévues. Mêmes positions natives avant/après, contrôle réservé par pose, branche après bloquée dès un modèle refusé ; vérité lue seulement après tous les modèles et candidats. Aucun FITS réel, accès USB ou rééchantillonnage.
- RDM7 — résultat négatif global conservé : 15/20 principales disponibles après, leurs 15 mobiles retrouvés sans faux candidat ; cinq principales refusées pour contrôles dans trois quadrants. P95 principal conditionnel ≈0,0761 pixel, erreur vectorielle maximale ≈0,000895 pixel/s fictive. Dix témoins acceptés sans candidat après, cinq négatifs bloqués. Les sept séquences principales comparables de dérive/combinaison donnent 557 → 0 faux candidats et sept mobiles conservés ; la réduction globale sur les dix prévues est indéfinie. Aucun seuil n’a été changé ; code d’analyse 2 attendu.
- RDM8/RDM9 — réalisés : 17 nouveaux cas, soit 277 tests réussis ; quatre PNG et un GIF de coordonnées sur fond fixe, dont les refus et comparaisons appariées explicités. Mission dès 10 ans et protocole détaillé, Markdown actualisés, même application 0.10.0a1 et dépendances.
- Vérification finale — faite depuis le commit `6235af5` sans modification suivie : 30 commandes pédagogiques abouties avec leurs codes attendus, dont le code 2 de l’analyse ; 320 images régénérées identiques par empreinte, 40 rapports gelés et modèles/candidats identiques, même bilan avec critères globaux faux et cinq figures identiques. Confidentialité et liens vérifiés ; publication GitHub des seuls fichiers publics avec le commit documentaire final, puis contrôle distant. Les données et rapports restent locaux.

Prochain sujet identifié : sélection de contrôles mieux répartis, dans un autre lot préenregistré et avec un nouveau jeu, sans lever les exigences spatiales ou transformer les refus de cet essai en succès rétroactifs.

## Lot de travail 14 — réserver des contrôles spatialement répartis

Plan du 17 novembre 2026 : **committer, publier et vérifier ce plan sur GitHub avant le code**. Comparer l’ancienne partition et une partition spatiale dans une recette de recherche distincte, sans modifier les moteurs gelés ni les conclusions du lot 13. Les critères de qualité du recalage et le détecteur de mobiles restent inchangés. Aucun accès USB nécessaire ; son autorisation reste strictement en lecture seule. Toutes les données de calcul sont des fichiers fictifs locaux.

- ECS1 : conserver `src/gar/registration.py`, `moving.py`, `moving_reports.py` avec les empreintes du lot 13, et geler `examples/moving_registration.py` (SHA-256 du texte UTF-8/LF `c1f35892be3af3ecdaed09ec88bdcb5f7c7cc24ba69ec5d5b69ab98407f3870f`). Réutiliser détection, triangles, ajustement rigide, associations, critères et recherche existants. Ajouter la méthode spatiale dans les exemples expérimentaux, sans remplacer le comportement de `gar register` ou changer la version 0.10.0a1.
- ECS2 : sélectionner avant tout appariement/hypothèse/ajustement exactement `max(1, floor(N/4))` contrôles parmi les détections de la pose. Ranger les détections dans les intersections des quatre quadrants et des neuf cellules 3×3, à partir de leurs coordonnées mesurées. Permuter les indices dans chaque compartiment avec la graine fixe 20261116 ; parcourir cycliquement les quadrants dans l’ordre haut/bas des coordonnées `(qy,qx)` lexicographique et, dans chacun, les cellules `(cy,cx)` lexicographiques, en prenant un point du prochain compartiment non vide. Épuiser les compartiments sans réutiliser de point ; trier les indices choisis, réserver les autres à l’ajustement. Pas de vérité, de résidu ou de transformation connue dans la sélection ; aucune nouvelle partition tentée après refus. Les contrôles restent réservés par pose, sans indépendance globale des identités stellaires ou de la référence commune revendiquée.
- ECS3 : nouveau jeu de **50 séquences / 400 images**, cinq graines 1103, 1201, 1301, 1409, 1511. Reprendre les huit conditions et paramètres pixels/mobiles du lot 13 (dont 12 étoiles), avec 80 étoiles séparées de 10 pixels dans les champs ordinaires, puis deux négatifs sans mobile : 80 étoiles avec quadrant bas-gauche réellement vide (exclure tout centre ayant x<150 et y<150), et 40 étoiles confinées à la bande y=110…145. Les deux ont dérive 0,15 pixel/s et rotation totale 2 degrés. Limiter la génération à 100 000 propositions de centres par séquence et arrêter explicitement si le placement est impossible. Les mêmes champs/bruits par graine sont appariés entre conditions, sans indépendance statistique entre cellules revendiquée. Conserver toutes les réalisations.
- ECS4 : mêmes pixels, même référence mesurée de première image, mêmes détections natives et stellaires pour les deux méthodes. Comparer partition historique et spatiale pour chacune des sept poses suivantes, puis recherche des mêmes détections transformées si tous les modèles sont acceptés. Branches refusées indisponibles, sans transformation exacte/identité de secours et sans suppression de pose. Construire tous les modèles et candidats des deux méthodes avant lecture des réponses de vérité. Aucun FITS modifié ou rééchantillonné, aucun seuil abaissé.
- ECS5 : rapporter par méthode/condition/graine contrôles sélectionnés et associés, indices, cellules/quadrants, résidus, effectifs, disponibilité, mobiles retrouvés/manqués, faux candidats et erreurs sur appariés. Comparer les mêmes séquences lorsque les deux branches sont disponibles ; publier aussi les transitions refus→acceptation, acceptation→refus et les indisponibles. Un quadrant réellement vide ou une bande étroite ne doit pas devenir une réussite par fabrication de contrôle ou relâchement de couverture.
- ECS6 : critères exploratoires de la méthode spatiale fixés avant résultats : 20 principales disponibles, leurs 20 mobiles retrouvés, zéro faux candidat après, P95 global de position ≤0,3 pixel et erreur vectorielle maximale de vitesse ≤0,02 pixel/s ; dix témoins acceptés sans candidat ; les quinze négatifs (12 étoiles, quadrant vide, bande étroite) tous bloqués. Sur les principales acceptées par l’ancienne méthode, ne perdre aucun mobile récupéré et n’ajouter aucun faux candidat dans les mêmes séquences disponibles des deux côtés. Rotation 8 degrés descriptive. Conserver un échec de ces critères sans réglage a posteriori.
- ECS7 : tests de sélection déterministe, unicité/complément des ensembles, couverture et vrais manques, sélection antérieure aux ajustements, invariance du modèle aux contrôles perturbés avec partition figée, même détection pour deux méthodes, refus conservés, absence de fuite de vérité, intégrité et sorties locales nouvelles. Exécuter la suite appropriée et reproduire jeu, modèles/candidats, métriques et figures depuis le code committé. Rapports partiels visibles, pas de bilan complet fabriqué après interruption.
- ECS8 : illustrations synthétiques de la partition, disponibilité et comparaison, plus animation des contrôles par pose sur pixels fictifs (combinaison, graine 1103 fixée dans ce plan). Documenter commandes, codes, résultats et limites dans le tutoriel et une mission dès 10 ans ; mettre à jour les Markdown concernés. Revue de confidentialité, commit, publication GitHub et vérification du commit distant ; données et rapports sous `local/`.
- ECS9 : répondre concrètement au passage aux images Seestar dans un document de préparation : usages déjà possibles sur copies locales, différence essai exploratoire/mesure scientifique, échantillon actuel trop court, besoin d’une série compatible et adaptation explicite du traitement Bayer/du repère/des temps. Consulter uniquement les manifestes et documents locaux existants, sans ouvrir les FITS réels ou la clé. Proposer le **prochain lot** comme revue de faisabilité de cette série et préparation d’un essai réel si les conditions sont réunies, sans date inventée ni promesse de qualification horaire. Ne pas réétiqueter des observations réelles comme synthétiques et ne pas lancer leur détection dans ce lot.

Le livrable est une comparaison limitée de stratégies de contrôle, avec des négatifs vrais. Les archives Seestar sont déjà utilisées pour certains diagnostics ; une recherche exploratoire réelle demande une série adaptée et un module distinct, puis les usages scientifiques exigent les preuves temporelles et budgets d’erreur appropriés.

Réalisation du lot 14, plan préalable publié **`bbe9776`** :

- ECS1–ECS5 — faits : sources historiques inchangées ; partition de recherche quadrants/cellules réservée avant ajustement, 50 séquences / 400 images / 30 injections, mêmes détections pour les deux méthodes et vérité lue après tous les modèles/candidats. Contrôles et critères inchangés, refus conservés, aucune modification de FITS ou accès USB.
- ECS6 — critères exploratoires satisfaits sur le nouveau jeu : principales 17/20 historiques et 20/20 spatiales sur les mêmes images, vingt mobiles retrouvés sans faux candidat ; P95 ≈0,0776 pixel, erreur vectorielle maximale ≈0,00110 pixel/s fictive. Dix témoins acceptés sans candidat et quinze négatifs bloqués ; aucune régression sur les dix-sept principales comparables. L’ancien lot reste à 15/20 sur ses anciennes graines, sans réécriture.
- ECS7/ECS8 — faits : vingt nouveaux cas, soit 297 tests réussis ; illustrations de partition, disponibilité et vrais manques, GIF de contrôles et schéma conceptuel du passage Seestar. Un raccord de séquence dans le dessin des négatifs a été corrigé après inspection, sans changer les résultats. Mission dès 10 ans, protocole et Markdown actualisés, mêmes dépendances et application 0.10.0a1.
- ECS9 — fait : document de passage au réel, usages déjà disponibles, limites de l’échantillon actuel et deux étapes proposées (préparer une série compatible puis pilote exploratoire). Seuls le manifeste local existant et les documents ont été consultés pour cette préparation, sans FITS réel ou USB. Prochain lot proposé : revue de faisabilité de la série réelle et préparation du pilote selon les copies disponibles ; aucune date inventée.
- Vérification finale — faite depuis `74b57b0` sans modification suivie : 33 commandes pédagogiques avec codes attendus, 400 images régénérées identiques par empreinte, cinquante rapports gelés des deux méthodes, modèles/candidats et bilan identiques, cinq illustrations identiques dont le schéma conceptuel. Ancien code 2 et nouveau code 0 conservés ; confidentialité et liens vérifiés. Publication GitHub des seuls fichiers publics avec le commit documentaire final, puis vérification distante ; données et rapports restent sous `local/`.

## Lot de travail 15 — préparer au moins huit poses Seestar réelles

Plan du 17 novembre 2026 : **committer, publier et vérifier ce plan avant le code et la copie**. Préparer huit poses individuelles successives, sans lancer encore la recherche de mobiles, le recalage scientifique ou une qualification temporelle. L’utilisateur autorise la lecture du support Seestar pour les copies ; aucune écriture, création de cache/rapport, modification, suppression ou déplacement sur celui-ci. Tous les nouveaux produits restent sous `local/` du projet. Les sources historiques et outils gelés ne sont pas modifiés ; la version applicative reste 0.10.0a1 si seuls exemples/tests/documents sont ajoutés.

- SPR1 : utiliser exclusivement le manifeste local existant pour regrouper les séances avec `group_sessions` (seuil 1 800 s), sans nouveau parcours des archives. Le bilan local indique des groupes contenant au moins huit poses ; ce constat n’implique pas leur disponibilité physique ou leur qualité scientifique. Ne pas publier chemins, dates, coordonnées, noms de fichiers d’observation ou rapports réels.
- SPR2 : ajouter une recette de planification hors ligne : parmi les groupes de même configuration, garder les candidats primaires 2D, au moins huit fichiers/empreintes distincts, horodatages déclarés strictement croissants et écarts consécutifs ≤30 s dans le bloc retenu. Choisir le groupe admissible avec le plus de membres (départage par identifiant), puis le premier bloc chronologique de huit poses répondant aux critères. Aucun choix fondé sur la beauté, les pixels ou une détection d’objet. Nombre demandé configurable de 8 à 64, huit pour le pilote de ce lot. Consigner groupes candidats, règles, motifs et sélection, y compris un manque de données.
- SPR3 : exiger une racine source explicitement fournie dans le plan privé, sans ouvrir automatiquement la racine historique. La planification ne sonde aucune source, ne suit aucun chemin externe et refuse chemins relatifs dangereux, remontées, liens de sortie et écrasements. Après publication du plan, vérifier la liaison explicite au volume/support, puis uniquement les fichiers sélectionnés, sans parcours récursif de la clé. Si le support ou les fichiers sont absents/différents, conserver le constat et préparer les étapes indépendantes sans prétendre avoir copié.
- SPR4 : réutiliser `gar workset` pour la sélection explicite et la copie par flux `rb` vers de nouveaux fichiers locaux `xb`. Comparer empreintes historiques, sources avant/après, copies avant/après collecte d’en-têtes, taille et date de modification source ; préserver les sorties partielles en cas d’échec, sans nettoyer le support. Aucune association avec un empilement supposée ; la première pose de la série sera seulement une référence candidate pour un futur essai.
- SPR5 : auditer ensuite **uniquement les copies locales** : huit fichiers distincts, intégrité du workset/plan et HDU primaire, mêmes dimensions et configuration observée (instrument, cible, filtre, gain, mode, Bayer, BITPIX/BSCALE/BZERO), dates et durées déclarées cohérentes avec la sélection. Relever les inconnues, temps non qualifié, Bayer/mono/RGB et axes WCS présents/absents ; ne pas remplacer une information absente par une supposition. Vérifier lecture des pixels, forme, valeurs finies et comptages descriptifs ≥65 000, sans appeler ces comptages une saturation instrumentale étalonnée.
- SPR6 : produire un dossier privé de préparation JSON/CSV/Markdown et un aperçu local de la série, sans écriture de FITS. L’aperçu emploie une moyenne 2×2 pour l’affichage gris, un étirement fixé depuis la première pose, sans calibration ou dématriçage scientifique ; conserver les originaux/copies intacts et les différences de qualité visibles. Le statut « copies préparées » ne vaut ni champ commun validé sur étoiles, ni candidature de mobile, ni heure ou mesure scientifique qualifiée. Les images réelles et aperçus restent privés ; illustrations publiques synthétiques et schémas clairement étiquetés.
- SPR7 : tests publics synthétiques de sélection déterministe et chronologique, groupes incompatibles, doublons, dates/gaps, moins de huit, changement de source, chemins dangereux, absence d’accès source pendant plan/audit, intégrité des copies et en-têtes, lecture seule et rapports incomplets. Exemple public de douze poses fictives pour reproduire plan→copie→audit→aperçu avec les mêmes commandes. Vérifier la chaîne depuis le code committé et exécuter les tests pertinents ; distinguer les tests logiciels de l’état réel du pilote.
- SPR8 : tutoriel illustré dès 10 ans (mots, commandes, résultats, refus et limites), protocole détaillé, README/INSTALL/validation/données et Markdown concernés à jour. Revue des fichiers publics, commit, publication GitHub et vérification distante ; aucune archive ou rapport réel publié. Documenter le nombre préparé et l’état technique de manière privée ; la communication publique décrit la fonctionnalité et le statut sans exposer les observations.

Livrable : une série locale vérifiée d’au moins huit poses si les sources correspondent, avec un dossier préparatoire honnête et les limites de traitement. Le prochain lot pourra adapter explicitement la détection exploratoire réelle aux pixels/temps de cette série ; ne jamais réétiqueter les fichiers Seestar avec des marqueurs ou temps synthétiques.

### Complément autorisé — images réelles diffusées sous CC0

Autorisation explicite du mainteneur reçue pendant ce lot le 17 novembre 2026 : publier ces images privées comme exemples documentaires sous « Creative Commons Public Domain ». Employer **CC0 1.0 Universal**, outil Creative Commons de dédicace au domaine public pour ses propres œuvres. Cette autorisation constitue une exception précise à la règle des illustrations publiques synthétiques ; elle ne rend pas publics les chemins, en-têtes complets, coordonnées terrestres, rapports et archives FITS.

- SPR9 : committer et publier ce complément avant le code de diffusion. Préparer deux PNG publics depuis les copies locales autorisées : montage des huit poses et rendu de la première, intitulés neutres, moyenne 2×2 et étirement d’affichage commun, sans changer les FITS. Enlever toute métadonnée d’image héritée ; ne transmettre aucun en-tête FITS ou identifiant privé. Les pixels célestes eux-mêmes sont autorisés à la diffusion ; ne pas les présenter comme anonymes ou synthétiques.
- SPR10 : placer ces deux images dans un répertoire public dédié, avec liste exacte des fichiers et notice CC0 1.0, liens vers résumé et texte juridique Creative Commons, provenance autorisée et description des transformations. Le code et la documentation du projet conservent leur régime GPL sauf cette exception d’images explicitement listées. Vérifier les PNG, métadonnées, empreintes des copies avant/après, texte et séparation des licences ; actualiser le tutoriel pédagogique, politique des données et Markdown concernés, publier GitHub et contrôler le commit distant.

Réalisation du lot 15, plans préalables publiés **`594c19e`** et **`ae07304`** :

- SPR1–SPR4 — faits : sélection déterministe d’un premier bloc admissible de huit poses depuis le manifeste local, racine source explicitement liée, source accessible sur support amovible puis copie de ces huit fichiers seulement. Empreintes historiques/source avant/copie/source après concordantes, taille/date de modification source contrôlées. Les seules écritures sont locales ; aucun parcours récursif nouveau, fichier source réécrit, cache/rapport/dossier créé sur le support.
- SPR5/SPR6 — faits : audit sur copies locales uniquement, huit primaires 2D distinctes, configuration observée concordante, pixels lisibles et finis ; dossier et aperçu privés produits. `copies_prepared` vrai, mais recalage stellaire, recherche de mobile, heure et validation scientifique restent faux. Aucune donnée réelle réétiquetée en synthétique.
- SPR7/SPR8 — faits : 19 nouveaux tests entièrement fictifs, soit 316 tests réussis ; six commandes d’exercice avec douze poses inventées produisent huit copies et l’aperçu fictif. Tutoriel dès 10 ans et Markdown actualisés. Les étapes antérieures gardent leurs vérifications documentées ; reproduction des six ajouts depuis le code committé avant publication.
- SPR9/SPR10 — faits : deux PNG réels autorisés préparés sous CC0 1.0, montage et première pose, sans métadonnées PNG/EXIF, avec notice exacte et empreintes des images. Exception documentée dans AGENTS, politique des données et notice générale ; code/documentation hors images listées restent GPL. FITS, en-têtes, coordonnées, chemins et rapports ne sont pas publiés.
- Vérification finale — faite depuis **`2e57d18`**, sans modification suivie : six nouvelles commandes fictives réussies dans des dossiers neufs, douze images identiques par empreinte, huit copies fictives préparées. Plan et audit réels identiques, huit copies réelles intactes, trois figures publiques identiques (une fictive et deux réelles CC0), métadonnées PNG réelles vides. Aucun nouvel accès USB : ouverture et sondage du volume source bloqués pendant cette vérification. Les 33 anciennes commandes gardent leurs preuves précédentes ; elles ne sont pas déclarées rejouées ici. Licences, liens et confidentialité revus avant publication des seuls fichiers publics ; contrôle du commit distant après envoi.

## Lot 16 — premier pilote exploratoire de mobiles sur les huit copies réelles

Plan du 17 novembre 2026, à committer, publier et contrôler sur GitHub **avant tout code de ce lot**. Autorisation : exécuter le recalage puis la recherche exploratoire sur la série locale préparée au lot 15, avec tutoriel illustré dès 10 ans et Markdown à jour. Aucun accès au support externe n'est nécessaire : utiliser exclusivement le plan, le workset, l'audit et les huit copies déjà sous `local/`. Préserver les moteurs historiques et leurs protocoles ; le nouveau chemin d'analyse est une recette expérimentale distincte, pas un réétiquetage des observations en images fictives.

- PRM1 : figer les paramètres ci-dessous avant les résultats réels. Vérifier les empreintes des entrées, l'audit complet, huit à 64 copies distinctes primaires 2D, dimensions paires et configuration cohérente, pixels finis, Bayer déclaré GRBG/RGGB/GBRG/BGGR ou mono explicitement choisi. Refuser les entrées ambiguës, modifiées ou hors du répertoire local, sans consulter les chemins sources enregistrés. Recontrôler les en-têtes/temps contre l'audit, pas seulement faire confiance au statut JSON.
- PRM2 : voie exploratoire en intensité : moyenne des blocs 2×2, sans correction couleur, flat/dark ou photométrie qualifiée ; masquer tout bloc ayant un pixel natif non fini ou ≥65 000. Détection stellaire par `registration.detect` sur les pixels natifs, contrôle spatial `register_spatial` gelé avant ajustement ; première pose comme référence relative mesurée. Conserver les sept modèles, indices réservés, associations, couverture et résidus. Critères existants inchangés : au moins 20 associations d'ajustement et 10 de contrôle, médiane contrôle ≤0,75 pixel natif, P95 ≤1,5, au moins six cellules et quatre quadrants. Une pose refusée bloque toute la recherche alignée ; ne supprimer aucune pose et n'inventer aucune transformation de secours.
- PRM3 : détecter les sources mobiles avec `moving.detect_sources` sur le plan moyen 2×2 (5 sigma, FWHM 3 pixels réduits, marge 8, séparation 5, limite 500 sources), puis convertir les centres en pixels natifs par `2*x+0,5`. Transformer les positions par les modèles acceptés, sans rééchantillonnage des pixels pour les mesures. Garder uniquement les points dont la position est dans le recouvrement de toutes les poses avec marge native 16 pixels ; consigner les exclusions. Réutiliser les fonctions mathématiques de filtrage/association, jamais la commande réservée aux manifestes synthétiques.
- PRM4 : utiliser seulement les écarts relatifs calculés depuis les dates déclarées des copies, sans correction ni milieu de pose supposé ; conserver `clock_qualified: false`. Paramètres natifs gelés du moteur : suppression stationnaire dans 2 pixels sur au moins la moitié des poses ; vitesse 0,1 à 1,5 pixel natif par seconde **déclarée**, association 1,5 pixel, au moins cinq poses et 40 secondes déclarées, RMS ≤0,75 et P95 ≤1,5 pixel, maximum 100 000 hypothèses sans troncature silencieuse. Renommer explicitement les champs temporels hérités « fictifs » dans le rapport réel ; aucune vitesse physique, position céleste, identification d'objet ou soumission certifiée.
- PRM5 : produire un rapport privé JSON/CSV/Markdown avec progression, provenance et empreintes, détections, modèles, candidats et motifs de blocage. Distinguer recherche achevée sans candidat (`0`) et recherche indisponible (`2`), erreur/incomplétude (`1`). Toute candidature reste à revoir, jamais une découverte. Examiner visuellement les candidats et leurs voisinages si présents ; conserver aussi un résultat sans candidat, sans régler les seuils sur les observations. Recontrôler les copies à la fin, y compris après les dessins.
- PRM6 : produire GIF privé des huit poses réelles avant/après alignement avec étirement commun, repères de candidats s'il y en a et cadence de lecture artificielle explicite. Toute interpolation sert uniquement à l'affichage, sur dérivés en mémoire ; les FITS et les positions mesurées restent inchangés. Si recalage refusé, montrer seulement le clignotement brut avec motif, sans afficher un alignement fictif. Ajouter une figure lisible des contrôles et des vignettes pour les candidats éventuels. L'exception CC0 actuelle couvre deux PNG seulement : les nouveaux GIF/rapports réels restent locaux ; le tutoriel public illustre ce nouveau chemin avec des images fictives et peut réutiliser les deux PNG réels déjà autorisés.
- PRM7 : générer un nouveau petit jeu fictif Bayer à huit poses, avec dérive/rotation et un mobile connu, ainsi qu'un témoin sans mobile et un cas de contrôle insuffisant. Paramètres de génération indépendants des observations ; vérité séparée, jamais lue par l'analyse. Vérifier la récupération du mobile nominal, zéro candidat du témoin, refus du cas insuffisant, conversion native/réduite et aller-retour des transformations, domaine commun, absence de fuite de vérité, fichiers et temps incohérents, garde contre accès externe, lecture seule, intégrité et rapports partiels. Garder les échecs visibles et ne pas ajuster après résultat réel.
- PRM8 : tutoriel dès 10 ans expliquant alignement, étoile témoin, candidat et différence entre GIF et preuve ; commandes copiables, résultats attendus, refus et limites. Mettre à jour README, installation, passage au réel, préparation de série, validation, données et Markdown concernés. Exécuter les tests pertinents puis la suite, reproduire le nouvel exercice et les résultats/figures depuis un commit propre, revoir les fichiers publics, publier GitHub et contrôler le commit distant. Les anciens exercices gardent leurs preuves antérieures ; ne pas prétendre les avoir tous rejoués.

Livrable attendu : un premier résultat exploratoire honnête sur les huit copies locales, avec animation privée utilisable pour regarder la série, même si aucun mobile n'est trouvé ou si le recalage bloque la recherche. Ce lot ne qualifie pas les performances de détection réelles, l'horloge, la photométrie ou l'astrométrie absolue. Le logiciel reste en version 0.10.0a1 si seuls des exemples expérimentaux, tests et documents évoluent.

Réalisation du lot 16, plan préalable publié **`8f5a64b`** :

- PRM1–PRM5 — faits : recette distincte, réaudit strict des huit copies et des entrées ; moteurs et partition spatiale gelés, mêmes critères. Sept modèles réels acceptés, avec 64 à 77 contrôles dans neuf cellules et quatre quadrants, P95 entre environ 0,69 et 1,09 pixel natif. Recherche achevée avec **zéro candidat**, aucun seuil modifié après résultat. Temps déclarés non qualifiés, aucune identité ou découverte annoncée ; empreintes intactes et gardes sans accès externe, écriture FITS ou connexion réseau.
- PRM6 — fait : GIF réel privé de huit poses brutes et affichage aligné, cadence artificielle 600 ms, plus graphique de contrôles. Interpolation uniquement pour l'affichage ; mesures par transformation des positions. Aucun candidat réel à illustrer ou identifier. Les deux PNG CC0 antérieurs restent les seuls rendus réels publiés ; trois nouvelles figures publiques entièrement fictives.
- PRM7/PRM8 — faits : nouveau jeu Bayer fictif, mobile connu retrouvé, témoin sans candidat, cas insuffisant bloqué avec `null` et code 2 conservé. Dix-neuf tests nouveaux, suite de 335 tests réussie ; tutoriel dès 10 ans, neuf commandes, GIF/vignettes/contrôles et Markdown actualisés. Une correction d'appel dans le générateur fictif a conservé son essai partiel ; aucun moteur n'est ajusté sur les observations.
- Vérification finale — faite depuis **`80ada2e`**, sans modification suivie : **335 tests réussis en 83,31 s**, neuf nouvelles commandes aux codes attendus (dont 2 pour le refus), huit FITS du nominal identiques par empreinte, modèles/positions/candidat fictifs et trois figures publiques identiques. Pilote réel reproduit : sept modèles, mêmes positions, zéro candidat, trois figures privées identiques dont le GIF de huit poses à 600 ms, huit copies intactes et aucune tentative d'accès externe ou d'écriture FITS. Les 39 commandes antérieures gardent leurs preuves sans être toutes rejouées. Revue de 175 fichiers publics, 32 ancres Markdown et deux PNG CC0 inchangés sans métadonnées ; publication des seuls fichiers publics avec les preuves documentaires, puis contrôle du commit distant.

## Lot 17 — diffuser le GIF et les illustrations réels autorisés sous CC0

Le 17 novembre 2026, le mainteneur réaffirme expressément que les images réelles peuvent être publiées dans le domaine public et utilisées comme exemples. Cette autorisation couvre le GIF avant/après et les illustrations du pilote, au-delà des deux PNG initiaux. Plan à committer et publier avant le code de diffusion ; aucune nouvelle analyse de mobiles, injection, lecture USB ou modification des FITS.

- DMR1 : étendre la notice CC0 1.0 et les règles/documentations actuelles aux fichiers réels exactement listés. Conserver les deux PNG précédents et leurs empreintes ; ajouter le GIF réel de huit poses, sa première vue et le graphique des contrôles, issus du pilote reproduit du lot 16. Ne pas diffuser les journaux, en-têtes, positions, chemins, dates ou archives ; les pixels et graphiques expressément autorisés sont publics.
- DMR2 : ajouter un mode explicite `--public-cc0` au dessin existant, privé par défaut. Titres réels neutres CC0, sans mention « privé » ; aucune modification des mesures, modèles ou cadences. Rendu uniquement depuis les copies locales vérifiées et le rapport du pilote. Refuser le mode CC0 réel sur les exemples fictifs, conserver tous les tests publics fictifs. Nettoyer les métadonnées des PNG et celles qui ne sont pas nécessaires à l'animation GIF (conserver les paramètres de lecture et boucle).
- DMR3 : vérifier huit vues, 600 ms par vue, PNG sans métadonnées, absence de chemins/horodatages/en-têtes dans les médias et textes, intégrité des huit copies et du rapport avant/après, anciens PNG inchangés, notice et empreintes des nouveaux médias. Réexaminer visuellement les titres et figures ; rappeler zéro candidat aux seuils prévus, sans objet mobile découvert et sans nouvelle validation scientifique.
- DMR4 : intégrer les exemples réels au tutoriel dès 10 ans et au document du pilote, distinguer clairement GIF réel et exercice fictif, expliquer brut/aligné, interpolation d'affichage et cadence artificielle. Mettre à jour README, notice de licence, politique des données, gouvernance et Markdown concernés ; tests appropriés, reproduction du rendu depuis le code committé, revue publique, commit, publication GitHub et contrôle distant. Les résultats du lot 16 et les anciennes preuves restent conservés.

Réalisation du lot 17, plan préalable publié **`5c662ae`** :

- DMR1/DMR2 — faits : autorisation réaffirmée consignée, notice étendue à cinq médias exacts ; mode `--public-cc0` explicite, privé par défaut, refus des entrées fictives, titres réels CC0 et métadonnées nettoyées. Aucune modification des moteurs, de leurs mesures ou de la version applicative.
- DMR3/DMR4 — faits : trois nouveaux médias réels préparés et examinés, GIF de huit vues à 600 ms, deux PNG RGB sans métadonnées, copies et rapport intacts, anciens PNG inchangés, aucune tentative d'accès externe ou d'écriture FITS. Trois tests nouveaux entièrement fictifs ; **338 tests réussis en 78,93 s**. Tutoriel illustré dès 10 ans, notices et Markdown actualisés ; zéro candidat reste le résultat du lot 16, sans nouvelle recherche.
- Vérification finale — faite depuis **`305eeed`**, sans modification suivie : trois nouveaux médias CC0 régénérés identiques, deux PNG précédents inchangés, trois rendus privés par défaut identiques au lot 16. Cinq empreintes de notice et 36 ancres Markdown contrôlées, rapport et huit copies intacts, aucune nouvelle recherche. Le rendu CC0 garde zéro tentative d'accès externe ou d'écriture FITS. Revue de 178 fichiers publics, journaux séparés, notices et confidentialité vérifiés ; publication avec les preuves documentaires, puis contrôle du commit distant.

## Lot 18 — injections et récupération sur le fond des copies Seestar

Plan du 17 novembre 2026, à committer et publier sur **`codex/injections-seestar` avant le code**. Objectif : mesurer descriptivement ce que la détection/association retrouve dans des dérivés d'intensité des huit poses locales, **conditionnellement au recalage déjà accepté et gelé**. Ce n'est pas une validation de bout en bout du recalage, du capteur, de l'horloge ou des performances réelles universelles. Conserver le premier résultat naturel de zéro candidat. Aucun accès USB ou réseau d'analyse, aucune écriture FITS ; tous les dérivés et rapports mixtes restent sous `local/`.

- IR1 : figer les moteurs, la partition spatiale et la recette du pilote (`run_seestar_pilot.py`, empreinte texte LF `605504751a6bbc25ffd1134b4c55efcebf47baf31ce044b70c229f47c9553e08`). Vérifier rapport local complet, empreintes des huit copies et modèles acceptés, formes/dates/configuration de préparation ; exactement huit images de dimensions natives paires ≥512×512 et durée déclarée ≤120 s. Utiliser les modèles gelés pour passer entre repère natif et référence ; aucun réajustement fondé sur les ajouts.
- IR2 : produire un témoin sans ajout et **36 séquences à une injection chacune** : pics 3, 6, 12 fois le bruit sigma mesuré par le pilote dans la première image réduite, vitesses natives 0,03 / 0,15 / 0,5 / 1,2 pixel par seconde déclarée, trois départs fixes `(0,3L;0,3H)`, `(0,5L;0,5H)`, `(0,7L;0,7H)` et directions respectives 30°, 150°, 270°. Même trajet pour comparer les luminosités ; pas de choix d'emplacement après avoir regardé les réussites. Trois positions fixées ne sont ni trois nuits indépendantes ni une probabilité de détection universelle.
- IR3 : injection gaussienne circulaire de sigma **2,2 pixels natifs**, tronquée à cinq sigma, ajoutée dans les plans moyens 2×2 convertis en float32 ; centre source calculé par la transformation inverse à chaque temps déclaré. Ce modèle ne simule ni spectre Bayer, bruit de photons additionnel, traînée pendant la pose ou PSF instrumentale étalonnée. Conserver le masque original et la confusion avec les étoiles, sans déplacer une injection pour la rendre visible. Exiger que les huit positions et leur voisinage restent dans tous les champs avec marge native 32 pixels ; sinon consigner le cas indisponible, sans nouveau tirage. Écrire des `.npy` locaux sans pickle, jamais de FITS modifié ; prévoir environ 650 Mo pour le lot réel, plus rapports/figures.
- IR4 : séparer **génération → analyse → score**. La génération écrit dérivés, manifeste et vérité séparée. L'analyse ne reçoit pas la vérité ; elle vérifie les empreintes, charge les plans, applique les mêmes détecteur, conversion native, champ commun, suppression stationnaire et association gelés, puis écrit tous les candidats/rapports individuels et leurs empreintes avant tout score. Aucun marqueur `GARSYNTH` ou temps inventé n'est ajouté aux observations. Une limite ou un refus reste indisponible avec `null`, pas zéro ; un lot interrompu garde progression et produits partiels.
- IR5 : après gel de toute l'analyse, lire la vérité et apparier au plus un candidat à l'unique injection : au moins cinq points communs, RMS de position ≤1 pixel natif et erreur vectorielle de vitesse ≤0,05 pixel par seconde déclarée ; départage déterministe par erreur puis identifiant. Rapporter retrouvés, manqués parmi les disponibles, indisponibles, erreurs sur appariés et **candidats non associés**. Sur fond réel, un non-associé n'est pas automatiquement un faux positif ; sur le jeu fictif sans mobile naturel, ils peuvent être comptés comme faux candidats. Comparer le témoin au pilote naturel, sans considérer un zéro comme preuve de sensibilité.
- IR6 : bilan par pic/vitesse sur les trois positions prévues, avec nombres disponibles/manqués/bloqués et résultats individuels conservés. Aucun seuil de succès scientifique ou nouveau réglage sur les observations ; le cas 0,03 est sous la borne de vitesse du moteur et ses manques doivent rester visibles. Générer des cartes descriptives et une animation pour les exemples **préchoisis** pic 3 et 12, vitesse 0,5, position 1, ainsi que le témoin si utile ; afficher clairement « fond réel + ajout artificiel » ou « entièrement fictif ». Les cercles de vérité servent au dessin seulement après le score, pas à la recherche.
- IR7 : nouveau fond fictif à huit poses avec dérive/rotation, étoiles isolées hors des trois couloirs d'injection, cent étoiles et bruit inventé ; mêmes commandes sur ce fond pour le parcours public. Critères de vérification prévus : témoin sans candidat, récupération des trois injections brillantes à vitesse 0,5, aucun mobile récupéré à vitesse 0,03 ; autres conditions descriptives avec manques conservés. Tests entièrement fictifs : coordonnées/inversion, amplitude/masques, absence d'altération, déterminisme, isolement vérité, intégrité/chemins, modèles refusés, limites, erreurs/incomplétude et appariement unique ; conserver un échec de protocole sans ajuster sur le résultat réel.
- IR8 : tutoriel illustré dès 10 ans : cinq nouvelles commandes pour fabriquer le fond fictif, générer, analyser, scorer et dessiner ; expliquer ajout artificiel, témoin, manque et confusion, résultats attendus, erreurs et limites. Publier les figures fictives et réutiliser les cinq médias réels CC0 existants ; garder les nouveaux dérivés/animations mixtes, positions et rapports réels locaux. Bilan public agrégé sans chemins, dates ou coordonnées privés. Actualiser README, installation, validation, passage au réel, données et Markdown concernés.
- IR9 : tests pertinents puis suite complète ; reproduction du nouvel exercice, du lot réel et de ses figures depuis le code committé propre, empreintes des huit copies et sources gelées avant/après, revue de confidentialité et liens. Publier la branche, préparer une PR concrète vers `main`, vérifier son contenu et les contrôles disponibles puis fusionner après validation selon le travail accepté ; contrôler le commit distant. Les anciennes commandes gardent leurs preuves sans réexécution générale revendiquée. La version reste 0.10.0a1 si seules les recettes, tests et documents changent.

Réalisation du lot 18, plan préalable publié **`9344495`** :

- IR1–IR5 — faits : moteurs et recette du pilote gelés ; huit copies et rapport naturel intacts, aucun modèle réajusté, génération/analyse/score séparés, 37 résultats gelés avant lecture de la vérité. Un témoin et 36 injections par fond ; zéro tentative d'accès externe, écriture FITS ou réseau d'analyse sur le lot réel. Chargement NumPy sans pickle et contrôles de masque/type/formes/empreintes.
- IR6 — résultat descriptif conservé : fond réel, **10/36 ajouts artificiels retrouvés, 26 manqués, zéro indisponible et zéro candidat non associé**. Témoin exactement identique au pilote naturel, zéro candidat ; aucune découverte ajoutée et aucun seuil modifié. Les trois brillants nominaux sont retrouvés, tous les trop lents restent manqués ; les trois trajets ne sont pas des observations indépendantes. Dérivés et figures mixtes gardés locaux.
- IR7/IR8 — faits : nouveau fond entièrement fictif, **12/36 retrouvés, 24 manqués**, témoin sans candidat ; critères fictifs prévus satisfaits. Dix-neuf tests nouveaux, **357 tests réussis en 123,13 s**. Contraste d'affichage des vignettes amélioré après inspection, sans changement des mesures ; contrôle de dessin rejoué avec succès. Cinq commandes du tutoriel dès 10 ans, trois figures publiques fictives et Markdown concernés à jour ; les cinq médias CC0 réels restent inchangés.
- IR9 — vérification finale faite depuis **`7c663f7`**, sans modification suivie : **357 tests en 123,13 s**, cinq commandes aux codes 0, mêmes 296 dérivés et 37 rapports individuels par fond, bilans et trois figures de chaque fond identiques. Les temps relatifs sont vérifiés contre les dates déclarées après renforcement en revue. Copies, pilote naturel et cinq médias CC0 intacts ; zéro tentative d'accès externe/écriture FITS, 186 fichiers publics et 39 ancres contrôlés. Les 48 commandes précédentes conservent leurs preuves sans être toutes rejouées. Intégration par la [PR nº 1](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/1) vers `main`, avec revue interne des 22 fichiers et fusion conservant les commits de plan/protocole. Tests exécutés localement, aucun contrôle automatique GitHub configuré ; aucune qualification scientifique indépendante annoncée. Contrôle distant après intégration.

## Lot 19 — diagnostiquer les manques sans modifier la recherche

Plan du 17 novembre 2026, à committer et publier sur **`codex/diagnostic-manques` avant le code**. Lire les résultats gelés du lot 18 : sur fond réel, 10 ajouts retrouvés et 26 manqués, dont neuf sous la vitesse minimale et 17 autres à examiner. Aucun nouveau détecteur, association, injection, recalage ou réglage de seuil ; aucune nouvelle recherche sur images. Utiliser exclusivement copies, dérivés et rapports déjà locaux, sans accès USB ni réseau d'analyse.

- DM1 : figer les moteurs, le pilote et la recette d'injection (`injection_recovery.py`, empreinte texte LF `7f0ed216d7822180f88e2f761ffe95968805946f9771cc8b03effa8c8d842b94`). Exiger score complet, manifeste/rapport pilote cohérents et résultats individuels gelés ; vérifier leurs liens/empreintes, celles de la vérité, des dérivés et copies. Lire les réponses seulement après validation des candidats et du score déjà terminé. Recontrôler l'appariement mathématique enregistré sans relancer la détection ou les trajectoires ; préserver les comptes d'origine et les cas indisponibles.
- DM2 : suivre les positions déjà mesurées par image : détections brutes ramenées dans la référence par le modèle gelé, points dans le champ commun, puis points conservés après filtrage stationnaire. Vérifier que les tableaux filtrés sont des sous-ensembles ordonnés des précédents (tolérance numérique 10⁻⁹ pixel, sans modifier les positions) et que les nombres retirés correspondent. Aucun appel à `detect_sources`, `remove_stationary`, `find_tracks` ou `process` pour le diagnostic. Les données de pixels ne servent qu'aux dessins ultérieurs.
- DM3 : diagnostic de proximité après coup, avec rayon principal **1,5 pixel natif** (rayon d'association existant) et rayon de contexte **3 pixels** (rayon stellaire existant), sans toucher aux seuils du moteur. Conserver pour chaque étape/image la distance au point enregistré le plus proche et les effectifs/durées de support ; comparer aux cinq images et 40 secondes déclarées requis. Une proximité n'identifie pas nécessairement le point injecté. Relever aussi les sources proches dans le témoin sans ajout ; ce sont des indices de confusion possible, pas une preuve de cause astrophysique.
- DM4 : classer descriptivement les 36 injections avec leurs preuves, puis résumer les seuls manques : retrouvée ; indisponible ; hors plage de vitesse ou durée totale prévue ; support de proximité insuffisant dès les détections ; support perdu au champ commun ; support perdu au filtrage stationnaire ; support conservé sans trajectoire acceptée, cause interne non établie. Pour les manques dans le domaine, si l'étape limitante diffère entre rayons 1,5 et 3, classer « voisinage ambigu » et garder les deux constats. Les neuf vitesses 0,03 sont une exclusion suffisante du protocole, sans cacher d'autres pertes éventuelles. Ne pas transformer une absence de point proche en preuve de luminosité insuffisante ou une source témoin en confusion confirmée.
- DM5 : rapports privés JSON/CSV/Markdown, tableau par injection et preuves par image, progression/incomplétudes visibles, empreintes avant/après. Conserver les inconnues et ambiguïtés, aucun manque rebaptisé réussite ou candidat astronomique. Critère de contrôle du lot réel : réconcilier les 26 manques, les neuf hors vitesse et les 17 autres, sans préjuger de leur ventilation. Les nombres de récupérations, candidats et les anciens rapports ne changent pas ; les diagnostics ne sont ni nouvelles trajectoires ni causalités démontrées.
- DM6 : diagramme lisible des catégories et vignettes annotées en huit vues ; choisir pour chaque catégorie de manque le premier identifiant par ordre lexical, règle fixée avant résultat, sans sélection selon la beauté. Vert : position ajoutée connue après recherche ; bleu : point proche conservé ; orange : point proche retiré ; source du témoin indiquée séparément. Ajouter une matrice de présence aux trois étapes, légendes et limites ; interpolation uniquement pour l'affichage, cadence artificielle 600 ms si animation. Figures publiques entièrement fictives, cinq médias CC0 existants réutilisables ; nouveaux rapports/vues mixtes réels locaux, bilan public agrégé sans coordonnées privées.
- DM7 : tests entièrement fictifs de catégories connues, effectif/durée, voisinages/rayons et ambiguïtés, exclusion de vitesse, retrait stationnaire, confusion seulement possible, score incohérent, sous-ensembles corrompus, refus d'entrées incomplètes/modifiées/externes et absence d'appels aux fonctions de recherche. Réutiliser le fond fictif et les résultats du lot 18 pour le parcours public, sans changer ses critères ou seuils. Deux nouvelles commandes pédagogiques : diagnostic du score existant, puis dessin ; expliquer mots, résultats attendus et erreurs dès 10 ans, avec images et Markdown concernés à jour.
- DM8 : tests pertinents puis suite ; reproduction du diagnostic et des figures depuis un commit propre sur les deux jeux locaux, sans régénérer les injections réelles. Revue des fichiers publics, licences, liens et conservation des cinq médias CC0 ; publier la branche, ouvrir une PR vers `main`, revue interne et contrôles disponibles avant fusion, contrôle distant final. Les 53 commandes antérieures gardent leurs preuves sans être toutes rejouées. Version applicative et moteurs inchangés ; aucune validation scientifique indépendante ou performance universelle annoncée.

Réalisation du lot 19, plan préalable publié **`b69ca08`** :

- DM1–DM5 — faits : recettes et sources gelées inchangées, validation des scores/candidats avant ouverture des réponses, suivi des trois tableaux et des effectifs de champ commun/filtre sans appel de recherche ou d'analyse de pixels. Les 26 manques sont réconciliés : neuf hors vitesse ; pour les 17 autres, neuf supports de zéro image, quatre de deux, trois de trois et un de quatre, aux deux rayons. Aucun support supplémentaire perdu au champ commun ou au filtre dans ces 17 cas ; aucune source témoin enregistrée à trois pixels, sans preuve de cause physique unique. Dix récupérations et zéro candidat naturel inchangés.
- DM6/DM7 — faits : diagramme et vignettes en huit vues, premiers identifiants par catégorie fixés par règle lexicale. Trois figures publiques entièrement fictives ; vues mixtes réelles locales et cinq médias CC0 inchangés. Vingt-quatre nouveaux tests fictifs réussis, après isolation des listes partagées par deux scénarios inventés ; contrôles des effectifs de champ commun et de filtre inclus. Suite complète : **381 tests en 120,42 s**.
- DM8 — reproduction faite depuis **`234c439`**, sans modification suivie : deux commandes aux codes 0, mêmes diagnostics des 36 injections de chaque fond et mêmes bilans, trois figures identiques par fond, scores/candidats/dérivés/copies et cinq médias CC0 intacts. Zéro appel de recherche/analyse de pixels pour le diagnostic, accès externe/réseau ou écriture FITS/NPY. Revue de 193 fichiers publics et 43 ancres ; intégration par la [PR nº 2](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/2) vers `main`, avec revue interne des 20 fichiers et fusion conservant le commit de planification. Tests locaux ; aucun contrôle automatique GitHub configuré. Contrôle distant après intégration. Les moteurs et seuils restent intacts ; aucune nouvelle injection réelle ou exécution générale des 53 anciennes commandes, aucune qualification scientifique indépendante annoncée.

## Lot 20 — tracer les décisions internes du détecteur pour les 17 manques

Mission autonome autorisée le 17 novembre 2026 : coordinateur et trois sous-agents parallèles (diagnostic, vérification, pédagogie). Plan et fonctionnement dans AGENTS.md à committer et publier sur `codex/trace-detecteur` avant tout code ; contrôler le commit distant. Fin attendue : preuves descriptives pour les 17 manques dans le domaine, vérifications sur un nouveau jeu fictif indépendant, tutoriel illustré et publication GitHub contrôlée. Une cause interne peut rester inconnue ; aucune obligation de transformer les manques en réussites.

- TD1 : conserver les empreintes du moteur `moving.py`, du pilote, de l’injection et du diagnostic du lot 19 ; aucun changement dans ces sources, paramètres, version applicative, modèles, scores ou candidats. Partir des scores complets du lot 18 et du diagnostic du lot 19 validés avec leurs empreintes et 37 résultats gelés avant lecture des réponses. Les huit copies et dérivés existants sont les seules données réelles : pas d’accès USB, réseau d’analyse, FITS/NPY écrit ou nouvelle injection réelle.
- TD2 : recette séparée de trace sur plans réduits locaux, même masque des pixels non finis/saturés, même fond/bruit robuste, DAOStarFinder Photutils 3.1.1 et ses paramètres inchangés. Consigner version et empreintes des sources de bibliothèque utilisées ; isoler l’accès aux fonctions internes de cette version et refuser une version incompatible. Rejouer le détecteur sur chaque image choisie, comparer ses positions finales à celles déjà gelées (tolérance de sérialisation 10⁻⁹ pixel, aucun ajustement), sinon refuser le bilan. Aucune recherche ou association de trajectoires ; aucun candidat nouveau ou remplacé.
- TD3 : tracer les maxima bruts réellement proposés sans forcer de position grâce à la vérité ; valeurs de centroïde, netteté, rondeur, finitude, filtres de la bibliothèque et marge finale du projet. Vérifier que la reconstitution des filtres donne les mêmes sorties que le détecteur courant. Ensuite seulement rapprocher les traces des positions injectées (rayons natifs préexistants 1,5 et 3 pixels). Distinguer absence de maximum brut proche, rejet de valeurs non finies, forme, marge, point retenu ou ambiguïté ; conserver tous les motifs cumulés et les distances. Un maximum absent ne prouve pas à lui seul un seuil trop élevé, un effet de séparation, une faible luminosité ou une confusion. Ne pas forcer des centroïdes aux réponses ou relâcher un filtre pour obtenir une détection.
- TD4 : rapport privé JSON/CSV/Markdown par image et injection, présence aux étapes et bilan réconcilié des 17 manques, gardant les neuf exclusions de vitesse et dix récupérations en contexte inchangé. Ne pas agréger les images comme des essais indépendants. Résultats partiels/incomplets explicites, refus d’écraser, chemins hors local/liens/entrées modifiées refusés, empreintes avant/après. Le rejeu de pixels du lot 20 doit être distingué du diagnostic sans pixels du lot 19.
- TD5 : nouveau banc entièrement fictif indépendant des positions réelles, graines 2026111701 et 2026111702, images 96×96 : bruit inventé et sources gaussiennes faibles/brillantes, défaut ponctuel, source étirée, bord et pixels masqués. Ces cas sondent les portes du détecteur gelé sans régler les paramètres après résultat. Tester l’égalité avec le moteur sur chaque image, les raisons de rejet lorsqu’observables, les inconnues, la conversion réduite/native, les rayons et le refus de divergences/caches corrompus. Les statistiques de ce banc ne certifient pas la sensibilité instrumentale. Faire une revue contradictoire du code et des conclusions.
- TD6 : diagramme des portes et exemples calculés depuis le nouveau banc fictif, clairement étiquetés, sans fausse capture. Tutoriel dès 10 ans : expliquer maximum, forme, point retenu et inconnu ; commandes copiables avec sorties attendues, erreurs et limites. Ajouter une recette pour fabriquer/tracer/dessiner le banc fictif et une commande pour les caches existants ; nouvelles images publiques entièrement fictives, vues mixtes réelles locales. Actualiser les Markdown concernés et documenter les opérations réellement exécutées.
- TD7 : répartition exclusive : agent diagnostic = nouvelles recettes de trace dans `examples/trace_detector_decisions.py` et `examples/trace_scored_misses.py` ; agent vérification = `tests/test_detector_trace.py`, `examples/make_detector_trace_demo.py` et revue interne ; agent pédagogie = `examples/plot_detector_trace.py`, `docs/TRACE-DETECTEUR.md`, ajouts au tutoriel et au parcours débutant, figures `docs/images/exemple-trace-*`. Coordinateur = AGENTS/ROADMAP, intégration et autres MD, exécution protégée sur caches privés, vérification finale, commits et GitHub. Les agents communiquent leurs interfaces avant les travaux dépendants et ne modifient pas les fichiers des autres sans coordination.
- TD8 : tests ciblés puis suite complète, exécution des nouvelles commandes sur dossiers fictifs neufs et trace réelle des 17 manques ; vérifier l’égalité du rejeu et toutes les empreintes, absence d’appel d’association, d’accès externe/réseau et d’écriture scientifique. Reproduire le nouvel exercice et le bilan depuis un commit propre, inspecter les figures, auditer les fichiers publics, notices GPL et cinq médias CC0 inchangés. Publier la branche, ouvrir une PR, intégrer après revue et contrôles disponibles, vérifier main distant et local. Les 55 commandes précédentes gardent leurs preuves sans réexécution générale revendiquée ; revue interne uniquement, aucune qualification scientifique ou temporelle annoncée.

Réalisation du lot 20, plan préalable publié **`08219f0`** :

- TD1–TD4 — faits : moteurs et paramètres gelés, sources Photutils 3.1.1 épinglées, catalogue brut sans réponses forcées, filtres reconstruits comparés à la bibliothèque puis au moteur et aux listes enregistrées. Les 17 cas donnent 136 listes identiques : aux deux rayons, 115 images sans maximum brut proche et 21 avec point retenu ; aucun rejet de forme ou de marge proche observé. L'absence ne départage pas seuil, voisinage, séparation, masque ou bord. Motifs cumulés et discordances maximum/centroïde/rayons conservés ; scores, candidats et modèles inchangés.
- TD5/TD7 — faits : trois sous-agents parallèles sur fichiers distincts, coordination et intégration centrales. Nouveau banc indépendant de douze images, six situations et deux graines prévues. Revue contradictoire interne ayant renforcé complétude du protocole, comparaison native à 10⁻⁹ pixel et cohérence des figures. **42 nouveaux tests fictifs réussis en 25,32 s** ; un refus Windows sur dossiers temporaires a été levé par relance autorisée, sans modification des seuils.
- TD6 — fait : trois commandes fictives aux codes 0, deux PNG calculés et un schéma conceptuel, inspectés et expliqués dès 10 ans ; commande supplémentaire sur caches existants et limites dans les Markdown. Aux deux rayons du banc, deux retenus, quatre rejets de forme, deux rejets de marge et quatre absences de maximum proche. Ces comptes sont descriptifs et corrélés par graine.
- TD8 — reproduction faite depuis le commit propre **`f6ec207`** : **423 tests réussis en 139,60 s**, trois commandes pédagogiques aux codes 0, douze images et traces fictives identiques, deux PNG publics identiques, mêmes 17 cas et 136 traces sur le fond réel. Les 360 entrées et notices/médias surveillés sont préservés ; zéro appel d'association, filtre stationnaire ou injection, zéro accès externe/réseau et écriture FITS/NPY. Revue de 202 fichiers publics et 44 ancres ; publication de la branche et intégration par PR avec revue interne, puis contrôle distant. Aucun changement de moteur, seuil, version, score ou candidat ; les 55 anciennes commandes gardent leurs preuves sans être toutes rejouées. Aucun essai instrumental, utilisateur enfant ou qualification scientifique indépendante annoncé.

Intégration par la [PR nº 3](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/3) vers `main`, revue interne des 24 fichiers publics modifiés et fusion conservant le commit de planification. Tests locaux, aucun contrôle automatique GitHub configuré ; contrôle du commit distant et synchronisation locale après intégration.

## Lot 21 — diagnostiquer les 115 absences de maxima sans changer les seuils

Mandat du 17 novembre 2026 : coordinateur et trois agents parallèles, uniquement copies/dérivés/rapports locaux, sans USB. Plan et prolongement du mandat AGENTS à committer et publier sur `codex/absence-maxima` avant code ; contrôler le commit distant. Les 115 situations image-ajout du lot 20 sont une cohorte fixe, pas 115 objets ou essais indépendants ; conserver les 21 autres situations et les scores historiques en contexte. Critère de fin : réconcilier les 115 absences par portes numériques observables, en gardant les inconnues, avec jeu fictif indépendant, tutoriel illustré, tests et publication vérifiés.

- AM1 : geler moteurs, pilotes, injection, diagnostic et deux recettes de trace du lot 20 par empreintes, sans modifier leurs paramètres, version, scores, candidats ou modèles. Valider score complet, diagnostic 19 et trace 20 (dont 17 fichiers individuels, 136 preuves et empreintes) avant de sélectionner la cohorte. Ne pas faire confiance aux seuls bilans : reconstituer les preuves de proximité du lot 20 à partir des traces gelées. Aucun appel d'association, filtre stationnaire, recalage, nouvelle injection réelle, réseau d'analyse ou écriture FITS/NPY ; nouveaux détails réels privés.
- AM2 : recette distincte retraçant la création des maxima sur les mêmes plans : masque non fini/saturé, fond/bruit robuste, convolution avec le même noyau DAOStarFinder, seuil effectif inchangé. Reproduire le remplacement des pixels masqués par la valeur minimale dans le chercheur de pics, la comparaison au maximum circulaire de rayon 5 pixels réduits, le retrait du masque, le bord de la bibliothèque, la comparaison stricte `valeur > seuil`, puis le regroupement des plateaux et départage des égalités. Isoler les fonctions internes Photutils 3.1.1 et épingler aussi la source de convolution utilisée. Comparer la liste finale complète et ordonnée des graines à celle réellement proposée par la bibliothèque et la trace 20, et les points finaux aux positions enregistrées à 10⁻⁹ pixel natif près ; sinon bloquer le bilan. Aucun abaissement de seuil, désactivation de masque ou position forcée au détecteur.
- AM3 : calculer les cartes et graines sur toute l'image sans positions injectées ; ensuite seulement examiner les centres d'échantillonnage natifs dans les cercles existants de 1,5 et 3 pixels autour des réponses. Conserver effectifs par porte, valeurs de réponse convoluée et seuil, meilleurs échantillons et voisin plus élevé lorsqu'observable. Distinguer absence de maximum local dans ce cercle, retrait masque, bord, réponse sous/égale au seuil, regroupement/départage, maximum proposé ou voisinage non échantillonné. Le premier effectif nul est un constat d'étape, pas une cause physique exclusive : enregistrer aussi les obstacles simultanés et les discordances entre rayons. Ne pas appeler la réponse convoluée un flux, un rapport signal/bruit photométrique ou une magnitude ; une source voisine n'a pas d'identité démontrée.
- AM4 : rapports privés JSON/CSV/Markdown par image, progrès/incomplétude, cohortes et bilan des 115 absences, avec les 21 situations contextuelles intactes. L'étiquette est descriptive, tous les critères et ambiguïtés conservés ; ne pas forcer une explication unique ni requalifier une absence en succès scientifique. Chemins hors local, liens, entrées altérées et sorties existantes refusés, empreintes avant/après et états partiels conservés. Réutiliser les huit copies et dérivés déjà présents, pas de nouvelles observations.
- AM5 : nouveau banc entièrement fictif indépendant, graines 2026111801 et 2026111802, images 96×96, six situations prédéfinies : source isolée brillante, source faible, voisin plus brillant, source masquée, bord de bibliothèque, plateau/égalité. Paramètres de fabrication fixés avant analyse dans la recette, sans sélection de graines après résultat ; les intentions ne garantissent pas un verdict. Ajouter des cartes convoluées inventées directement pour les tests déterministes des comparaisons strictes, plateaux, masques et égalités. Vérifier les portes, les obstacles cumulés, les deux rayons, les positions réduites/natives, l'égalité exacte des graines et le refus des divergences, caches corrompus, incomplétudes et chemins externes. Aucun verdict de performance universelle.
- AM6 : trois agents sur fichiers distincts : diagnostic = `examples/trace_peak_creation.py` et `examples/diagnose_peak_absences.py` ; vérification = `examples/make_peak_absence_demo.py`, `tests/test_peak_absences.py` et revue contradictoire ; pédagogie = `examples/plot_peak_absences.py`, `docs/ABSENCES-MAXIMA.md`, ajouts TUTORIEL et DEMARRER-DE-ZERO, figures `docs/images/exemple-maxima-*`. Le coordinateur garde AGENTS/ROADMAP et autres MD, exécution protégée, intégration, commits et GitHub. Communiquer les schémas entre agents avant les dépendances, aucun changement des fichiers des autres, branche ou publication par les sous-agents.
- AM7 : tutoriel dès 10 ans avec trois commandes copiables fabriquer/tracer/dessiner, une commande pour les caches existants, mots expliqués, résultats réellement observés et limites. Schéma conceptuel et figures calculées sur données entièrement fictives, sans fausse capture ; les nouveaux rapports et vues mixtes réels restent locaux et les cinq médias CC0 existants inchangés. Expliquer que mesurer un voisin ou une réponse sous seuil ne prouve pas seul la cause physique de l'échec.
- AM8 : tests ciblés puis suite complète, exécuter les nouvelles commandes et les 115 diagnostics réels protégés avec contexte 21, vérifier les listes gelées et les empreintes. Reproduire depuis un commit propre, inspecter les figures, auditer les fichiers publics/licences/liens ; publier une PR, revue interne et contrôles disponibles avant intégration, puis contrôler main distant/local. Les 58 commandes antérieures conservent leurs preuves sans réexécution générale revendiquée. Aucun changement de seuil, moteur, version ou score ; revue interne, sans qualification temporelle/scientifique indépendante ni test enfant ou ordinateur vierge revendiqué.

Réalisation du lot 21, plan préalable publié **`4a5bd4b`** :

- AM1–AM4 — faits : validation des 17 traces individuelles et 136 preuves, cohorte fixe 115 et contexte 21 préservés ; mêmes graines complètes et ordonnées et positions finales. À 1,5 pixel : première porte vide locale 69, seuil 46 ; à 3 pixels : locale 47, seuil 68, soit 22 changements de lecture. Indépendamment de l'ordre, 105 cercles n'ont aucune réponse > seuil aux deux rayons ; les dix autres ont une réponse > seuil mais pas de maximum local proche, avec voisin plus haut enregistré dans les dix. Obstacles simultanés, non causes physiques exclusives ; aucun blocage complet par masque ou bord observé. Les 21 centres contextuels ont 20 graines dans le petit cercle et 21 dans le grand, distinction conservée.
- AM5/AM6 — faits : trois agents parallèles avec fichiers distincts, nouveau banc indépendant de douze images, graines et fabrication prévues conservées. **48 nouveaux tests fictifs réussis en 32,61 s**, cartes directes et images, comparaison des graines, contexte historique, corruptions, incomplétudes et dessins sans calcul de recherche. Revue interne ayant corrigé le drapeau de comparaison des traces et renforcé le contexte des neuf exclusions de vitesse ; contre-exemple des premières portes changeantes avec obstacles conservés.
- AM7 — fait : trois commandes aux codes 0, deux PNG calculés et un schéma conceptuel, inspectés et expliqués dès 10 ans. Les noms de scénarios décrivent leur fabrication, sans imposer leur verdict ; les différents rayons et les réponses numériques non photométriques sont expliqués. Les nouveaux détails réels restent privés et les cinq médias CC0 inchangés.
- AM8 — reproduction terminée depuis le commit propre **`f1f159f`** : **471 tests réussis en 172,63 s**, trois commandes aux codes 0, douze images et traces fictives et deux PNG identiques ; mêmes 17 cas, 136 traces, cohorte 115 et contexte 21 sur le fond réel. Les 380 entrées, traces et notices/médias surveillés sont préservés ; zéro appel d'association, filtre stationnaire ou injection, zéro accès externe/réseau et écriture FITS/NPY. Revue de 211 fichiers publics et 45 ancres ; branche dédiée et PR avec revue interne avant intégration, puis contrôle distant/local. Les 58 anciennes commandes gardent leurs preuves sans être toutes rejouées. Aucun changement de moteur, seuil, version, score ou candidat, aucune qualification scientifique indépendante ou essai enfant/ordinateur vierge annoncé.

Suite proposée après ce lot, à planifier séparément : traitement exploratoire en lot des séries compatibles déjà disponibles en copies locales. Sélection depuis les manifestes sans USB, analyse séparée par séance/configuration avec reprise et refus explicites, bilan consultable avec images/GIF et revue humaine. Ce jalon reste distinct de la qualification temporelle, photométrique et des exports scientifiques ; aucun traitement global nouveau n'est lancé par le lot 21.

Précision demandée par le mainteneur pendant la finalisation : la capacité de détection devra être vérifiée sur injections réservées, témoins et, si disponible dans les copies locales, série avec objet connu. Retrouver un objet connu constitue un contrôle positif ; zéro candidat naturel n'est pas une preuve de sensibilité. Prévoir ensuite un module distinct d'identification possible : positions célestes contrôlées, temps et site d'observation avec leurs incertitudes, comparaison de trajectoire aux objets connus via SkyBoT et vérification d'éphémérides Horizons. Désignation proposée, ambiguïtés et absence de correspondance restent explicites ; aucune découverte ou identité certaine par simple proximité. Cette proposition n'exécute aucune requête d'observation et ne change pas le périmètre logiciel du lot 21.

Intégration du lot 21 par la [PR nº 4](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/4) vers `main`, après revue interne des 23 fichiers modifiés. La fusion conserve le plan publié avant code ; tests locaux, aucun contrôle automatique GitHub configuré, contrôle du commit distant et synchronisation locale après intégration.

## Lot 22 — éprouver la détection sur des déplacements astronomiques représentatifs

Mandat du 17 novembre 2026, trois agents et coordinateur. Plan et autorisation AGENTS à committer, publier sur `codex/mobiles-realistes` et contrôler avant code. Seuils, moteurs et anciens résultats gelés. Le mainteneur autorise maintenant la lecture du support pour prendre des copies : sélectionner seulement depuis les manifestes locaux existants, sans parcours récursif ni écriture source, puis travailler sur copies. Critère de fin : bilan reproductible de couverture du domaine et récupération, y compris échec d'aptitude ; ne pas promettre une validation positive quand les mouvements visés sont hors du domaine du moteur.

- MR1 : figer les recettes et moteurs historiques par empreintes. Références : documentation primaire SkyBoT (quelques à plusieurs dizaines de secondes d'arc par heure pour la ceinture principale), spécifications S50 et en-têtes locaux. Scénarios angulaires **10, 30, 60 et 900 secondes d'arc/heure**, sans identité d'objet ni éphéméride observée. Les trois premiers sondent les déplacements lents ; 900 est un contraste rapide, pas un taux typique de tous les astéroïdes. Échelle nominale `206264,806247 × taille_pixel_mm / focale_mm`, valeurs déclarées 2,9 µm/250 mm pour l'exercice (~2,393″/pixel natif), contrôlées contre les copies réelles ; aucune calibration absolue ou heure UTC qualifiée. Comparer explicitement aux bornes existantes 0,1–1,5 pixel natif/seconde déclarée et au filtre stationnaire.
- MR2 : contextes réels préchoisis sans regarder les résultats : huit copies du pilote existant ; premier bloc admissible de huit de l'autre séance du manifeste local ; dernier bloc admissible de huit de la plus grande séance, distinct des copies initiales. Même champ possible, configurations/sites/heures déclarés distincts ne prouvent pas nuits indépendantes ou exactitude du site. Si sélection/support absent, conserver un refus, ne pas fabriquer de copie ou changer la règle. Pour les 16 nouvelles copies au plus : vérifier liaison à la racine source connue, fichiers réguliers sans liens, SHA historique/source avant/copie/source après et tailles/dates. Aucun rapport/cache/dossier sur le support. Exécuter audit et pilote existants sur les nouvelles copies ; tout recalage refusé bloque ce contexte sans abaisser les critères. Aucun accès source lors des analyses et reproductions suivantes.
- MR3 : nouvelle recette séparée à huit poses par contexte, recalage accepté puis gelé. Un témoin naturel et **18 ajouts** : quatre vitesses angulaires × deux pics (6 et 12 fois le sigma initial réduit) × deux trajets fixes ; plus deux contrôles techniques brillants à 0,5 pixel natif/s. Départs `(0,35L;0,35H)` à 30° et `(0,65L;0,65H)` à 150°, aucune réimplantation pour réussir. Profil gaussien sigma natif 2,2 ; pour les 16 cas angulaires, moyenne de sept positions régulièrement espacées sur l'exposition déclarée, à flux du modèle conservé. Cette traînée modélisée est centrée sur le temps relatif de l'injection sans qualifier le sens physique de DATE-OBS. Contrôles techniques sans traînée explicitement séparés des simulations astronomiques ; bruit de photons/couleur/Bayer/PSF exacte non simulés. Masques originaux, marge 32, nouveaux dérivés float32 `.npy` locaux, aucun FITS réécrit.
- MR4 : séparer génération, analyse aveugle puis score ; toutes les 19 séries et empreintes des candidats sont gelées avant ouverture des réponses. Réutiliser détecteur, conversion, champ commun, filtre stationnaire et association inchangés, jamais vérité pour retirer les étoiles ou recaler. Appariement existant : cinq points, RMS position ≤1 pixel natif et erreur vectorielle vitesse ≤0,05 pixel/s déclarée. Distinguer récupérations, manques hors/dans domaine, indisponibles et candidats non associés (pas automatiquement faux sur fond réel). Préserver le témoin naturel ; examiner tout candidat naturel éventuel avec figures privées, sans identification ni découverte automatique.
- MR5 : nouveau fond entièrement fictif indépendant, huit poses Bayer avec dérive/rotation et graines 2026111901/2026111902 pour deux contextes. Mêmes conditions et cadence fictive de 10 s ; paramètres et critères fixés avant résultat. Contrôles logiciels : deux contrôles techniques brillants récupérés par contexte fictif, témoins sans candidat, aucun cas lent 10/30/60 récupéré puisque hors vitesse prévue. Les cas 900, trajectoires près d'étoiles et différents fonds restent descriptifs avec les échecs visibles ; pas de seuil abaissé. Rapport d'aptitude pour les mouvements lents doit rester négatif si exclus du moteur, même si le code fonctionne ; aucune probabilité universelle sur deux graines ou trois blocs réels.
- MR6 : tests entièrement fictifs de conversion d'unités, domaine, exposition/traînée et flux du modèle, séparation des réponses, déterminisme, seuils gelés, appariement et candidats, masques/intégrité/chemins, incomplétudes et refus. Vérifier des traces proches d'étoiles sans les présenter comme confusion astrophysique prouvée. Les catalogues d'objets connus ne sont pas disponibles localement pour ce lot : signaler le contrôle positif naturel comme non réalisé, ne pas attribuer de nom à un point ajouté. Aucune requête avec champ/date/site privés à SkyBoT ou Horizons sans mandat distinct.
- MR7 : agent expérience = `examples/realistic_motions.py` (générer/analyser/scorer), agent vérification = `examples/make_realistic_motion_demo.py` et `tests/test_realistic_motions.py` plus revue contradictoire ; agent pédagogie = `examples/plot_realistic_motions.py`, `docs/MOBILES-REALISTES.md`, TUTORIEL28, mission DEMARRER-DE-ZERO et figures `exemple-realistes-*`. Coordinateur : préparation protégée des deux nouveaux contextes depuis manifestes, copies/audits/pilotes, autres Markdown et intégration. Fichiers distincts, interfaces communiquées tôt, aucun commit/branche/push des agents.
- MR8 : tutoriel illustré dès 10 ans expliquant vitesse angulaire, pixel, domaine, témoin et contrôle positif, nouvelles commandes copiables et résultats/erreurs réels. Figures/GIF publics entièrement fictifs ; nouveaux rapports, dérivés, coordonnées et médias réels privés, cinq médias CC0 inchangés. Tests ciblés puis suite, reproduction des nouveaux exercices et lots réels depuis commit propre sans relire le support, empreintes avant/après, revue licences/liens/confidentialité, publication PR puis intégration et vérification distant/local. Les 61 commandes antérieures gardent leurs preuves sans réexécution générale revendiquée. Aptitude réelle, datation et erreurs restent distinctes des tests logiciels.

### Complément de préparation — contexte hors contrat d'injection

Avant toute génération réelle, les trois pilotes ont accepté leur recalage et donné zéro candidat naturel. Le contrôle préalable de l'injection refuse cependant le contexte C : huit poses sur environ 139,4 secondes déclarées, au-delà des 120 secondes du contrat historique réutilisé. A et B couvrent environ 88,3 et 87,6 secondes. Consigner ce constat et publier ce complément avant d'adapter le lanceur privé : continuer A/B, garder C et ses 18 ajouts prévus comme indisponibles, sans relâcher la durée, modifier le moteur, réécrire les temps ou choisir un remplacement. Les seize copies supplémentaires restent intègres et utiles au constat ; aucune nouvelle lecture du support nécessaire. Ce refus du banc est distinct d'un échec du recalage ou d'une absence d'objet.

Réalisation du lot 22, plans préalables publiés **`082e162`** et **`e823f6c`** :

- MR1/MR3/MR4 — faits : échelle déclarée ~2,393″/pixel, domaine ~861–12 920″/h, 19 séries par contexte et 18 injections, sept échantillons de traînée pour les cas angulaires. Génération/analyse/score séparés, 19 candidats gelés avant les réponses, aucun moteur ou seuil historique changé. Les vitesses 10/30/60″/h sont hors domaine ; la réussite du code ne devient pas une aptitude scientifique.
- MR2 — fait : seize sources sélectionnées uniquement depuis le manifeste local, ouvertes `rb`, empreintes historique/avant/copie/après et taille/date préservées. Deux nouveaux blocs copiés et audités, trois pilotes naturels acceptés avec zéro candidat. C refusé par le contrat d'injection à 139,4 s, avec 18 cas indisponibles conservés ; aucun changement de durée ou nouvelle sélection. Toutes analyses suivantes sur copies locales, accès au support bloqué.
- MR5/MR6 — faits : deux nouveaux contextes fictifs indépendants du réel, graines et fabrication prévues, critères logiciels satisfaits : 2/2 contrôles techniques et 0/12 lents chacun, témoins zéro identiques. Bilans descriptifs 3/18 et 2/18 récupérations. **46 nouveaux tests fictifs réussis en 37,02 s** ; revue ayant renforcé les empreintes finales des candidats, inconnues `None` et groupes des figures. Aucun contrôle positif naturel connu disponible.
- MR7 — fait : trois agents sur fichiers distincts, neuf commandes du parcours aux codes 0, deux PNG, un GIF huit vues à 600 ms et un schéma conceptuel, inspectés. Les nouvelles images publiques sont fictives, médias réels nouveaux et détails privés ; cinq médias CC0 anciens inchangés.
- MR8 — reproduction terminée depuis le commit propre **`61cac96`** : **517 tests réussis en 210,82 s**, neuf commandes aux codes 0, seize FITS fictifs identiques, mêmes 152 dérivés et 19 rapports candidats par fond, mêmes scores et trois figures par fond, sur deux fonds fictifs et deux fonds réels. A5/18 et B4/18, dont 0/12 lents et 2/2 techniques chacun, 3/4 puis 2/4 à 900″/h, zéro non-associé et témoins naturels identiques sans candidat ; C reste refusé avec 18 indisponibles. Les 379 entrées et anciens dérivés surveillés et cinq médias CC0 sont intacts ; zéro accès externe/réseau, écriture FITS ou ancien NPY. Les seize copies source ne sont pas répétées et le support n'est pas relu pendant la reproduction. Revue de 220 fichiers publics et 46 ancres ; branche et PR avec revue interne puis contrôle distant/local. Les 61 anciennes commandes gardent leurs preuves sans être toutes rejouées. Aptitude aux mouvements lents négative ; aucun contrôle positif naturel, qualification scientifique indépendante ou test enfant/ordinateur vierge annoncé.

Suite proposée, hors du présent mandat à seuils gelés : concevoir un protocole distinct couvrant réellement les mouvements lents, avec critères fixés avant essai, données réservées et contrôle positif naturel lorsque disponible. Conserver le moteur et tous les présents résultats comme référence, avant de décider d'une recherche générale dans les archives. Aucune adaptation de seuil ou filtre n'est effectuée par ce lot.

### Complément demandé — adoption de SemVer

Demande explicite du mainteneur le 17 novembre 2026 pendant la finalisation : appliquer SemVer à partir de maintenant. Publier ce plan avant les changements de versionnage : créer `VERSION` avec la version publique canonique `0.10.0-alpha.1`, documenter SemVer 2.0.0, surface publique CLI/contrats et limites avant 1.0, règle de progression et immutabilité des versions publiées ; conserver l'équivalent Python PEP 440 `0.10.0a1` dans le paquet et vérifier l'équivalence. Ajouter un journal des changements non publiés, procédure de release et consignes persistantes dans AGENTS, liens README/CONTRIBUTING et explication illustrée du tutoriel. Aucun tag/release/PyPI publié par cette adoption, aucun renommage rétroactif ou modification des anciens résultats, du moteur ou des seuils. Les 517 tests du code restent ceux du commit `61cac96` ; contrôler séparément la cohérence des versions et les Markdown.

Réalisation SemVer, plan préalable publié **`f743e8b`** : VERSION, VERSIONING et CHANGELOG créés, périmètre public et progression précisés, consignes et tutoriels illustrés actualisés. Équivalence vérifiée entre `0.10.0-alpha.1`, `pyproject.toml`, `gar.__version__` et métadonnées installées `0.10.0a1` via `packaging.version.Version`. Aucun changement des sources scientifiques ou tests depuis `61cac96`, aucun tag/release créé. Revue publique après adoption : 224 fichiers, liens et SVG valides ; les 517 tests et reproductions restent explicitement attribués à leur commit source.

Intégration par la [PR nº 5](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/5) vers `main`, après revue interne des 27 fichiers modifiés incluant la politique SemVer. La fusion conserve les plans préalables et les preuves ; tests locaux, aucun contrôle automatique GitHub configuré, contrôle du commit distant et synchronisation locale après intégration. Aucune release ou tag n'est créé par cette PR.

## Lot 23 — profil expérimental pour mobiles lents

Mandat du 17 novembre 2026. Publier ce plan sur `codex/profil-mobiles-lents` et contrôler son commit distant avant le code. Trois agents sur fichiers distincts, intégration centrale. Le profil historique reste intact ; les nouveaux critères ci-dessous ne le remplacent pas. Critère de fin : nouveau profil reproductible, bilan des récupérations et témoins, échecs/refus conservés, tutoriel illustré, revue interne et GitHub à jour. Une aptitude positive n'est pas garantie.

- ML1 : version cible compatible `0.11.0-alpha.1` (Python `0.11.0a1`), sans tag/release. Conserver par empreintes les anciens moteurs, pilote, recettes, copies et résultats. Nouveau contrat de huit poses : durée totale 1800–2700 s déclarées, intervalles 240–360 s. Refuser les séries courtes, optiques incohérentes, heures non croissantes et doublons ; ne pas assouplir l'ancien contrat de 120 s. Échelle nominale déclarée, pas une calibration absolue ou temporelle.
- ML2 : deux séries réelles déterministes, une par séance déjà décrite dans le manifeste local : depuis la première pose de chaque séance, choisir le fichier temporellement le plus proche de chacun des huit instants `début + 300*k` secondes, départ inclus ; égalités départagées par heure puis identifiant. Unicité, durées et intervalles contrôlés avant copie ; refus sans remplacement si indisponible. Au plus seize copies, sources explicites régulières sans liens, empreintes historique/avant/copie/après et taille/date conservées ; jamais de parcours récursif ou écriture du support. Analyses et reproduction ensuite uniquement locales. Deux séances du même champ ne sont pas deux nuits indépendantes.
- ML3 : réutiliser détection stellaire et recalage spatial gelés, sans forcer les points avec les réponses. Geler les sept modèles acceptés avant injections ; refus de recalage conservé. Détection mobile historique réutilisée sans changement (5 sigma, FWHM 3 réduits, séparation 5 réduits, marge 8, plafond 500). Nouvelle association sans suppression stationnaire préalable : graines entre poses séparées d'au moins la moitié de la durée totale, plage nominale 5–120 secondes d'arc/heure, rayon 1,5 pixel natif, deux réajustements linéaires, au moins six poses et 1800 s de support, déplacement ajusté au moins 1,5 pixel natif, RMS ≤0,75 et P95 ≤1,5 pixel. Comparer ajustement fixe/linéaire : amélioration de somme des carrés divisée par `max(0,25²; SSE_linéaire/(2*n-4))` au moins 25 ; plancher expérimental, pas une incertitude instrumentale calibrée. Plafond 100000 hypothèses avec refus explicite, dédoublonnage déterministe par points partagés, limites et ambiguïtés documentées.
- ML4 : nouvelle expérience génération/analyse aveugle/score séparées. Par contexte, témoin sans ajout et douze ajouts : 10/30/60″/h × pics 6/12 sigma initial × deux départs (0,35L;0,35H) à 30° et (0,65L;0,65H) à 150°. Réutiliser le modèle d'injection à sept échantillons, sigma natif 2,2, flux modèle conservé, aucune replantation après résultat. Marge 32 et champ commun ; cas hors champ indisponibles, pas des manques. Réponses ouvertes après gel de tous les candidats. Score : au moins six points, RMS position ≤1 pixel natif, erreur vectorielle vitesse ≤0,0005 pixel/s déclarée. Compter aussi candidats non associés et témoin, sans les qualifier automatiquement de faux sur fond réel. Aucun objet connu local disponible présumé, aucune identité ou découverte automatique.
- ML5 : deux nouveaux fonds Bayer fictifs réservés, graines 2026112301 et 2026112302, huit poses 512², cadence 300 s, rotation totale 0,5°, translation totale 3,5 pixels ; grille et couloirs définis sans résultat. Cas déterministes de développement distincts des graines réservées. Contrôles supplémentaires au niveau des catalogues : positions fixes, agitation alternée, déplacement incohérent et mobile rapide hors domaine. Critère logiciel visé : récupération des six ajouts brillants à 10/30/60 par fond réservé, témoins sans candidat et contrôles fixes/incohérents sans trajectoire. Échecs gardés et aptitude négative/partielle si nécessaire ; aucun réglage après essai réservé dans ce lot. Faibles ajouts, proximité d'étoiles et fonds réels descriptifs ; pas de performance universelle.
- ML6 : agent profil = `src/gar/slow_moving.py` et `examples/slow_motion_profile.py` (préparer/générer/analyser/scorer, provenance et intégrité) ; agent vérification = `examples/make_slow_motion_demo.py`, `tests/test_slow_moving.py`, `tests/test_slow_profile.py` et revue contradictoire ; agent pédagogie = `examples/plot_slow_motions.py`, `docs/MOBILES-LENTS.md`, `docs/REDACTION-ACCESSIBLE.md`, ajouts TUTORIEL/DEMARRER-DE-ZERO et figures `exemple-lents-*`. Coordinateur : versions, autres MD, préparation réelle protégée, exécution, intégration et GitHub. Interfaces échangées tôt ; aucun commit, changement de branche ou push des agents.
- ML7 : intégrer la nouvelle consigne documentaire du mainteneur : examiner le kit ZIP comme des données, vérifier les liens primaires des 14 ressources, conserver téléchargements privés et état des échecs, sans exécuter implicitement le contenu joint. WCAG français/3.1.5 AAA, langage clair canadien, parcours québécois avec statut 2027–2028, principes Simple French. Règles pratiques durables, références, exemples expliqués dès 10 ans et équivalents textuels des figures/GIF ; ne pas affirmer de conformité ou test utilisateur absent. Aucune redistribution intégrale des références sous GPL supposée.
- ML8 : tests pertinents puis suite complète, nouvelles commandes exécutées, données réservées sans réglage ultérieur, nouveaux contextes réels admis/refusés avec motifs et empreintes. Reproduction depuis commit propre sans support, inspection images, licences, liens et confidentialité. Anciennes preuves conservées sans revendication de rejeu général. Publier une PR, revue interne et contrôles disponibles, intégrer et vérifier distant/local ; absence de validation scientifique, datation et contrôle positif naturel explicitement séparés.

Réalisation du lot 23, plan préalable publié **`0f06368`** :

- ML1/ML3 : profil séparé et contrat long ajoutés. Sept sources historiques restent identiques, dont les deux moteurs, le pilote et les anciennes recettes. Version SemVer `0.11.0-alpha.1`, paquet et installation `0.11.0a1` cohérents ; dépendances vérifiées, aucun tag ou release créé. La plage nominale ne garantit pas la détection : le déplacement minimal exclut encore 5″/h sur 2100 secondes.
- ML2 : deux sélections depuis le seul manifeste existant, huit poses chacune sur environ 35 minutes. Seize sources ouvertes en lecture seule, sans parcours du support. Empreintes historique/avant/copie/après et taille/date conservées. Les deux recalages sont acceptés ; analyses suivantes sur copies locales uniquement.
- ML4/ML5 : treize séries par contexte et réponses séparées. Les deux fonds fictifs réservés retrouvent chacun 5/12 ajouts : 5/6 puis 4/6 brillants, 0/6 puis 1/6 faibles. Le critère prévu échoue et les commandes de score rendent 2 ; aucun réglage après résultat. Les fonds réels donnent A6/12 et B9/12, dont 6/6 brillants chacun et 0/6 puis 3/6 faibles. Tous les témoins sont sans candidat et aucun candidat non associé n'est relevé. Aucun ajout indisponible sur ces quatre fonds. Aucun contrôle positif naturel connu réalisé.
- Limite observée après les résultats : la grille régulière du premier fond fictif permet un recalage presque retourné de la troisième pose. Rotation acceptée ~179,859°, inverse de fabrication attendu ~−0,143°. Les autres poses et le second fond ne montrent pas ce demi-tour. Les modèles restent gelés ; ce constat limite l'interprétation conditionnelle et ne prouve pas la cause de chaque manque.
- ML6/ML7 : trois agents sur fichiers distincts, revue interne, 77 nouveaux tests fictifs réussis en 23,37 s. Suite complète : **594 tests réussis en 230,44 s**. Neuf commandes du guide exécutées : codes `0,0,0,2,0,0,0,2,0`. Schéma, trois PNG et GIF fictifs inspectés ; huit vues de 600 ms, équivalents textuels et statiques. Références de rédaction inscrites dans AGENTS et le guide dédié ; 14 téléchargements privés obtenus et liens vérifiés, script joint non exécuté. Aucun audit de conformité complet ou essai enfant revendiqué.
- ML8, première vérification : 838 anciens fichiers surveillés et cinq médias CC0 préservés. Gardes à zéro pour accès externe/réseau, écriture FITS ou ancien NPY. Audit de 237 fichiers publics, notices, liens et SVG. Les preuves de reproduction et la publication sont précisées ci-dessous. Aucune qualification scientifique ou comparaison contrôlée sur les mêmes séries que l'ancien moteur annoncée.

Reproduction terminée depuis le commit propre **`6f9950f`** : les neuf commandes gardent les mêmes codes, dont les deux scores à 2. Seize FITS fictifs, 104 dérivés et treize rapports candidats par contexte sont identiques. Même score et quatre mêmes figures par fond sur les deux contextes fictifs et les deux réels. Les 571 fichiers de la première exécution et les 838 anciens fichiers surveillés restent intacts. Aucun accès support/réseau ni écriture FITS ou ancien NPY pendant les analyses ; copies source non répétées. Méthode inchangée après essai réservé, critères manqués et ambiguïté de rotation conservés. Revue finale interne favorable après précision du texte sur les deux réassociations et l'ajustement final.

Publication par la [PR nº 6](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/6), avec 26 fichiers relus. Les derniers changements après reproduction concernent uniquement les Markdown. Aucun contrôle automatique GitHub configuré ; tests locaux et revue interne. L'intégration conserve les commits du plan et des preuves. Le contrôle final compare le commit de `main` retourné par GitHub à la branche distante et à la copie locale. Aucun tag ou release créé.

## Lot 24 — comprendre les trois manques brillants et contrôler l'orientation

Plan du 17 novembre 2026. Le committer et le publier sur `codex/diagnostic-mobiles-lents` avant le code, puis vérifier le commit distant. Le mandat conserve les seuils et l'ancien moteur. Fin attendue : preuves sur les trois manques, comparaison des orientations connues et nouveau banc reproductible sans grille symétrique. Un résultat inconnu, négatif ou partiel reste recevable ; aucune réussite scientifique imposée.

- CL1 : figer par empreintes les moteurs, les recettes du lot 23 et ses sorties. Cohorte fixée par les scores complets : premier fond `r10-a12-p1` ; second fond `r10-a12-p1` et `r30-a12-p1`. Conserver les autres cas brillants comme contexte. Lire les réponses seulement après vérification des treize candidats gelés et des dérivés. Aucun accès support ou réseau d'analyse ; les fichiers privés restent sous `local/`.
- CL2 : suivre les mesures déjà enregistrées, sans relancer la recherche. Comparer positions natives brutes, positions recalées et champ commun à leur transformation calculée. Rayon principal 1,5 pixel natif et rayon descriptif 3 pixels. Relever distances, indices, nombre de photos et durée du support. Une proximité avec la réponse ne prouve pas l'identité du point.
- CL3 : si le support proche possède six photos, ajuster descriptivement ses positions par moindres carrés. Comparer durée, vitesse, déplacement, RMS, P95 et amélioration fixe/linéaire aux critères gelés. Cet ajustement guidé après coup n'est pas un candidat du moteur. Distinguer support insuffisant, règle numérique non satisfaite et association non expliquée. Garder motifs cumulés, ambiguïtés et inconnues ; ne pas attribuer toutes les pertes au retournement.
- CL4 : comparer chaque modèle fictif à l'inverse de la fabrication connue : rotation totale +0,5°, translation totale +3,5 pixels, huit poses. Utiliser neuf repères fixes aux coordonnées natives 64/256/448 pour mesurer les écarts. Consigner angle signé, résidu de rotation et erreurs spatiales. Pour le nouveau banc seulement, contrôle préalable prévu après gel : rotation erronée d'au plus 0,05°, RMS spatial d'au plus 0,75 pixel et erreur maximale d'au plus 1,5 pixel. Un refus conserve le contexte sans le remplacer ; aucun modèle corrigé grâce à la fabrication.
- CL5 : nouveau générateur séparé, graines réservées 2026112401 et 2026112402. Huit Bayer 512², cadence 300 s, mêmes bruit, réponse Bayer, rotation, translation et douze injections que le lot 23. Déplacer indépendamment chaque point de la grille de ±9 pixels selon la graine, puis appliquer les exclusions géométriques prévues et les deux étoiles voisines fixées. Aucun choix des positions ou des graines selon une détection. Cette variation contrôle une ambiguïté du banc ; elle ne compare pas deux populations réelles ou deux algorithmes.
- CL6 : conserver le moteur et la recette lents inchangés. Génération des fonds, gel des modèles, audit indépendant de fabrication, génération/analyse aveugle/score et figures dans cet ordre. Critère réservé visé inchangé : six ajouts brillants retrouvés, témoin sans candidat, orientation de fabrication acceptée. Les faibles restent descriptifs. Aucun réglage après les essais réservés ; conserver code 2 et critères manqués. Pas de nouvelle recherche ou injection sur fond réel.
- CL7 : nouveaux fichiers `examples/diagnose_slow_misses.py`, `examples/make_asymmetric_slow_demo.py`, `examples/plot_slow_diagnostic.py`, tests `tests/test_slow_diagnostic.py`. Cas de développement distincts, sans exécution réservée dans les tests unitaires. Vérifier géométrie inverse, support/durée, critères, ambiguïtés, déterminisme, refus des corruptions et absence d'appels de recherche pour le diagnostic/dessin. Chaque Python porte les avis GPL requis.
- CL8 : version cible compatible `0.12.0-alpha.1`, Python `0.12.0a1`. Ajouter la fonctionnalité diagnostique et le banc sans modifier les contrats précédents. Mettre VERSION, métadonnées, CHANGELOG et Markdown concernés en cohérence ; aucun tag ou release créé. Les schémas nouveaux portent leur propre version 1.0.
- CL9 : guide `docs/DIAGNOSTIC-MOBILES-LENTS.md`, ajouts TUTORIEL et parcours débutant. Expliquer support, rotation et ajustement avec phrases simples, commandes exactes, erreurs et résultats. Figures publiques calculées sur les fonds fictifs, avec textes de remplacement, descriptions et exemples fixes. Suivre le guide de rédaction accessible ; ne pas annoncer d'essai enfant ou de conformité complète non réalisés. Les nouveaux détails réels restent privés.
- CL10 : tests ciblés puis suite complète. Exécuter le diagnostic sur les deux anciens fonds fictifs et relire les bilans réels comme contexte. Exécuter les nouveaux fonds réservés sans retouche, inspecter les figures et conserver les empreintes. Reproduire depuis commit propre sans support, vérifier licences/liens/confidentialité et sources historiques. Publier une PR, faire la revue, intégrer et comparer main distant/local. Ne pas présenter les anciens exercices comme tous rejoués ou ces preuves comme une qualification scientifique.

Réalisation du lot 24, plan préalable publié **`13ded75`** :

- CL1–CL3 : trois manques conservés. Aux deux rayons, les deux `r10-a12-p1` ont cinq photos proches sur 1200 s. Le `r30-a12-p1` du second fond en a six sur 1500 s. Mêmes supports bruts et recalés ; aucun point proche supplémentaire perdu au champ commun. L'ajustement descriptif du dernier cas échoue sur la durée. Les rayons autour des réponses ne sont pas une trace complète des hypothèses ; causes physiques et décisions internes non toutes départagées.
- CL4–CL6 : demi-tour du premier ancien fond confirmé, sans remplacer son modèle. Les deux nouveaux fonds irréguliers passent le contrôle de fabrication : erreurs de rotation <0,003°, erreurs spatiales maximales <0,024 pixel. Récupérations 5/12 puis 6/12, dont 5/6 brillants chacun, 0/6 puis 1/6 faibles. Témoins et non associés zéro, aucune indisponibilité. Les deux critères brillants restent manqués et rendent 2. Le même manque à 10″/h a cinq photos sur 1200 s dans chaque nouveau fond. Aucun réglage après essai réservé ; ce changement de données ne mesure pas l'effet isolé de la symétrie.
- CL7–CL9 : sources et seuils historiques inchangés, 26 nouveaux tests fictifs réussis en 20,69 s. Suite complète : **620 tests réussis en 298,92 s**. Trois PNG calculés, avec descriptions textuelles. Treize commandes du guide exécutées aux codes `0,0,0,0,0,0,0,2,0,0,0,2,0`. Quatre diagnostics supplémentaires relisent les nouveaux fonds et les anciens bilans réels. Version `0.12.0-alpha.1`, paquet installé `0.12.0a1`, aucun tag/release créé.
- CL10, première exécution : 1892 anciens fichiers et cinq médias CC0 préservés. Aucun accès externe/réseau, écriture scientifique FITS ou ancien NPY ; seules les nouvelles images et copies fictives sont écrites. Une première garde trop large bloque la copie fictive avant analyse réservée ; dossier incomplet conservé. Reprise dans un nouveau dossier après précision de cette garde, sans changement des sources de méthode. Les preuves de reproduction et la publication sont précisées ci-dessous. Aucune nouvelle recherche ou injection réelle, qualification scientifique, revue indépendante ou essai enfant revendiqué.

Reproduction terminée depuis le commit propre **`b2c7a97`** : mêmes treize codes de retour, six diagnostics et six CSV. Les seize images sources fictives sont identiques. Les 104 dérivés et treize rapports candidats de chaque nouveau fond restent identiques, ainsi que leurs scores et quatre figures chacun. Les quatre figures du diagnostic des anciens fonds et les trois PNG publics sont identiques. Les 1892 fichiers surveillés, cinq médias CC0 et anciens scores réels sont préservés ; aucune lecture USB, connexion d'analyse ou nouvelle injection réelle. Dix sources historiques comparées à `8c1b9e6` restent identiques. Audit de 245 fichiers publics, treize commandes du guide rapprochées exactement des arguments exécutés, versions et liens contrôlés. Revue du coordinateur, sans validation indépendante ; aucun réglage après essai réservé. Les derniers changements après cette reproduction concernent uniquement les Markdown.

Publication par la [PR nº 7](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/7), avec 20 fichiers relus. L'intégration conserve le plan publié avant le code et les preuves. Tests locaux ; aucun contrôle automatique GitHub configuré. Le contrôle final compare le commit de `main` sur GitHub, sa référence distante et la copie locale. Aucun tag ou release créé.

## Lot 25 — suivre les décisions du détecteur sur les six absences initiales

Plan du 17 novembre 2026. Le committer et le publier sur `codex/trace-mobiles-lents` avant le code, puis vérifier le commit distant. Le mandat vise les trois premières photos de `r10-a12-p1` dans chacun des deux fonds irréguliers du lot 24. Les dix photos suivantes servent de contexte. Fin attendue : rejeu identique, décisions détaillées et figures compréhensibles, sans obligation de déterminer une cause physique unique.

- TL1 : figer les sources, les copies et les scores existants par empreintes. Chaque contexte exige son score complet, son manifeste, ses treize rapports candidats et ses dérivés intacts. Refuser un fond réel pour cette nouvelle recette publique. Ni nouvelle injection, association, recalage ou copie source ; aucun accès USB ou réseau d'analyse. Les résultats historiques ne sont pas réécrits.
- TL2 : réutiliser les traces des lots 20–21 et Photutils 3.1.1 épinglé. Par contexte, rejouer huit plans ajoutés et leurs huit témoins sans ajout, soit 32 traces au total. Aucun centre forcé ou réponse fourni au détecteur. Comparer les positions finales converties en pixels natifs à toutes les positions enregistrées, tolérance 10⁻⁹ pixel. Une divergence refuse le bilan. Sceller les seize traces d'un contexte avant de lire ses réponses pour les rapprochements.
- TL3 : après ce gel, rapprocher maxima bruts et centres ajustés des positions ajoutées, ramenées dans chaque photo par les modèles conservés. Garder les rayons 1,5 et 3 pixels natifs. Décrire maximum absent, rejet de finitude/forme, marge, centre déplacé, point retenu ou ambiguïté. Pour un maximum absent, conserver les portes numériques de création : échantillons, maximum local, masque, bord, seuil, plateau et égalités. Les obstacles simultanés restent visibles ; première porte vide et cause physique sont distinctes.
- TL4 : comparer les six images initiales aux dix suivantes et à leurs témoins. Consigner bruit, seuil effectif, réponse convoluée locale et valeurs de forme lorsqu'elles existent. Relever aussi les voisins plus hauts signalés par la trace, sans leur attribuer d'identité. Garder mesures absentes à `None`, positions réduites/natives et phase sous-pixel clairement séparées. Aucun essai de seuil, déplacement du point ou retrait d'étoile pour obtenir une réussite.
- TL5 : fichiers nouveaux `examples/trace_slow_detector.py`, `examples/plot_slow_detector.py`, `tests/test_slow_detector_trace.py`. Deux commandes publiques : tracer un score existant, puis dessiner les traces vérifiées. Les dessins ne rejouent pas le détecteur. Conserver de petites vues calculées après le rejeu, les traces scellées et un tableau CSV. Écrire les états en cours/incomplets et refuser les sorties existantes, liens ou entrées modifiées.
- TL6 : tests entièrement fictifs de développement distincts des deux fonds étudiés. Vérifier égalité des positions, transformation native/réduite, cohortes, motifs cumulés, rayons, fermeture avant réponses, refus des divergences/corruptions et dessins sans appel de recherche. Utiliser les outils existants sans changer leur code. Aucun test ne doit dépendre de données privées.
- TL7 : version compatible `0.13.0-alpha.1`, Python `0.13.0a1`. Mettre VERSION, métadonnées et CHANGELOG en cohérence. Les nouveaux schémas gardent leur propre version 1.0. Aucun tag ou release créé ; moteurs et anciens formats inchangés.
- TL8 : guide `docs/TRACE-MOBILES-LENTS.md`, ajouts TUTORIEL et parcours débutant. Expliquer dès 10 ans maximum, centre, forme et seuil avec commandes exactes, résultats, erreurs et limites. Tableau des portes et comparaison fixée des photos 1 et 4, avec leurs témoins ; choix fixé avant résultat. Figures publiques entièrement fictives, textes de remplacement et descriptions fixes suffisantes. Suivre les références du guide de rédaction accessible, sans conformité complète ou essai enfant revendiqué.
- TL9 : tests ciblés puis suite complète, exécuter les quatre commandes des deux contextes et inspecter les figures. Préserver les six absences, les dix présences et tous les anciens candidats ; si les traces contredisent cette lecture, refuser ou conserver l'inconnu plutôt que corriger le score. Reproduire depuis commit propre, vérifier empreintes, licences, liens et confidentialité. Revue du coordinateur, publication par PR, intégration et contrôle distant/local. Les anciens exercices ne sont pas tous rejoués ; aucune qualification scientifique ou revue indépendante annoncée.

Réalisation du lot 25, plan préalable publié **`61fc2b8`** :

- TL1–TL4 : 32 traces, incluant seize témoins, reproduisent toutes les positions natives à 10⁻⁹ pixel près. Les six absences initiales n'ont aucun maximum brut proche aux deux rayons ; première porte vide « maximum local ». La meilleure réponse du cercle principal dépasse le seuil, environ 1,72–2,03 fois ; un échantillon voisin plus haut est signalé dans les six cas. Aucun rejet proche de forme ou marge observé. Les dix photos suivantes ont un centre retenu. Les seize témoins n'ont aucun maximum proche dans le cercle principal. Il s'agit de valeurs locales calculées, sans identité de source ou cause physique unique prouvée.
- TL5/TL6 : seize traces brutes scellées avant les réponses dans chaque contexte, puis huit preuves après rapprochement. États incomplets et corruptions refusés ; dessins sans détection, convolution ou association. Dix-huit nouveaux tests de développement passent en 31,10 s. Un comptage initial confondait traces brutes et preuves après rejeu ; correction du test seulement. Suite complète : **638 tests réussis en 375,49 s**.
- TL7/TL8 : version `0.13.0-alpha.1`, paquet et installation `0.13.0a1` cohérents, aucun tag/release créé. Quatre commandes du guide rendent 0. Trois PNG calculés sur le premier fond, inspectés avec descriptions textuelles. Photos 1/4 choisies dans le plan, aucun choix après résultat. Seize sources applicatives historiques et quatre sources Photutils épinglées inchangées.
- TL9, première vérification : 2554 anciens fichiers et cinq médias CC0 préservés. Gardes à zéro pour accès externe/réseau, écriture FITS/NPY, recalage, association ou injection. Les anciens scores restent intacts. Les preuves de reproduction et la publication sont précisées ci-dessous. Aucun nouveau traitement réel, changement de seuil, test enfant, audit WCAG complet ou validation indépendante annoncé.

Reproduction terminée depuis le commit propre **`c7230a0`** : quatre commandes aux codes 0, mêmes 32 traces brutes et seize preuves après rejeu. Les deux bilans, deux CSV et six PNG sont identiques ; les trois PNG publics correspondent aux fichiers reproduits. Les six absences et dix présences restent inchangées. Les 2554 anciens fichiers surveillés et cinq médias CC0 sont préservés, sans accès USB, réseau d'analyse ou écriture FITS/NPY. Audit de 252 fichiers publics, avis, liens et quatre commandes rapprochées de leurs arguments exécutés. Seize sources applicatives historiques comparées à `60337d0`, plus quatre sources Photutils épinglées, restent identiques. Revue du coordinateur, sans validation indépendante. Les derniers changements après reproduction concernent seulement les Markdown.

Publication par la [PR nº 8](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/8), avec 19 fichiers relus. L'intégration conserve le plan publié avant le code et les preuves. Tests locaux ; aucun contrôle automatique GitHub configuré. Le contrôle final compare le commit de `main` sur GitHub, sa référence distante et la copie locale. Aucun tag ou release créé.

## Lot 26 — comparer un profil à voisinage réduit

Plan du 17 novembre 2026. Le committer et le publier sur `codex/voisinage-reduit` avant le code, puis vérifier le commit distant. Mandat : nouvelle variante expérimentale, ancien moteur intact. Une seule règle de détection change : le voisinage passe de 5 à 3 cases réduites. Fin attendue : comparaison reproductible, résultats négatifs conservés, tutoriel illustré et GitHub à jour. Une amélioration n'est pas garantie.

- VR1 : conserver par empreintes les moteurs et recettes des lots précédents, leurs modèles, candidats, scores et copies. Le nouveau détecteur reste distinct. Seuil d'entrée `5 × bruit`, FWHM 3 réduits, filtres Photutils 3.1.1 de forme/finitude et exclusion du bord inchangés. Même masque non fini/saturé ≥65000, marge 8 réduits et plafond 500 sources. Aucun assouplissement des règles de trajectoire du profil lent : six photos, 1800 s et tous ses autres critères restent identiques.
- VR2 : analyser chaque manifeste de treize séries deux fois sur les mêmes pixels et modèles gelés : référence à voisinage 5 et variante à voisinage 3. Aucun modèle ajusté avec la réponse ou nouvelle suppression stationnaire. Sceller les 26 rapports candidats avant ouverture des réponses. Vérifier l'égalité du bruit et du fond entre les deux détecteurs ; leurs noyaux, seuils effectifs et plages de forme doivent rester identiques. Un dépassement de plafond reste un refus, sans troncature.
- VR3 : fabriquer deux nouveaux fonds fictifs réservés, graines 2026112601 et 2026112602, par la recette irrégulière inchangée du lot 24. Même cadence 300 s, huit Bayer 512², rotation 0,5°, translation 3,5 pixels et contrôle de fabrication gelé. Réutiliser le générateur d'injections inchangé : douze ajouts (10/30/60″/h, pics 6/12, deux trajets) et témoin. Si le contrôle de fabrication refuse un contexte, garder le refus sans choisir une autre graine. Aucun réglage après résultat réservé.
- VR4 : comparer aussi les deux anciens fonds irréguliers et les deux fonds réels longs déjà locaux, comme contextes descriptifs. Réutiliser leurs manifestes et dérivés intacts ; aucune nouvelle injection réelle, copie source ou lecture USB. La référence doit reproduire ses anciens résultats ; si elle diverge, refuser la comparaison. Les deux fonds réels ne sont pas deux nuits indépendantes. Examiner en privé toute trajectoire naturelle éventuellement nouvelle, sans la qualifier automatiquement de vraie ou fausse.
- VR5 : score commun inchangé : six points, RMS position ≤1 pixel natif et erreur vectorielle de vitesse ≤0,0005 pixel/s déclaré. Rapporter récupérations, manques, indisponibles, candidats témoins et non associés, par profil et amplitude/vitesse. Critère visé pour la variante réservée : six ajouts brillants retrouvés, zéro faux candidat fictif (témoin et non associés), aucune perte d'un ajout retrouvé par la référence et comparaison entièrement disponible. Les faibles restent descriptifs. Sur fond réel, un non-associé n'est pas automatiquement faux. Les comptes indisponibles restent inconnus, sans faux zéro.
- VR6 : nouveaux fichiers `src/gar/nearby_moving.py`, `examples/nearby_motion_profile.py` (fabriquer les fonds, analyser, scorer), `examples/plot_nearby_motions.py`, `tests/test_nearby_motions.py`. Réutiliser les anciennes fonctions sans modifier leurs sources ou leurs paramètres en mémoire. Tests fictifs de développement distincts des graines réservées : seul paramètre changé, noyau/seuils/formes égaux, voisinage lumineux, déterminisme, fermeture avant réponses, refus des corruptions et plafonds, inconnues et figures sans recherche. Avis GPL requis dans chaque Python.
- VR7 : version compatible `0.14.0-alpha.1`, Python `0.14.0a1`. Synchroniser VERSION, paquet installé, CHANGELOG et les Markdown concernés. Nouveaux schémas 1.0, sans changer les anciens contrats ou données. Aucun tag ou release créé.
- VR8 : guide `docs/VOISINAGE-REDUIT.md`, ajouts TUTORIEL et parcours débutant, selon les règles de rédaction accessible. Expliquer dès 10 ans voisinage, seuil de luminosité, comparaison et faux candidat. Commandes exactes, erreurs, résultats et images calculées avec textes de remplacement et descriptions. Choisir avant résultat le premier fond et `r10-a12-p1`, photos 1 et 4, pour la comparaison visuelle. Images et éventuelle animation publiques fictives seulement ; nouvelles vues réelles privées.
- VR9 : tests ciblés puis suite complète. Exécuter les commandes sur dossiers neufs, inspecter les figures, contrôler les anciens résultats et les empreintes. Gardes interdisant accès externe/réseau d'analyse, écritures FITS réels et anciennes données ; seules les nouvelles images fictives et leurs dérivés peuvent être écrits. Reproduire depuis commit propre, auditer licences/liens/confidentialité et paramètres, publier une PR, revue du coordinateur, intégrer puis comparer main distant/local. Les anciens exercices ne sont pas tous rejoués ; aucune qualification scientifique, validation indépendante, conformité complète ou essai enfant revendiqué.

Réalisation du lot 26, plan préalable publié **`785b9de`** :

- VR1/VR2 : nouveau détecteur séparé. Seul `min_separation` passe de 5 à 3 ; bruit, fond, seuils effectifs, noyaux et filtres de forme concordent. Chaque contexte scelle 26 rapports avant les réponses. Les plafonds et règles de trajectoire restent inchangés.
- VR3/VR5 : les deux nouveaux fonds fictifs passent le contrôle de fabrication. Référence puis variante : **4/12 → 6/12** et **3/12 → 8/12**. La variante retrouve six brillants dans chacun, zéro puis deux faibles. Tous les cas sont disponibles, zéro faux candidat fictif, aucune perte de récupération. Les deux critères réservés passent, sans réglage après résultat.
- VR4 : anciens fonds irréguliers, **5/12 → 6/12** et **6/12 → 8/12**. Les deux trajets brillants auparavant manqués ont huit mesures, incluant les six absences initiales. Fonds réels locaux : **6/12 et 9/12 inchangés**, six brillants chacun, aucun candidat naturel ou non associé supplémentaire. Les quatre références reproduisent leurs candidats et scores historiques ; aucun modèle réajusté ou nouvelle injection réelle.
- VR6/VR9 : 30 nouveaux tests fictifs passent en 24,82 s. Suite complète : **668 tests réussis en 298,80 s**. Le développement emploie des données distinctes des graines réservées. Refus des corruptions et plafonds, fermeture avant réponses, comptes inconnus, dessins sans recherche et perte éventuelle de référence vérifiés.
- VR7/VR8 : version `0.14.0-alpha.1`, Python installé `0.14.0a1`, sans tag/release. Neuf commandes pédagogiques et douze commandes de contexte rendent 0. Trois PNG et un GIF publics fictifs, choisis avant résultat, accompagnés de descriptions fixes et textuelles. Guide accessible, tutoriel et parcours débutant actualisés.
- VR9, première vérification : **2678 anciens fichiers** et cinq médias CC0 préservés. Gardes à zéro pour accès externe/réseau d'analyse, écriture FITS réelle, ancien NPY ou nouvelle injection réelle. Les seules images et copies créées sont fictives. Reproduction depuis commit propre et publication à préciser après leur exécution. Revue du coordinateur, sans validation indépendante, test enfant, conformité complète ou qualification scientifique annoncée.

Reproduction terminée depuis le commit propre **`13b8faf`** : mêmes 21 codes à zéro, seize sources fictives et seize copies identiques. Les deux nouveaux fonds conservent chacun leurs 104 dérivés. Les **156 rapports candidats**, six CSV et 24 médias sont identiques ; les six bilans donnent les mêmes mesures et décisions. Les quatre médias publics correspondent aux fichiers reproduits. Les quatre références historiques reproduisent leurs anciens candidats et scores. Les 2678 anciens fichiers restent intacts, sans accès USB, réseau d'analyse, écriture FITS réelle ou ancien NPY. Dix-sept sources applicatives historiques comparées à `d8860b4` et quatre sources Photutils épinglées sont inchangées. Audit de 261 fichiers publics, licences, liens et neuf commandes rapprochées des arguments exécutés. Revue du coordinateur. Les changements après reproduction concernent seulement les Markdown.

Publication par la [PR nº 9](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/9), avec 21 fichiers relus. L'intégration conserve le plan publié avant le code et les preuves de reproduction. Aucun contrôle automatique GitHub configuré ; les tests sont locaux. Le contrôle final compare le commit de `main` sur GitHub, sa référence distante et la copie locale. Aucun tag ou release créé.

## Lot 27 — essai élargi sur les séries Seestar locales

Plan à committer et publier avant le code sur `codex/essai-seestar-elargi`. Le manifeste disponible décrit deux séances du même champ. Le lot élargit les fenêtres examinées ; il ne promet pas une diversité de champs ou de nuits indépendantes. Les critères sont fixés avant toute nouvelle recherche. Un candidat ou un contrôle positif réel n'est pas garanti.

- ES1 : sélectionner uniquement depuis le manifeste existant, sans relire l'archive. Regrouper avec l'ancienne règle 1800 s ; classer les deux premières séances par effectif décroissant puis identifiant. Dans chacune, fixer deux fenêtres aux débuts nominaux 0 et 2400 s depuis la première date. Choisir les huit poses les plus proches de début + 300*k, départage par date puis frame_id. Exiger indices et empreintes distincts, HDU primaire, sans empilement déclaré, pas 240–360 s et durée 1800–2700 s ; aucune image commune entre fenêtres d'une séance. Conserver chaque refus sans rechercher une fenêtre de remplacement.
- ES2 : figer les sélections et leurs empreintes avant copie. Chercher les mêmes empreintes dans les worksets locaux déjà connus. Copier en priorité ces sources locales ; pour les seuls manquants, lecture `rb` des chemins exacts du manifeste sur USB, sans énumération. Vérifier empreinte historique/source/copie/source et taille/date avant/après. Sorties uniquement dans un nouveau `local/`. Support absent ou fichier modifié : contexte indisponible, sans modifier le plan ou l'original. Les analyses suivantes ne doivent jamais accéder au support.
- ES3 : nouveau pilote de lot dans `examples/seestar_survey.py`. Commandes planifier, démonstration fictive et exécuter ; code historique réutilisé sans modification. Préparer chaque groupe local par `slow_motion_profile.prepare`, conserver ses contrôles de recalage et geler ses modèles. Comparer la référence 5 et la variante 3 sur les mêmes plans et modèles, par les fonctions existantes. Même seuil 5 × bruit, noyau, filtres, masque, marge, plafond 500, associations lentes et plafond 100000. Aucun nouveau point réel ajouté, remplacement de modèle ou réglage après résultat.
- ES4 : journal JSON progressif, rapports candidats scellés par série, CSV de synthèse, durée de calcul et octets lus des copies (pas un débit disque mesuré). Distinguer zéro candidat et compte inconnu ; préserver séries bloquées et erreurs. Vérifier les fichiers liés et les empreintes avant dessins. Ne pas sommer les candidats entre profils comme des objets distincts, ni déduire taux de fausses alertes ou sensibilité réelle sans vérité indépendante. Aucun catalogue externe ou identité d'objet supposée. Contrôle positif naturel signalé non réalisé en l'absence de référence locale indépendante.
- ES5 : `examples/plot_seestar_survey.py` pour bilan calculé, images fixes et GIF des deux profils via le dessinateur historique sans nouvelle recherche. Examiner en privé les candidatures naturelles si présentes, garder leur statut à revoir. Nouvelles figures réelles privées ; aucun nouveau média réel public. Illustrations publiques entièrement fictives. Animation facultative et équivalents fixes/textuels ; aucun mouvement fabriqué sur les observations.
- ES6 : `examples/make_survey_demo.py`, deux séances fictives de seize images, huit vues par fenêtre, quatre séries. Graines 2026112701/2026112702, positions stellaires irrégulières de la recette historique, rotation/translation et un mobile fictif à 30 secondes d'arc/h, pic natif 240, temps espacés de 300 s. Le mobile est pédagogique, pas un contrôle positif naturel. Tests `tests/test_seestar_survey.py` entièrement fictifs : sélection sans support, doublons/cadence/refus, copies modifiées et mauvaises associations de worksets, paramètres gelés, progression/inconnues et dessins sans recherche. Aucun réglage sur les résultats réels.
- ES7 : version compatible `0.15.0-alpha.1`, paquet Python `0.15.0a1`. Mettre à jour VERSION, métadonnées, CHANGELOG, README, INSTALL et GOVERNANCE, sans tag ou release. Guide `docs/ESSAI-SEESTAR-ELARGI.md`, tutoriel et parcours débutant : termes expliqués avant emploi, commandes exactes, résultats/erreurs, limites et images calculées décrites. Suivre `docs/REDACTION-ACCESSIBLE.md`, sans conformité complète ou compréhension enfant revendiquée.
- ES8 : tests ciblés puis suite complète, exécuter le parcours fictif et les quatre séries réelles sélectionnées, inspection visuelle et empreintes des anciens fichiers. Reproduire depuis un commit propre en réutilisant les copies locales, sans nouvelle lecture USB. Comparer sélections, candidats, mesures et figures ; les durées de calcul peuvent varier et restent publiées comme mesures locales privées. Audit licences/liens/confidentialité, revue du coordinateur, PR puis intégration et contrôle main distant/local. Les essais historiques ne sont pas tous rejoués ; aucune qualification scientifique ou validation indépendante annoncée.

Précision ES2/ES7 à publier avant son code : ajouter `examples/copy_survey_worksets.py`. La préparation des copies doit être reproductible publiquement, au lieu de dépendre d'un auxiliaire privé. La commande lit le plan et une liste facultative de worksets locaux connus, préfère une copie locale vérifiée, puis copie les seuls chemins sélectionnés manquants en lecture seule. Elle produit l'index attendu par le pilote, conserve les erreurs par série et refuse une destination existante. Une copie locale modifiée reste un refus ; elle ne déclenche pas un remplacement silencieux par l'archive. Aucun parcours du support. Ajouter des tests fictifs de copie et de refus. Cette précision ne change ni sélection, seuils, modèles ou profils. La taille cumulée des copies est un volume d'entrée ; elle ne mesure pas tous les octets effectivement lus par les calculs.

Réalisation du lot 27, plans préalables publiés **`29665f3`** et **`4d3f677`** :

- ES1/ES2 : quatre fenêtres fixées, huit poses chacune et 32 contenus distincts. Seize copies existantes réutilisées et seize sources supplémentaires lues en `rb` aux seuls chemins du manifeste sur USB. Empreintes historique/source/copie/source, taille et date de modification vérifiées ; aucun parcours ou écriture du support. Le pilote public de copie a aussi été exercé depuis les seules copies locales.
- ES3/ES4 : quatre alignements disponibles et huit recherches disponibles. **Zéro candidat dans chaque série et chaque profil.** Paramètres, modèles communs et moteurs historiques intacts. Pas de nouvelle injection réelle, catalogue externe, contrôle positif naturel ou affirmation de sensibilité scientifique. Les séances restent du même champ, sans preuve de plusieurs nuits indépendantes. Rapports progressifs, inconnues, empreintes, temps et volumes locaux conservés.
- ES5/ES7 : trois PNG et un GIF publics calculés sur le premier exemple fictif ; vues et descriptions fixes, animation facultative. Nouvelles figures réelles privées. Sept commandes documentées rendent 0. Version `0.15.0-alpha.1`, Python installé `0.15.0a1`, sans tag/release ; guide, tutoriel et parcours débutant actualisés selon les règles de rédaction.
- ES6/ES8 : 17 tests de pilote passent en 60,04 s, puis quatre tests supplémentaires de copie en 47,00 s. Un test de doublons mélangeait empreinte et identifiant HDU : correction du test, sans changer la sélection. Une modification de source pendant une vérification provoque un arrêt d'intégrité ; reprise avec sources figées. Le plan privé est relié à cette empreinte de code, avec les mêmes sélections et copies. Un premier auxiliaire garde l'ancien lien et refuse la recherche réelle ; le dossier incomplet est conservé. Aucun seuil n'est modifié après résultat réel.
- ES8, première vérification complète du parcours : **461 anciens fichiers surveillés** et cinq médias CC0 intacts. Zéro accès externe/réseau d'analyse, réécriture de pixels réels, NPY ou ajout réel. Les sept commandes créent 32 nouvelles sources fictives, 32 copies fictives et 32 copies réelles identiques depuis le cache local. Audit de 271 fichiers publics, licences, liens, sept commandes et 102 anciens fichiers Python (hors métadonnée de version), plus quatre sources Photutils épinglées. Revue du coordinateur ; tests globaux finaux, reproduction et publication à préciser après exécution.

Suite finale : **689 tests réussis en 367,19 s**, dont 21 nouveaux cas fictifs. Reproduction depuis le commit propre **`86410ab`** : mêmes sept codes zéro, sélections et modèles identiques. Les 32 sources fictives, leurs 32 copies et les 32 copies réelles sont identiques. Les huit rapports de comparaison donnent les mêmes mesures et propositions pour seize recherches. Les rapports/CSV complets peuvent différer par chemins et temps de calcul ; les durées ne sont pas un critère d'égalité. Les **58 médias** sont identiques, dont les quatre publics. Les 461 anciens fichiers surveillés et les cinq médias CC0 restent intacts, sans lecture USB ou réseau d'analyse pendant la reproduction. Paramètres et 102 anciens fichiers Python (hors version) inchangés, quatre sources Photutils épinglées. Audit public de 271 fichiers et sept commandes. Aucun candidat réel ou contrôle positif naturel ; les limites scientifiques restent explicites. Revue du coordinateur. Les derniers changements après reproduction concernent seulement les Markdown.

Publication par la [PR nº 10](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/10), avec 22 fichiers relus. L'intégration conserve les deux plans préalables et les preuves. Aucun contrôle automatique GitHub configuré dans le dépôt ; tests locaux. Le contrôle final compare `main` sur GitHub, sa référence distante et la copie locale. Aucun tag ou release créé.

## Lot 28 — préparer un contrôle positif réel avec une comète

Plan du 18 novembre 2026 à committer et publier sur `codex/controle-positif-reel` avant le code. Le mainteneur signale une comète ; l'inventaire exploratoire local mentionne deux désignations, dont une série suffisamment longue pour tenter la préparation. Une étiquette OBJECT n'est pas une identification indépendante. Fin attendue : sélection reproductible, copies vérifiées, référence conditionnelle et fiche de décision, ou refus motivé. Ce lot prépare un futur contrôle ; il ne promet pas une détection positive.

- CP1 : lire seulement `inventory.json` et `summary.json` exploratoires déjà locaux. Conserver leurs empreintes et le schéma ancien sans prétendre qu'il contient des SHA-256 historiques des images. Reconnaître explicitement les alias C-2023 A3/C/2023 A3 et C-2021 S3/C2021 S3 (PANSTARRS). Grouper les poses individuelles primaires par dossier, objet normalisé, date déclarée et configuration disponible ; couper aux écarts >1800 s. Conserver effectifs, dates brutes et exclusions privés, avec taille et cadence, sans relire le support.
- CP2 : classer les groupes par effectif décroissant, puis date/dossier ; privilégier la désignation C/2023 A3 autorisée pour la référence. Fixer huit poses avec le profil gelé : espacements 240–360 s, durée 1800–2700 s. Le simple arrondi aux repères 300*k peut violer la cadence. Employer une recherche déterministe : premier départ chronologique possédant une suite admissible ; pour ce départ, minimiser la somme des écarts absolus aux repères 300*k, puis départager par indices lexicographiques. Aucun seuil changé et aucune fenêtre choisie après les résultats d'image ou d'éphéméride. Garder les groupes trop courts et refusés.
- CP3 : `examples/prepare_positive_control.py`, commandes planifier, copier et évaluer. Copier seulement les huit chemins fixés depuis le manifeste, sans parcours USB. Vérifier tailles et dates/en-têtes attendus ; établir de nouvelles empreintes source/copie/source avec taille/date de modification conservées. Signaler l'absence d'empreinte historique des pixels. Anciennes archives et rapports intacts. Aucune lecture source après copie ; aucune écriture FITS hors nouvelles copies locales ou nouvelles images entièrement fictives.
- CP4 : `examples/fetch_control_ephemeris.py`, requête explicite et minimale à l'API HTTPS officielle JPL Horizons. Autorisation reçue : seul nom C/2023 A3 et huit dates/heures sélectionnées ; géocentre `500@399`, aucune coordonnée du champ ou terrestre, image ou autre en-tête. Construire les paramètres par liste fermée depuis le plan vérifié ; option d'autorisation explicite pour la commande publique. Cache local brut, paramètres, horodatage et empreinte ; refus des réponses ambiguës/erreurs et formats non reconnus. Une requête séquentielle, sans autre fournisseur automatique. Dates interprétées conditionnellement en UTC, sans appliquer une correction de fuseau ou milieu de pose non démontrée.
- CP5 : lire la réponse gelée hors ligne : huit dates, coordonnées astrométriques, composantes de vitesse et distance géocentrique. Contrôler unités, désignation, correspondance des dates, nombres finis et provenance. Comparer la norme des composantes de vitesse au domaine 5–120 secondes d'arc/h du profil lent, sans modifier le moteur. Évaluer aussi la cadence et les métadonnées des copies. Une absence de référence garde les valeurs inconnues. Coordonnées géocentriques, temps non qualifiés, WCS non validée et noyau cométaire non vérifié ne permettent pas de certifier identité, position ou visibilité. Aucun seuil de magnitude instrumentale inventé.
- CP6 : produire JSON/CSV et fiche de contrôle avec conditions satisfaites, bloquantes ou inconnues. `positive_control_validated` reste faux dans ce lot. Aucun appel de détection, recalage ou association sur les comètes ; les positions attendues ne sont pas données à un moteur. Si la vitesse est hors domaine, conserver ce résultat et préparer les besoins d'un futur essai adapté, sans demander d'assouplir les seuils. Si elle est compatible, décrire les preuves encore nécessaires avant un essai aveugle. Ne pas confondre préparation et contrôle effectivement réussi.
- CP7 : `examples/make_positive_control_demo.py` et `examples/plot_positive_control.py`. Exercice entièrement fictif : huit images Bayer et référence inventée à 250 secondes d'arc/h, explicitement hors domaine actuel, plus référence absente comme cas inconnu. Graines 2026112801 et dates inventées ; aucune requête réseau pour la démonstration. Figures publiques calculées : décisions de préparation, comparaison des vitesses et vues fixes fictives ; animation facultative seulement si utile. Les vues de copies réelles, dates, désignations observées, coordonnées et réponses JPL détaillées restent privées.
- CP8 : `tests/test_positive_control.py`, données fictives de développement distinctes de la démonstration. Vérifier regroupement, choix déterministe avec lacune, refus des cadences/doublons/chemins dangereux, copies et fichiers modifiés, absence de recherche, requête limitée aux huit dates sans localisation, cas de référence absente/hors domaine, unités et réponses erronées, intégrité des preuves et dessins sans calcul scientifique supplémentaire. Tests ciblés puis suite complète. Sources Python avec avis GPL et titulaire.
- CP9 : version compatible `0.16.0-alpha.1`, paquet `0.16.0a1`, sans tag/release. Guide illustré `docs/CONTROLE-POSITIF-REEL.md`, TUTORIEL, parcours débutant, SOURCES et autres MD concernés. Définir comète, noyau, éphéméride, UTC supposé et géocentre en phrases courtes ; commandes exactes, erreurs, alternatives textuelles et limites. Références primaires JPL et règles de rédaction accessible ; aucune compréhension enfant ou conformité complète revendiquée.
- CP10 : exécuter le parcours fictif, préparer la série réelle sélectionnée et faire la seule requête autorisée ; garder le refus si une dépendance manque. Gardes contre écritures sur supports, réseau d'analyse hors requête JPL explicitement autorisée, et modification d'anciennes données. Reproduire depuis commit propre avec les copies et la réponse en cache, sans USB ni réseau. Vérifier paramètres/moteurs historiques, empreintes, licences, liens et confidentialité. Revue du coordinateur, publication par PR, intégration et comparaison main GitHub/distant/local. Aucun contrôle positif naturel réussi ni validation indépendante annoncé sans les preuves requises.

Précision CP3/CP5 à publier avant son code : une copie peut être intègre alors que son lot échoue au contrat historique de configuration. Séparer ces deux états dans la préparation ; conserver le refus du contrat et sa raison, sans modifier ses règles ou les en-têtes. Permettre `copy --local-workset` pour relier des copies déjà établies et vérifiées à la préparation, sans les réécrire ni relire le support. Revalider tailles, empreintes et métadonnées par rapport au plan avant cette réutilisation. Ajouter les tests de refus de configuration et de copie modifiée. La requête autorisée reste limitée aux mêmes huit dates et à la même désignation.

Réalisation du lot 28, plans préalables publiés **`3799e33`** et **`a3b66df`** :

- CP1/CP2 : inventaire exploratoire local relu sans support ; groupes courts conservés. Huit poses fixées par la sélection déterministe, avec cadence 240–360 s et durée 1800–2700 s. Le simple choix des voisins des repères aurait violé la cadence ; les limites ne changent pas. Aucune sélection après examen de l'éphéméride ou des pixels.
- CP3/CP5 : huit copies créées en lecture `rb` des seuls chemins fixés, sans parcours USB. Empreintes source/copie/source concordantes et métadonnées anciennes vérifiées ; absence de SHA historiques des pixels conservée. Le contrat historique refuse la configuration, malgré l'intégrité des copies. La précision du plan sépare ces états avant son code. Réutilisation des copies locales sans nouvelle lecture source ou réécriture de FITS ; refus et en-têtes intacts.
- CP4 : une requête JPL autorisée, limitée au nom et aux huit dates, géocentre uniquement. Aucun champ ou site terrestre transmis. La réponse est reçue mais le premier lecteur attend une colonne julienne absente du format calendaire reçu. Prise en charge des deux formats documentés, puis reprise hors ligne de la même réponse ; anciens reçu et réponse préservés. Paramètres de requête identiques, aucune nouvelle requête. Documentation API 1.3, signature reçue 1.2 ; unités et colonnes contrôlées.
- CP5/CP6 : vitesse géocentrique conditionnelle hors du domaine 5–120 secondes d'arc/h, avec refus de configuration. Horloge, géométrie absolue et repère central restent non qualifiés. Préparation achevée, **aucun contrôle positif naturel validé**, détection, recalage ou association nouvelle. Les détails réels restent privés.
- CP7/CP9 : exercice et trois PNG publics entièrement fictifs, référence à 250 hors domaine, plus cas sans référence gardé inconnu. Positions fictives rendues cohérentes avec la vitesse et test indépendant ajouté ; aucune référence réelle ou règle modifiée. Textes de remplacement, descriptions fixes, commandes, erreurs et limites selon les règles de rédaction. Version `0.16.0-alpha.1`, Python installé `0.16.0a1`, sans tag/release.
- CP8/CP10 : **39 nouveaux tests fictifs réussis en 5,81 s**. Neuf commandes hors ligne rendent `0,2,0,2,0,0,0,2,0` ; les codes 2 conservent un contrôle non validé. Les gardes préservent **163 anciens fichiers** et cinq médias CC0, sans accès source/réseau d'évaluation, écriture réelle/NPY ou recherche. Audit de 280 fichiers publics, licences/liens, neuf commandes, 107 anciens fichiers Python hors version et quatre sources Photutils épinglées. Suite globale finale, reproduction et publication à préciser après exécution. Revue du coordinateur, sans validation indépendante ou qualification scientifique annoncée.

Reproduction depuis le commit propre **`f189c22`** : mêmes neuf codes attendus, huit sources fictives et huit copies identiques, huit copies réelles intactes et réutilisées. Les sélections et décisions des trois préparations ainsi que leurs trois CSV sont identiques ; les chemins et métadonnées de provenance des JSON peuvent varier. Les **neuf PNG** sont identiques, dont les trois publics. La réponse JPL brute initiale est identique, sans nouvelle requête. Les 163 anciens fichiers surveillés et cinq médias CC0 restent intacts, sans support/réseau, écriture réelle/NPY, détection, recalage ou association. Aucune validation positive naturelle ; les refus restent conservés. Les changements après reproduction concernent seulement les Markdown.

Suite globale finale : **728 tests réussis en 341,74 secondes**, dont les 39 nouveaux tests fictifs. Aucun contrôle positif naturel n’est validé.

Publication par la [PR nº 11](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/11), avec 22 fichiers relus. Les deux plans préalables et les preuves sont conservés. Tests locaux ; aucun contrôle automatique GitHub configuré dans le dépôt. Le contrôle final compare `main` sur GitHub, sa référence distante et la copie locale. Aucun tag ou release créé.

Livraison logicielle alpha.5 : [PR #43](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/43). Planifier T1-S2B avant toute mesure supplémentaire. Les limites scientifiques de S2A restent inchangées.
