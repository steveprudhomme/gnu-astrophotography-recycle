# Feuille de route

[English version](ROADMAP.en.md).

GNU Astrophotography Recycle réutilise les archives astronomiques du Seestar S50 pour rechercher des passages suspects et préparer des mesures traçables.
Le périmètre initial comprend aussi la photométrie, les étoiles variables et les exports scientifiques, encore à qualifier.

**Version : `0.17.0-alpha.62` / `0.17.0a62`. Projet expérimental. Mise à jour : 2 janvier 2027.**
Priorité : obtenir une récupération naturelle vérifiable, puis traiter une séance avant d’étendre la fouille.
Les moteurs et seuils historiques restent conservés. Aucun nouveau calcul scientifique n’a été lancé pendant la révision R37.

## REG-20 — admissibilité depuis les rapports locaux, 2 janvier 2027

Mandat limité : chercher une fenêtre de comète admissible dans les seules preuves déjà enregistrées.
Cette reprise explicite couvre cet audit et sa publication ; aucun FITS, USB, détecteur, recalage ou rejeu.

- [x] REG-20-A — Publier ce plan et vérifier le commit distant avant code ; sceller la liste des JSON retenus.
- [x] REG-20-B — Coordinateur : `src/gar/comet_report_audit.py`, couverture du manifeste, effectifs et six critères conservés par contexte.
- [x] REG-20-C — Coordinateur : `examples/comet_report_audit_demo.py`, `examples/run_comet_report_audit.py`, cas fictifs et lecture bornée sous garde.
- [x] REG-20-D — Coordinateur : `tests/test_comet_report_audit.py`, refus, inconnues, doublons, partitions et contexte des modèles.
- [x] REG-20-E — Agent documentaire : `docs/FENETRES-COMETES-RAPPORTS.md`, miroir EN, chapitre 127 FR/EN et `docs/images/fenetres-cometes-rapports.svg`.
- [x] REG-20-F — Coordinateur : sources testées publiées avant audit réel, bilan, SemVer, revue, PR et GitHub.

EX-20-1 : partir du manifeste local de 166 identités et de l'index des rapports achevés, sans lire le rapport consolidé de 442 Mo.
Retenir les 36 rapports indexés dont toutes les identités appartiennent au manifeste ; ajouter les contextes historiques REG-14 et REG-15.
Sceller chemins JSON explicites, empreintes et exclusions ; les autres rapports et les données non mesurées restent hors conclusion.
Lire au plus 8 Mio par JSON et 32 Mio cumulés, séquentiellement ; ne jamais suivre les chemins FITS présents dans les documents.
EX-20-2 : réutiliser la lecture historique des six critères, des indicateurs stricts et du rattachement à la référence.
Vérifier les partitions enregistrées sans les recréer ; distinguer effectif inféré des indices, effectif mesuré et contrôles réellement appariés.
Quarante centres source sont nécessaires pour dix contrôles avec la règle du quart ; ils ne garantissent ni appariement ni couverture.
Une référence d'identité n'est pas une validation indépendante ; un résultat exploratoire ne vaut pas admission stricte.
Ne jamais transporter un modèle, ses métriques ou ses contrôles vers une autre fenêtre ; conserver les doublons avec leur contexte.
EX-20-3 : relire les métadonnées mises en cache pour compatibilité, ordre et écarts temporels déclarés, sans qualifier UTC ou présence physique de comète.
Rendre chaque fenêtre admissible à une préparation séparée, bloquée ou inconnue, avec ses raisons et les données absentes.
Rendre la couverture des 166 identités, les fenêtres uniques et le premier contexte admissible par ordre lexical, s'il existe.
T-20-1 : tester 39/40 centres, six critères, valeurs manquantes, partition invalide, contexte erroné et référence non indépendante.
Garde inchangée : durée ≤ 600 s, mémoire résidente < 4 Gio, RAM libre > 1 Gio, disque libre > 3 Gio ; aucun calcul parallèle.
Critère de fin : inventaire expliqué, même sans fenêtre admissible ; aucune validation naturelle ou absence d'objet déduite.
Guide Google Drive relu ; tutoriel illustré FR/EN et commentaires utiles bilingues ; version prévue `0.17.0-alpha.62` / `0.17.0a62`.
Rapports réels privés, figures publiques fictives ; moteurs, seuils, plafonds, anciens résultats et verrou de réserve inchangés.

## REG-20 : résultat et prochaine porte

**Aucune fenêtre admissible n'est établie dans les rapports retenus.**
L'audit examine 38 contextes, représentant 37 sélections ordonnées distinctes ; un doublon reste conservé par contexte.
36 contextes sont bloqués et deux demeurent inconnus ; aucune sélection de préparation n'est proposée.
Les rapports représentent 148 des 166 identités du manifeste ; 18 restent hors des fenêtres représentées dans ce périmètre.
140 identités ont une partition source cohérente enregistrée ; sept possèdent aussi un effectif source mesuré dans le même contexte.
Les effectifs inférés des partitions connues vont de 5 à 36 ; les contrôles appariés enregistrés vont de 0 à 8.
Ces valeurs ne sont pas de nouvelles mesures ; références, occurrences répétées et inconnues restent distinguées.
41 JSON totalisant 3 884 323 octets ont été lus ; trois rapports hors manifeste et un rapport volumineux restent exclus.
La conclusion ne couvre ni toutes les archives, ni les données non mesurées, ni le contenu du rapport exclu.
31 tests passent ; garde réelle terminée en 1,336 s, pointe observée de 116,99 Mio, mesure finale et groupe vidé.
Aucun FITS, détecteur, ajustement, accès USB ou rejeu ; moteurs, seuils, plafonds, sources et rapports historiques intacts.
Voir le [guide illustré REG-20](docs/FENETRES-COMETES-RAPPORTS.md) et le chapitre 127 FR/EN.

**Suite proposée REG-21, non exécutée :** préparer l'examen documentaire des 18 identités non représentées.
Chercher dans les métadonnées et journaux locaux pourquoi leurs rapports manquent, puis fixer un éventuel lot futur.
Ne pas traiter les images, relancer une fenêtre bloquée ou promettre davantage d'étoiles pendant cette préparation.
Toute autre méthode ou tout autre contrôle positif naturel demande une décision distincte.

## REG-19 — diagnostic de deux copies locales, 2 janvier 2027

Mandat limité : comprendre le manque de centres de contrôle, avec deux copies locales fixées avant pixels.
La reprise explicite couvre ce diagnostic et sa publication ; aucune grande fouille ou nouvelle réserve.

- [x] REG-19-A — Publier ce plan et vérifier son commit distant avant code ; sceller la sélection locale avant pixels.
- [x] REG-19-B — Coordinateur : `src/gar/star_shortage.py`, trace du détecteur inchangé, comptages des rejets et grille descriptive du fond.
- [x] REG-19-C — Coordinateur : `examples/star_shortage_demo.py`, `examples/run_star_shortage.py`, exemple fictif et exécution réelle limitée.
- [x] REG-19-D — Coordinateur : `tests/test_star_shortage.py`, parité, refus, comptages, masque, grille et conservation des données.
- [x] REG-19-E — Agent documentaire : `docs/MANQUE-ETOILES-CONTROLE.md`, miroir EN, chapitre 126 FR/EN et `docs/images/manque-etoiles-controle.svg`.
- [x] REG-19-F — Coordinateur : sources testées publiées avant pixels, deux diagnostics privés, revue visuelle, bilan, SemVer, PR et GitHub.

EX-19-1 : choisir le premier non-référent refusé du rejeu REG-15 et le premier non-référent accepté du rejeu REG-10.
L'ordre est celui des rapports existants ; aucun choix selon les nouveaux résultats ou nouvelles lectures de pixels.
Les poses ont même durée de 10 s, gain 80 et géométrie ; filtres, champs et dates différents restent des facteurs confondants.
Sceller leurs chemins locaux explicites, empreintes, centres/statistiques historiques et liens aux manifestes ; ne pas parcourir les supports.
EX-19-2 : lire seulement ces deux FITS, séquentiellement, dans le groupe surveillé REG-18-G.
Exécuter une trace par pose du code historique inchangé ; vérifier centres et statistiques contre les valeurs enregistrées.
Ne pas refaire de recalage, recherche de mobiles, injection, comparaison FWHM, séance, conception ou réserve.
Conserver 5 × bruit, FWHM 2 réduite, moyenne 2 × 2, tous filtres, masques, marges, isolation et plafonds.
Épingler la version et les sources internes Photutils utilisées ; refuser une trace incompatible ou une parité manquante.
EX-19-3 : compter maxima proposés, valeurs finies, bornes de centres, netteté, rondeurs, marge et isolation.
Conserver les motifs individuels ; un maximum proposé n'est pas une étoile confirmée.
Mesurer médiane et dispersion par neuf tuiles 3 × 3, avec les mêmes paramètres de rejet statistique.
Décrire les variations du fond et le rapport bruit global/local ; ne réinjecter aucun de ces résultats dans la détection.
Conserver une vue annotée réelle privée par pose ; les figures et tests publics restent fictifs.
T-19-1 : vérifier la trace sur cas fictifs, les bornes inclusives, le masquage, l'ordre et l'absence d'ajustement.
Garde conservée : durée ≤ 600 s, mémoire résidente < 4 Gio, RAM libre > 1 Gio, disque libre > 3 Gio ; deux poses, aucun calcul parallèle.
Critère de fin : deux diagnostics fidèles aux centres conservés, ou refus expliqué ; hypothèses et limites explicites, sans succès imposé.
Guide Google Drive relu ; tutoriel illustré FR/EN, commentaires utiles bilingues, version prévue `0.17.0-alpha.61` / `0.17.0a61`.
Sans USB, catalogue, rejeu de réserve ou publication de nouveaux médias réels ; anciens rapports et verrou inchangés.

## REG-19 : résultat et prochaine porte

**Les deux traces reproduisent exactement les centres et statistiques conservés.**
La pose refusée fournit 28 maxima proposés, puis 26 centres : un rejet de netteté et un de rondeur.
La marge et l'isolation ne retirent aucun centre supplémentaire ; aucun pixel n'est masqué dans cette pose.
Même accepter les 28 propositions ne suffirait pas aux 40 centres nécessaires pour réserver dix contrôles.
Ces maxima ont déjà passé le seuil, la séparation et le bord du détecteur ; ils ne recensent pas toutes les étoiles réelles.
La pose acceptée fournit 365 propositions et 273 centres ; les rejets sont conservés par étape.
Le bruit global/local médian vaut environ 1,001 dans le cas refusé et 1,035 dans le cas accepté.
À l'échelle fixée des neuf tuiles, le cas refusé ne montre pas de forte inflation globale du bruit.
Cette observation n'exclut pas toute difficulté locale et n'établit pas la densité réelle du champ ou la sensibilité aux sources faibles.
Filtres, champs et dates différents empêchent une attribution causale entre les deux poses.
27 tests passent ; le diagnostic réel surveillé termine en 1,643 s, avec pointe observée de 164,41 Mio et groupe vidé.
Deux FITS locaux lus, deux appels diagnostiques, aucun ajustement, recherche de mobile, rejeu de réserve ou accès USB.
Moteurs, seuils, plafonds, copies et anciens rapports intacts ; vues annotées réelles inspectées et gardées privées.
Voir le [guide illustré REG-19](docs/MANQUE-ETOILES-CONTROLE.md) et le chapitre 126 FR/EN.

**Suite proposée REG-20, non exécutée :** chercher dans les rapports locaux déjà mesurés une fenêtre de comète capable de réserver les contrôles.
Vérifier effectifs et autres critères avant de proposer un essai ; quarante centres ne garantissent pas l'admission.
Si aucune fenêtre n'est admissible, consigner cette limite et décider d'un autre contrôle positif naturel ou d'une méthode distincte.
Aucun réglage de seuil, nouvelle image, nouveau détecteur ou traitement général n'est autorisé par cette proposition.

## REG-18-G — surveillance du vrai processus, 1er janvier 2027

Nouveau mandat limité après le point de quota : réparer la surveillance, sans image ni rejeu de conception/réserve.
Le compteur est déjà à 50 % restant ; cette reprise explicite couvre seulement REG-18-G et sa publication.
Guide Google Drive relu ; préserver les anciens résultats, le verrou réservé et les moteurs scientifiques.

- [x] G-A — Publier ce plan et vérifier le commit distant avant code.
- [x] G-B — Coordinateur : `src/gar/process_guard.py`, groupe Windows créé avant démarrage, identité du vrai processus et mesures mémoire.
- [x] G-C — Coordinateur : adapter uniquement la surveillance dans `examples/stellar_experiment_demo.py` ; nouveaux essais scientifiques toujours bloqués.
- [x] G-D — Coordinateur : `examples/process_guard_demo.py`, `tests/test_process_guard.py`, essais sans images et arrêt de tout le groupe.
- [x] G-E — Agent documentaire : `docs/SURVEILLANCE-PROCESSUS.md`, miroir EN, chapitre 125 FR/EN, `docs/images/surveillance-processus.svg`.
- [x] G-F — Coordinateur : bilan, MD concernés, version `0.17.0-alpha.60` / `0.17.0a60`, revue et mise à jour de la PR 103.

EX-G-1 : créer un groupe de processus Windows avec fermeture entraînant l'arrêt des membres, avant de libérer le lanceur suspendu.
Identifier le processus Python par échange lié au lancement ; vérifier son appartenance au groupe avant toute tâche.
Maintenir la surveillance jusqu'à une mesure finale, y compris pour une tâche courte ; refuser identité absente ou douteuse.
EX-G-2 : conserver exactement 600 s, mémoire résidente < 4 Gio, RAM libre > 1 Gio et disque libre > 3 Gio.
Conserver l'intervalle de 0,1 s ; distinguer mesures échantillonnées et limite matérielle stricte, qui n'est pas garantie.
Arrêter tout le groupe sur dépassement, erreur de mesure ou exception ; vérifier l'absence de processus restant.
EX-G-3 : tester une allocation fictive de 64 Mio, une fin normale, une erreur et un arrêt réel sur mesure de dépassement simulée.
Les simulations conservent les limites de production ; ne pas allouer 4 Gio pour provoquer le refus.
T-G-1 vérifie identité, hausse de mémoire observée, fermeture, refus et conservation des sources/rapports historiques.
Critère de fin : correctif et preuves sans images ; aucune validation rétroactive de la mémoire des seize essais REG-18.
Ne pas générer/lire d'image, appeler détecteur/fit, relancer la réserve, retirer son verrou ou accéder à l'USB.
Les lancements scientifiques restent suspendus après cette livraison ; aucune nouvelle autorisation scientifique implicite.

## REG-18-G : résultat, 2 janvier 2027

**La garde du vrai processus est corrigée et vérifiée sans images.**
Le lanceur suspendu entre dans un groupe Windows avant son démarrage ; tous ses descendants restent contenus.
Un échange propre au lancement vérifie le PID du processus réel et son appartenance au groupe avant la tâche.
Une seconde mesure suit la fin de tâche avant d'autoriser la sortie ; les allocations très courtes restent contrôlées.
Les accords sont publiés atomiquement ; une erreur, une identité douteuse ou un dépassement entraîne l'arrêt du groupe.
16 tests sans images passent ; la démonstration finale réussit ses six contrôles, avec groupes vides après nettoyage.
L'allocation réelle de 64 Mio produit une hausse observée de 65,58 Mio ; le processus et les bibliothèques ont aussi leur coût.
La mesure de 4 Gio est simulée pour vérifier l'arrêt réel ; aucune allocation de 4 Gio ni modification des plafonds.
Les limites restent 600 s, mémoire résidente < 4 Gio, RAM libre > 1 Gio et disque libre > 3 Gio.
Les mesures restent échantillonnées : ce dispositif ne garantit pas un plafond matériel strict.
Sources scientifiques, trois sources REG-17, deux résultats REG-18 et verrou réservé conservés ; aucun détecteur, fit, image ou USB.
Voir le [guide illustré REG-18-G](docs/SURVEILLANCE-PROCESSUS.md) et le chapitre 125 FR/EN.

**Limite conservée :** la mémoire des seize anciens essais REG-18 reste non qualifiée ; aucun rejeu n'a eu lieu.
La comparaison initiale ne montre toujours aucun gain d'effectif et conserve la détection sans vérité à largeur 3.
REG-18-C reste ouvert pour cette preuve historique incomplète ; la correction opérationnelle ne la reconstitue pas.
**Suite :** examiner le bilan conservé et choisir une hypothèse vérifiable avant d'autoriser un autre essai scientifique.
Les lancements scientifiques restent bloqués ; la présente livraison ne les autorise pas.

## REG-18 — comparaison stellaire fictive, 1er janvier 2027

Mandat : appliquer le protocole REG-17 sur ses scènes fictives, sans FITS réel, USB ou catalogue.
Objectif : mesurer les détections et recalages avec deux largeurs, sans choisir une variante après lecture de la réserve.

- [x] REG-18-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-18-B — Coordinateur : `src/gar/stellar_experiment.py`, génération déterministe, extracteur distinct et appariement univoque à la vérité.
- [ ] REG-18-C — Coordinateur : `examples/stellar_experiment_demo.py`, exécution séquentielle bornée, progression et rapports locaux neufs.
- [x] REG-18-D — Coordinateur : `tests/test_stellar_experiment.py`, parité historique, vérité, refus et garde de ressources.
- [x] REG-18-E — Agent documentaire : `docs/ESSAI-STELLAIRE-FICTIF.md`, miroir EN, chapitre 124 FR/EN et figure `docs/images/essai-stellaire-fictif.svg`.
- [x] REG-18-F — Coordinateur : sources testées publiées avant réserve, bilan, SemVer, PR et GitHub.
- [x] REG-18-G — Correctif opérationnel après revue : surveiller le vrai processus Python sous Windows, pas son lanceur.
  Conserver les seize premiers essais et leur preuve mémoire incomplète ; aucun rejeu de réserve ni réglage scientifique.
  Vérifier le correctif sur des processus fictifs sans image avant publication ; cette vérification ne répare pas les anciennes mesures mémoire.

EX-18-1 : valider le JSON REG-17 existant et ses trois sources avant génération ; ne pas modifier ce contrat.
Les nouveaux fichiers ne remplacent aucun moteur ; seule la FWHM passe de 2 à 3 pixels réduits.
Garder tous les seuils, filtres, masques, marges, règles d'isolation, paramètres et plafonds historiques.
Vérifier la parité du chemin FWHM 2 avec `registration.detect`, y compris les refus et l'ordre des centres.
EX-18-2 : générer les quatre scènes, huit poses chacune, avec les graines et la recette fixées dans REG-17.
Les deux largeurs utilisent exactement les mêmes pixels ; la vérité séparée ne guide ni extraction ni recalage.
Mesurer l'appariement univoque de cardinalité maximale, puis de coût quadratique minimal, dans le rayon descriptif de 3 pixels natifs.
Conserver récupérations, détections sans vérité, erreurs de centre, comptages, capacité et six critères ; garder tous les refus.
EX-18-3 : exécuter d'abord les quatre scènes de conception ; publier et épingler le code testé avant la réserve.
Exécuter ensuite la réserve une fois, sans réglage, sélection opportuniste, changement de seuil ou réessai automatique.
Chaque couple scène/largeur reste borné à 600 s, mémoire < 4 Gio, RAM libre > 1 Gio et disque libre > 3 Gio.
Huit poses maximum par essai ; un seul calcul à la fois ; conserver chaque arrêt et sa raison.
T-18-1 : vérifier parité, graines, déterminisme, absence d'accès FITS, appariement ambigu et limites avant les scènes réservées.
Critère de fin : tableau complet ou refus expliqué pour chaque essai ; aucun succès exigé ni récupération naturelle revendiquée.
Le compteur de quota est contrôlé entre étapes ; sauvegarder et publier au premier point sûr à 50 % restant.
Guide Google Drive relu ; tutoriel illustré FR/EN et commentaires utiles bilingues ; version prévue `0.17.0-alpha.59` / `0.17.0a59`.
Aucun tag/release, nouvel essai réel ou changement du protocole réservé autorisé ici.

## REG-18 : point de sauvegarde, garde mémoire à corriger

Les huit comparaisons de conception et huit de réserve sont exécutées avec le code publié `48991e3`.
Les deux largeurs retrouvent toutes les positions fictives des trois champs : 512, 512 et 256 par ensemble.
Chaque largeur admet sept recalages par champ de 64 étoiles ; le champ de 32 reste refusé.
La largeur 3 ajoute une détection sans vérité dans le champ large réservé ; aucun gain d'effectif n'est établi.
95 tests ciblés et historiques passent ; ces tests ne valident pas la surveillance réelle du processus.
**Preuve mémoire incomplète :** Windows lance un autre processus Python ; la garde suivait seulement le lanceur.
Les premières mesures d'environ 4 Mio ne décrivent donc pas la mémoire du calcul.
Les rapports originaux, la réserve et son verrou restent conservés ; aucun rejeu ni réglage après réserve.
La garde est corrigée par REG-18-G ci-dessus ; les nouveaux lancements scientifiques restent suspendus.
Au point alpha.59, le compteur avait atteint 50 % restant ; la reprise explicite ci-dessus se limite à REG-18-G.
Voir le [guide illustré FR/EN](docs/ESSAI-STELLAIRE-FICTIF.md) et le chapitre 124.
**Suite :** choisir une hypothèse justifiée par les rapports conservés avant toute décision de nouvel essai.
Aucun FITS réel, USB, catalogue, mobile naturel qualifié, tag ou release.

## REG-17 — protocole distinct d'extraction stellaire, 1er janvier 2027

Mandat : préparer et sceller une expérience fictive, sans exécuter un nouveau détecteur ou lire les FITS réels.
Objectif : comparer une largeur de modèle différente, sans promettre plus d'étoiles et sans changer de seuil ou plafond.

- [x] REG-17-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-17-B — Coordinateur : `src/gar/stellar_protocol.py`, contrat des variables et invariants ; `tests/test_stellar_protocol.py`, vérification des changements permis.
- [x] REG-17-C — Coordinateur : `examples/stellar_protocol_demo.py`, publication locale d'un protocole JSON neuf avec sources épinglées.
- [x] REG-17-D — Agent documentaire : `docs/PROTOCOLE-EXTRACTION-STELLAIRE.md`, miroir EN, chapitre 123 FR/EN, `docs/images/protocole-extraction-stellaire.svg`.
- [x] REG-17-E — Coordinateur : tests, protocole figé, bilan, SemVer, PR et GitHub ; aucun essai réservé ou réel ici.

EX-17-1 : conserver le moteur historique ; candidat distinct DAOStarFinder avec largeur FWHM 3 au lieu de 2 pixels réduits.
Seule cette largeur peut varier ; garder seuil 5 × bruit, moyenne 2 × 2, saturation 65 000, marge 10 native, isolation 8 native et séparation 4 réduite.
Conserver les filtres de forme, estimation du bruit, ordre par flux, masques et paramètres de recalage historiques.
La statistique du filtre dépend de sa largeur ; même multiplicateur de bruit ne signifie pas même probabilité de fausse alarme.
EX-17-2 : fixer quatre scènes fictives futures : champ riche 64 sources, sources larges 64, champ pauvre 32, bruit seul 0.
Chaque scène utilise huit poses 512 × 512 et deux graines distinctes de conception/réserve ; aucune image générée ou consultée ici.
Fixer les mesures futures : récupérations et faux rapprochements par appariement univoque à la vérité séparée, erreurs de centres, comptages, réserve et six critères.
Le rayon descriptif de comparaison à la vérité est 3 pixels natifs, identique au rayon historique ; ce n'est pas une nouvelle règle d'admission.
Conserver tous les résultats négatifs, les fonds bruit seul et les refus ; aucun réglage après les scènes réservées.
EX-17-3 : sceller les sources, paramètres, scènes, unités et budgets dans un JSON local neuf ; refuser une modification hors largeur déclarée.
Garde inchangée par essai futur : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; huit poses maximum, aucun parallélisme de calcul.
T-17-1 vérifie les invariants, variantes interdites, graines distinctes, sources épinglées et absence d'appel au détecteur/fit.
Critère de fin : protocole reconstructible et validé, pas une amélioration scientifique démontrée.
Guide Google Drive relu ; documentation illustrée FR/EN, version prévue `0.17.0-alpha.58` / `0.17.0a58`, sans tag/release.

## REG-17 : résultat et prochaine porte

**Le protocole est scellé et validé ; la comparaison des extracteurs reste à exécuter.**
Le candidat futur ne pourra changer que la largeur du modèle : trois au lieu de deux pixels réduits.
Les seuils, les six critères d'admission et les plafonds historiques restent identiques.
Le même multiplicateur de bruit ne garantit pas la même probabilité de fausse alarme avec un noyau différent.
Quatre scènes futures sont fixées : champ riche, sources larges, champ pauvre et bruit seul.
Leurs graines de conception et de réserve, leur recette, les mesures et les budgets sont déclarés avant toute génération.
Le JSON épingle trois sources et les versions des dépendances ; la validation refuse tout écart au contrat.
76 tests ciblés et historiques passent. Aucun nouveau détecteur, scène réservée, FITS réel, USB ou catalogue n'est exécuté dans cette préparation.
Aucun gain de centres fiables, recalage ou récupération naturelle n'est établi.
Voir le [guide illustré REG-17](docs/PROTOCOLE-EXTRACTION-STELLAIRE.md) et le chapitre 123 du tutoriel.

**Suite proposée REG-18, non exécutée :** implémenter le candidat distinct selon ce protocole et essayer les scènes fictives de conception.
Conserver ensuite les résultats réservés sans ajustement ; garder les refus et les résultats négatifs.
Cette suite n'autorise pas encore un nouvel essai sur les images réelles.

## REG-16 — capacité des contrôles enregistrés, 1er janvier 2027

Mandat : JSON locaux uniquement, sans FITS, USB, détecteur, fit ou nouveau rapprochement temporel de mobiles.
Objectif : expliquer les limites de capacité, distinguer réserve, correspondances et couverture, sans changer de seuil.
Critère de fin : chaque pose possède un diagnostic ou une inconnue ; aucune réadmission ou récupération exigée.

- [x] REG-16-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-16-B — Coordinateur : `src/gar/control_capacity.py`, audit des partitions et correspondances sous modèles figés.
- [x] REG-16-C — Coordinateur : `examples/control_capacity_demo.py`, `examples/run_control_capacity.py`, exemples fictifs et entrées JSON scellées.
- [x] REG-16-D — Coordinateur : `tests/test_control_capacity.py`, bornes, partitions, inconnues et absence de fit.
- [x] REG-16-E — Agent documentaire : `docs/CAPACITE-CONTROLES.md`, miroir EN, chapitre 122 FR/EN, `docs/images/capacite-controles.svg`.
- [x] REG-16-F — Coordinateur : sources testées publiées avant audit réel, bilan, SemVer, PR et GitHub.

EX-16-1 : sceller résultat REG-15, rejeu figé et manifeste ; chacun≤8 Mio, total≤32 Mio. Vérifier leurs liens et les sources.
Ne pas suivre les chemins FITS présents dans ces documents ; conserver sélection, centres, modèles et anciens résultats.
EX-16-2 : vérifier indices valides, disjoints et exhaustifs ; comparer réserve enregistrée à `max(1,N//4)` sans refaire la partition.
Calculer le plafond de contrôles et d'ajustements ; quarante centres source sont nécessaires pour réserver dix contrôles avec cette règle.
Cette nécessité n'est ni un nouveau seuil, ni une garantie d'admission, de couverture ou de récupération.
EX-16-3 : recomptabiliser les correspondances sous chaque matrice figée avec `mutual`, sans `solve` ou `rigid_fit`.
Vérifier les comptages enregistrés et le recouvrement éventuel des indices de référence entre groupes, sans nouvelle association de mobiles.
Un nombre de références ne prouve pas seul une borne globale disjointe : les groupes sont rapprochés séparément.
T-16-1 : cas fictifs autour de39/40 centres, partitions incohérentes, référence réutilisée, valeurs absentes et fonctions de fit interdites.
Garde conservée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; aucun réessai automatique.
Rapports réels privés, tutoriel fictif illustré FR/EN selon le guide Google Drive relu ; version prévue `0.17.0-alpha.57` / `0.17.0a57`, sans tag/release.

## REG-16 : résultat et prochaine porte

**L'audit des partitions et des comptages est terminé ; la capacité réservée reste insuffisante.**
Les partitions source sont valides, disjointes et exhaustives ; leurs tailles suivent la règle historique.
Les correspondances recomptées sous les matrices figées reproduisent les nombres enregistrés, sans aucun fit.
Réserver dix contrôles par quart entier exige au moins quarante centres source ; cette nécessité n'est pas une garantie d'admission.
Les comptages avant les filtres finaux restent eux aussi insuffisants sur cette fenêtre ; retirer seulement ces filtres ne suffit pas.
Le moteur rapproche les groupes séparément : un indice de référence peut être réutilisé, comme le montre l'exercice fictif.
Aucun recouvrement de référence n'est observé dans les groupes réels examinés ; cela n'établit pas une règle générale de disjonction.
88 tests ciblés et historiques passent. Les JSON, sources, modèles, décisions, seuils et plafonds restent intacts.
Aucun FITS, USB, détecteur, fit, catalogue ou recherche de mobile ; aucune récupération naturelle qualifiée.
Voir le [guide illustré REG-16](docs/CAPACITE-CONTROLES.md) et le chapitre 122 ; détails réels privés.

**REG-17 livré ci-dessus :** protocole fictif scellé, aucune comparaison de détecteurs ou récupération revendiquée.

## REG-15 — fenêtre de comète rapprochée, 1er janvier 2027

Mandat : sélectionner huit poses locales rapprochées, puis essayer leur recalage historique, sans USB ou catalogue.
Critère de fin : sélection figée avant pixels, huit détections et sept recalages ou refus conservés ; aucun succès imposé.

- [x] REG-15-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-15-B — Coordinateur : `src/gar/close_comet_window.py`, sélection déterministe depuis les cartes du manifeste, sans lire ses chemins externes.
- [x] REG-15-C — Coordinateur : `examples/run_close_comet_window.py`, `examples/close_comet_window_demo.py`, entrée scellée et rejeu distinct.
- [x] REG-15-D — Coordinateur : `tests/test_close_comet_window.py`, ordre, métadonnées, refus, intégrité et parcours synthétique.
- [x] REG-15-E — Agent documentaire : `docs/POSES-COMETE-RAPPROCHEES.md`, miroir EN, chapitre 121 FR/EN et `docs/images/poses-comete-rapprochees.svg`.
- [x] REG-15-F — Coordinateur : sources testées publiées avant essai réel, garde, bilan, SemVer, PR et GitHub.

EX-15-1 : lire le seul workset local de comète déjà connu, au plus8 Mio ; ignorer les chemins source externes.
Classer les entrées par DATE-OBS puis empreinte ; retenir les huit premières poses distinctes, sans consulter leurs pixels ou scores.
Exiger cartes primaires2D, dimensions communes paires, même configuration instrument/cible/filtre/Bayer/exposition/gain/mode temporel.
Les heures déclarées doivent être croissantes, même date et écarts≤1800 secondes ; une heure lisible ne qualifie pas UTC.
EX-15-2 : sceller chemins explicites et empreintes avant images ; copies32 Mio maximum chacune,256 Mio cumulés.
Charger les huit copies une fois via le chargeur historique ; hachages avant/après et source du manifeste inchangés.
EX-15-3 : utiliser `gar.registration_replay.replay`, détecteur et fit historiques inchangés, première référence fixe, aucun réessai ou modèle fourni.
Conserver les six critères20/10,0,75/1,5 pixel,six cellules,quatre quadrants et tous les paramètres/plafonds historiques.
Aucune recherche de mobiles, région cible, injection, recalage faible, catalogue ou COM-01 ; une admission n'est pas une récupération de comète.
T-15-1 : sélection synthétique indépendante de l'ordre, incohérences et refus avant pixels ; T-15-2 : parcours réel des fonctions sur FITS entièrement fictifs.
Garde inchangée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; rapports réels privés, sans relance automatique.
Guide Google Drive relu ; tutoriel illustré FR/EN, version prévue `0.17.0-alpha.56` / `0.17.0a56`, sans tag/release.

## REG-15 : résultat et prochaine porte

**La fenêtre rapprochée a été sélectionnée avant pixels puis réellement essayée ; ses recalages restent refusés.**
Huit détections et sept essais historiques ont été conservés, sans nouvelle recherche de mobiles ou récupération de comète.
Les erreurs médianes et percentiles 95 satisfont les limites, mais les effectifs et certaines couvertures spatiales restent insuffisants.
Les groupes de contrôles réservés contiennent moins d'étoiles que le minimum requis ; la correspondance ne peut pas dépasser cette réserve.
Le nombre de références seul n'est pas une preuve de capacité, car les groupes sont rapprochés séparément par le moteur.
Copies, JSON, moteurs, modèles antérieurs, seuils et plafonds restent intacts ; aucun USB ou catalogue.
115 tests ciblés et historiques passent. Le code 2 conserve le refus scientifique, sans arrêt de ressources.
Les détails réels restent privés ; voir le [guide illustré REG-15](docs/POSES-COMETE-RAPPROCHEES.md) et le chapitre 121.

**REG-16 livré ci-dessus :** capacité auditée depuis les JSON, insuffisance réservée confirmée, aucun nouvel ajustement.

## REG-14 — admissibilité du contrôle positif naturel, 1er janvier 2027

Mandat : qualifier la fenêtre locale de comète déjà sélectionnée, sans USB, catalogue ou changement de paramètres.
Objectif : décider si un contrôle de récupération est réalisable, sans confondre recherche bloquée et objet manqué.
Critère de fin : huit copies et preuves liées contrôlées ; admissions, refus et inconnues conservés ; aucune récupération imposée.

- [x] REG-14-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-14-B — Coordinateur : `src/gar/comet_readiness.py`, admissibilité depuis les métriques historiques, sans fit ou détection.
- [x] REG-14-C — Coordinateur : `examples/comet_readiness_demo.py`, `examples/run_comet_readiness.py`, manifeste scellé et copie en lecture seule.
- [x] REG-14-D — Coordinateur : `tests/test_comet_readiness.py`, cas fictifs admis, refusés, incomplets et liens de provenance.
- [x] REG-14-E — Agent documentaire : `docs/CONTROLE-POSITIF-COMETE.md`, miroir EN, chapitre 120 FR/EN et `docs/images/controle-positif-comete.svg`.
- [x] REG-14-F — Coordinateur : sources testées publiées avant vérification réelle, bilan, SemVer, PR et GitHub.

EX-14-1 : sceller le plan historique S36, le résultat aveugle, le rapport de blocage et le résultat technique ; chacun≤8 Mio, total≤32 Mio.
Vérifier leurs empreintes et les sources historiques ; conserver les huit identités, ordre, temps déclarés et chemins explicitement sélectionnés.
EX-14-2 : vérifier les huit copies locales en flux,32 Mio chacune et256 Mio cumulés, empreintes avant/après ; aucun décodage de pixels requis.
EX-14-3 : relire les sept modèles avec les six critères historiques inchangés, référence identité distincte d'un contrôle.
Les métriques absentes restent inconnues ; zéro contrôle ne devient jamais un résidu nul.
Une admission stricte complète est nécessaire pour proposer l'essai distinct ; un refus bloque la qualification du contrôle positif.
Ne pas relancer un calcul déjà refusé, remplacer les modèles, baisser les seuils ou fournir une région cible à un moteur.
T-14-1 : cas fictifs des six critères, valeurs nulles, identité, incohérences et conservation des entrées.
T-14-2 : vérification réelle bornée de JSON et empreintes ; aucun FITS décodé, détecteur, fit ou requête externe.
Garde inchangée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; aucun réessai automatique.
Rapports et détails réels privés ; exercice et figure publics fictifs, tutoriel accessible FR/EN selon le guide Google Drive relu.
Version prévue `0.17.0-alpha.55` / `0.17.0a55`, sans nouvelle commande `gar`, tag ou release.

## REG-14 : résultat et prochaine porte

**La fenêtre conservée reste non admissible au contrôle positif avec les critères historiques.**
Les preuves liées et les empreintes des huit copies locales ont été vérifiées, sans décoder de pixel.
Les recalages enregistrés ne satisfont pas les contrôles stricts ; les métriques absentes restent inconnues.
Il ne s'agit pas d'une comète recherchée puis manquée : l'essai de récupération n'a pas été exécuté.
Les seuils, plafonds, modèles et résultats historiques restent intacts. Aucun détecteur, fit, USB ou catalogue.
85 tests ciblés et historiques passent. Les détails réels restent privés.
Voir le [guide illustré REG-14](docs/CONTROLE-POSITIF-COMETE.md) et le chapitre 120 du tutoriel.

**REG-15 livré ci-dessus :** fenêtre rapprochée essayée avec critères intacts ; recalages refusés, aucune récupération.

## REG-13 — revue des propositions différées par lots, 1er janvier 2027

Mandat : poursuivre la revue REG-12 sur les mêmes huit copies locales, sans détecteur, fit, nouvelle association ou USB.
Objectif : examiner les propositions encore différées, en distinguant génération, inspection, inconnues et identification non établie.
Livrables : partition complète scellée, lots d'au plus12 fiches, planches/GIF, atlas et observations privées liées aux médias.
Critère de fin : chaque proposition différée possède une observation de revue ou un refus conservé, avec résolution et portée explicites.
Le mandat couvre tous les lots successifs ; aucun accord supplémentaire n'est demandé entre les lots courants autorisés.

- [x] REG-13-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-13-B — Coordinateur : `src/gar/review_batches.py`, validation de l'historique de revue, partition stable, adaptation d'affichage et atlas.
- [x] REG-13-C — Coordinateur : `tests/test_review_batches.py`, partition exhaustive, absence de doublon, historique incomplet, plafonds et provenance des vues.
- [x] REG-13-D — Coordinateur : `examples/review_batches_demo.py`, historique déclaré entièrement fictif et plusieurs lots sans détecteur ou fit.
- [x] REG-13-E — Coordinateur : `examples/run_review_batch.py`, `tests/test_run_review_batch.py`, quatre JSON bornés et un lot explicite par exécution surveillée.
- [x] REG-13-F — Agent documentaire : `docs/REVUE-PROPOSITIONS-DIFFEREES.md`, miroir EN, chapitre119 des deux tutoriels et `docs/images/revue-propositions-differees.svg`.
- [x] REG-13-G — Coordinateur : publier les sources testées, exécuter les lots, examiner les atlas, conserver les notes, bilan FR/EN, SemVer, PR et GitHub.

EX-13-1 : sceller quatre JSON : recherche REG-11 figée, résultat REG-12, observations REG-12 et contrat de copies ; chacun≤8 Mio, total≤32 Mio.
Le nouveau manifeste conserve le texte exact du manifeste REG-12 pour vérifier sa liaison d'empreinte sans cinquième fichier externe.
Vérifier les sources précédentes, les modèles, paramètres, identités, copies et observations réellement liées aux fiches REG-12.
Un historique de revue incomplet ou sans provenance bloque la partition ; ne pas transformer une fiche générée en fiche inspectée.
EX-13-2 : garder le classement historique traînées/identifiant, puis nombre de poses décroissant, résidu croissant et identifiant lexical.
Exclure seulement les propositions dont les observations REG-12 sont liées au registre et aux empreintes des planches conservées.
Sceller avant pixels toute la partition des autres propositions, par lots disjoints d'au plus12 ; aucune sélection adaptée aux nouvelles images.
Conserver registre complet et liens entre propositions ; ne pas confondre partage exact d'une détection et identité physique.
EX-13-3 : conserver le moteur de galerie REG-12 intact ; chaque lot lui fournit seulement son sous-ensemble déclaré d'affichage.
Charger les huit copies une fois par lot avec le chargeur historique ; hachages avant/après,32 Mio par copie,256 Mio cumulés par chargement.
Produire les huit poses de chaque fiche, même sans position conservée, avec cadrage fixe, contraste commun et cadence GIF artificielle700ms.
Produire des atlas de quatre fiches maximum montrant les huit vues natives sans annotation et recalées marquées, à résolution réduite.
Les atlas sont des vues dérivées d'affichage ; les planches détaillées restent disponibles et aucune position ou mesure n'est recalculée.
EX-13-4 : examiner tous les atlas et noter les observations par proposition, avec fichier consulté et empreinte.
Ouvrir une planche détaillée si utile ; conserver toute ambiguïté sans conclusion d'absence, rejet automatique ou identification.
Nommer explicitement la résolution consultée ; une revue d'atlas n'est pas une inspection native pleine résolution ou une validation indépendante.
Conserver chaque lot interrompu ou refusé ; aucun réessai automatique. Vérifier le quota entre les lots et garder un point de reprise si nécessaire.
T-13-1 vérifie EX-13-1/2 par historique fictif, empreintes liées, refus avant pixels et partition exhaustive indépendante de l'ordre des propositions.
T-13-2 vérifie EX-13-3 par huit décodages par lot, aucun détecteur/fit, limite12, toutes les poses et atlas liés aux planches.
T-13-3 vérifie EX-13-4 par progression conservée, états génération/inspection séparés et commandes fictives réellement exécutées.
Garde inchangée pour chaque lot : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; lots successifs, aucun calcul parallèle.
Sources testées publiées avant lecture réelle ; détails et médias réels privés dans `local/`, tests et illustrations publics fictifs.
Aucun changement de moteur, modèle, seuil, plafond ou ancien résultat ; aucun catalogue, nouvelle fenêtre, shift-and-stack ou COM-01.
Guide Google Drive relu ; exigences/essais reliés, tutoriel illustré FR/EN accessible, sans conformité générale ou essai débutant inventé.
Version prévue `0.17.0-alpha.54` / `0.17.0a54`, sans nouvelle commande `gar`, tag ou release.

## REG-13 : résultat et prochaine porte

**Toutes les propositions précédemment différées ont une observation liée à leur atlas.**
La partition scellée a été traitée en lots successifs d'au plus douze fiches, sans nouveau détecteur ou fit.
Les huit poses de chaque fiche sont conservées ; les atlas consultés restent des vues à résolution réduite.
Aucun mobile naturel distinct n'est établi à cette résolution. Les ambiguïtés restent conservées, sans rejet automatique.
Cette revue interne par Codex n'est ni une inspection humaine, ni une inspection native pleine résolution ou une validation indépendante.
Les copies, modèles, JSON, sources, paramètres, seuils et plafonds restent intacts.
574 tests ciblés et historiques passent ; un avertissement attendu concerne un FITS fictif volontairement tronqué.
Un premier lancement a été refusé avant pixels : le manifeste antérieur incorporé avait ses fins de ligne normalisées.
Le texte exact a été rétabli, sans changer partition ou paramètres ; la trace du refus est conservée.
Les observations et médias réels restent privés. Aucun USB, catalogue, nouvelle fenêtre, shift-and-stack ou COM-01.
Voir le [guide illustré REG-13](docs/REVUE-PROPOSITIONS-DIFFEREES.md) et le chapitre 119 du tutoriel.

**REG-14 livré ci-dessus :** contrôle préparatoire bloqué, sans essai de récupération ou comète manquée.

## REG-12 — revue visuelle bornée des propositions, 1er janvier 2027

Mandat : examiner les propositions figées REG-11 sur les huit copies locales, sans détecteur, fit, USB ou catalogue externe.
Objectif : fournir les preuves visuelles et les limites utiles pour distinguer passages possibles, associations trompeuses et artefacts.
Livrables : registre complet, partage de détections, voisinage descriptif dans la première pose, sélection fixée et fiches privées.
Critère de fin : chaque proposition conserve son état ; chaque fiche sélectionnée est examinée ou garde un refus motivé.
Aucun objet confirmé, nouveau signal ou rejet automatique n'est requis. Le coordinateur effectue la revue interne, pas une validation indépendante.

- [x] REG-12-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-12-B — Coordinateur : `src/gar/proposal_review.py`, registre JSON, sélection déterministe et planches/GIF d'affichage sans nouvelle mesure.
- [x] REG-12-C — Coordinateur : `tests/test_proposal_review.py`, cas fictifs de mouvement, source fixe, partage, poses absentes et intégrité.
- [x] REG-12-D — Coordinateur : `examples/proposal_review_demo.py`, démonstration entièrement fictive avec positions fournies, sans détection ou fit.
- [x] REG-12-E — Coordinateur : `examples/run_proposal_review.py`, `tests/test_run_proposal_review.py`, quatre JSON scellés, huit copies explicites et contrôles d'intégrité.
- [x] REG-12-F — Agent documentaire : `docs/REVUE-VISUELLE-PROPOSITIONS.md`, miroir EN, chapitre 118 des deux tutoriels et `docs/images/revue-visuelle-propositions.svg`.
- [x] REG-12-G — Coordinateur : publier les sources testées, produire la galerie réelle sous garde, examiner les fiches, bilan FR/EN, SemVer, PR et GitHub.

EX-12-1 : sceller résultat REG-11, recherche figée, manifeste REG-11 et contrat REG-09 lié ; chacun≤8 Mio, total≤32 Mio.
Vérifier empreintes, sélection, ordre, huit identités, modèles et paramètres historiques ; ne pas remplacer les résultats antérieurs.
Conserver sources précédentes et paramètres ; ouvrir uniquement les huit copies explicites en lecture seule, 32 Mio chacune et 256 Mio cumulés.
Charger ces huit images une fois chacune avec le chargeur historique ; vérifier leurs empreintes avant/après et conserver les preuves privées.
EX-12-2 : conserver toutes les propositions, leurs positions et leur statut non confirmé ; aucun ajustement ou nouvelle association temporelle.
Décrire les détections partagées par identité exacte profil/pose/indice, sans les fusionner ou en déduire des objets physiques.
Pour les propositions multiposes, décrire la détection du même profil la plus proche dans la première pose, en pixels communs natifs.
Ce voisinage descriptif n'ajoute aucun seuil et ne prouve ni étoile fixe, ni identité, ni faux positif.
EX-12-3 : fixer avant lecture des pixels au plus 12 fiches, plafond de médias historique conservé.
Prioriser les traînées par identifiant ; compléter par nombre de poses décroissant, résidu croissant et identifiant lexical.
Conserver toutes les autres propositions comme revue visuelle différée ; le classement n'est ni une probabilité, ni une admission scientifique.
Chaque fiche représente les huit poses, même sans détection ; marquer séparément détection conservée, position absente et contexte.
Afficher pixels natifs sans annotation, copie annotée et vue recalée ; interpolation et contraste servent uniquement à l'affichage.
Utiliser les fonctions historiques d'échantillonnage et des bornes communes ; contraste fixé depuis la première vignette exploitable.
Un GIF utilise une cadence artificielle, jamais une vitesse physique. Une traînée seule reste non identifiée.
EX-12-4 : examiner les douze fiches au maximum et consigner observations, médias consultés, inconnues et conclusion prudente dans `local/`.
Conserver les propositions sources intactes. Aucune observation visuelle ne change les seuils ou ne devient une identification.
Les tests et illustrations publics sont fictifs ; images, coordonnées, heures, rapports et conclusions détaillées réels restent privés.
T-12-1 vérifie EX-12-1 par liens d'empreintes, refus avant pixels, absence de détecteur/fit et conservation des sources.
T-12-2 vérifie EX-12-2/3 par oracles fictifs, sélection indépendante de l'ordre, partage exact, huit panneaux et GIF avec poses sans détection.
T-12-3 vérifie EX-12-3/4 par rendu réel des médias fictifs, intégrité, contrôles d'affichage et distinction entre registre et revue visuelle.
Garde inchangée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; aucun réessai automatique.
Sources testées publiées avant lecture réelle ; aucun nouveau détecteur, fit, profil, seuil, plafond, catalogue, shift-and-stack ou COM-01.
Guide Google Drive relu ; exigences et essais reliés, rédaction accessible FR/EN, aucun essai débutant ou conformité globale inventé.
Version prévue `0.17.0-alpha.53` / `0.17.0a53`, sans nouvelle commande `gar`, tag ou release.

## REG-12 : résultat et prochaine porte

**Le registre est conservé et l'échantillon sélectionné a été examiné visuellement.**
Les huit copies ont été décodées une fois chacune, sans détecteur, nouvelle association temporelle ou ajustement.
Chaque fiche sélectionnée montre huit poses, y compris le contexte sans position conservée, en planche fixe et GIF.
Une traînée linéaire est visible dans une seule pose ; son origine reste non identifiée.
Les associations de points échantillonnées restent ambiguës près de sources compactes ou voisines ; aucun mobile naturel distinct n'est établi.
Les autres propositions restent marquées comme revue visuelle différée, sans conclusion sur leur contenu.
Le coordinateur a examiné les planches PNG ; les GIF ont été contrôlés pour leurs huit images et leur cadence artificielle.
Cette revue interne par l'assistant n'est ni une revue humaine ni une validation scientifique indépendante.
Les observations privées sont séparées du registre figé ; aucun résultat source n'est rejeté ou remplacé.
547 tests ciblés et historiques passent. Copies, JSON, modèles, moteurs, paramètres, seuils et plafonds restent intacts.
Aucun USB, catalogue, nouvelle détection, fit, identification, shift-and-stack ou COM-01.
Les médias et conclusions détaillées réels restent privés ; le [guide illustré REG-12](docs/REVUE-VISUELLE-PROPOSITIONS.md) et le chapitre 118 utilisent un exercice fictif.

**REG-13 livré ci-dessus :** revue des propositions différées terminée au niveau des atlas ; aucune identification établie.

## REG-11 — recherche bornée de passages, 1er janvier 2027

Mandat : utiliser les huit copies locales et les modèles figés REG-10 ; aucun USB, catalogue externe ou nouvelle fenêtre.
Objectif : vérifier le champ commun, puis chercher des propositions avec les profils historiques point, diffuse et streak.
Livrables : couverture géométrique, catalogues, propositions non confirmées, refus explicites et progression privée.
Critère de fin : chaque pose et profil possède un résultat ou un refus conservé ; aucun candidat ni succès imposé.
Responsable : coordinateur pour science, revue et publication ; agent documentaire pour les cinq supports attribués.

- [x] REG-11-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-11-B — Coordinateur : `src/gar/passage_search.py`, champ commun et recherche avec modèles figés, sans nouveau recalage.
- [x] REG-11-C — Coordinateur : `tests/test_passage_search.py`, géométrie connue, mobile fictif, absence de fit, refus et paramètres historiques.
- [x] REG-11-D — Coordinateur : `examples/passage_search_demo.py`, huit poses synthétiques et réponse connue séparée du calcul.
- [x] REG-11-E — Coordinateur : `examples/run_passage_search.py`, `tests/test_run_passage_search.py`, entrées scellées, chargement historique et contrôles avant/après.
- [x] REG-11-F — Agent documentaire : `docs/RECHERCHE-PASSAGES-BORNEE.md`, miroir EN, chapitre 117 des deux tutoriels et `docs/images/recherche-passages-bornee.svg`.
- [x] REG-11-G — Coordinateur : publier les sources testées, exécuter un essai réel sous garde, documenter résultats et limites, SemVer, PR et GitHub.

EX-11-1 : sceller le résultat REG-10, son rejeu figé, son manifeste et le contrat REG-09 lié ; chacun≤8 Mio, total≤32 Mio.
Vérifier leurs liens SHA-256, l'ordre des huit identités, la première référence et les sept admissions historiques.
Les modèles figés sont des entrées explicites, jamais des réponses pour régler les nouveaux profils. Aucun nouveau détecteur stellaire ou fit.
Vérifier les treize sources REG-10 et les sources supplémentaires de recherche, sans modifier moteurs, seuils ou plafonds.
Ouvrir seulement les huit chemins locaux déjà sélectionnés ; conserver limites32 Mio par copie et256 Mio cumulés.
Calculer les empreintes avant/après ; utiliser le chargeur historique, huit décodages, sans écriture sur les copies.
EX-11-2 : réduire par moyenne2×2 historique ; conserver masques des blocs non finis/saturés et centres natifs2*x+0,5.
Reprendre l'intersection des champs inverses et la marge16 pixels natifs du pipeline historique, sans nouveau seuil de fraction de champ.
Une intersection vide bloque les profils multiposes ; le profil streak garde son domaine natif individuel et ses refus.
EX-11-3 : appeler `detect_features` et `associate_tracks` avec les profils point et diffuse, paramètres `PROFILES` inchangés.
Conserver cinq fois le bruit,500 détections maximum,100000 hypothèses, trois poses minimum et demi-fenêtre d'amorçage.
Conserver vitesses0,0001–0,15 pixel réduit/seconde déclarée, déplacement1,5 pixel réduit et autres critères historiques.
Appeler `detect_streaks` une fois par pose avec `STREAK_PARAMETERS` inchangés ; une traînée seule n'identifie pas un satellite.
Ne pas supprimer préalablement les étoiles fixes, changer de profil après résultat, interpoler les pixels ou activer shift-and-stack.
Conserver centres natifs, coordonnées communes, unités réduites/natives, temps déclarés et compteurs ; une position transformée n'est pas une nouvelle mesure.
Un plafond ou un refus rend la couverture incomplète ; ne jamais le traduire en absence de mobiles.
EX-11-4 : conserver toutes les propositions privées, y compris doublons entre profils, sans les compter comme objets physiques distincts.
Ne pas comparer aux catalogues, qualifier UTC/astrométrie absolue, annoncer une découverte ou exécuter COM-01.
T-11-1 vérifie EX-11-1 par entrées synthétiques liées, empreintes, refus avant pixels et interdiction des fits.
T-11-2 vérifie EX-11-2 avec transformations connues, bords et champs disjoints, sans modifier les tableaux ou modèles.
T-11-3 vérifie EX-11-3/4 par récupération d'un mobile synthétique connu, contrôles historiques, refus de plafond et résultats négatifs conservés.
Garde inchangée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; aucun réessai automatique.
Sources testées publiées avant le calcul réel ; détails réels, manifestes et rapports dans `local/` ignoré.
Guide Google Drive relu ; traçabilité exigences/essais et rédaction accessible FR/EN appliquées sans conformité générale annoncée.
Version prévue `0.17.0-alpha.52` / `0.17.0a52` ; aucune nouvelle commande `gar`, tag ou release.

## REG-11 : résultat et prochaine porte

**Les trois recherches historiques se terminent sur les huit copies locales vérifiées.**
Les profils point, diffuse et streak conservent leurs résultats, domaines et limites.
Les propositions reproduisent celles déjà enregistrées pour cette fenêtre ; aucun nouveau signal distinct n'est établi.
Ce sont des propositions à examiner, pas des objets physiques distincts, des identifications ou des découvertes.
Huit décodages sont conservés ; aucun nouveau détecteur stellaire, fit, profil, seuil ou plafond n'a été utilisé.
Copies, modèles figés et entrées JSON restent intacts ; les preuves et détails réels restent privés.
489 tests ciblés et historiques passent, dont un contrôle de compatibilité avec le pipeline historique sur images fictives.
Les coordonnées, résidus et anciens enregistrements ont aussi été comparés depuis les JSON figés, sans rouvrir les FITS.
Un lancement a été refusé avant le programme et les FITS, à cause d'un chemin de sortie relatif dans la garde.
Le chemin de lancement absolu a été corrigé ; le calcul scientifique a été exécuté une fois, sans adaptation des paramètres.
Aucun USB, réseau d'analyse, catalogue, rééchantillonnage, shift-and-stack ou COM-01 ; UTC et astrométrie absolue restent non qualifiés.
Voir le [guide illustré REG-11](docs/RECHERCHE-PASSAGES-BORNEE.md) et le chapitre 117 du tutoriel.

**REG-12 autorisé puis livré ci-dessus :** registre conservé, échantillon visuel examiné ; observations et propositions non confirmées restent privées.
Le plan fixe l'échantillon avant les images. La livraison ne couvre ni toutes les propositions, ni une identification externe.

## REG-10 — rejeu borné du recalage historique, 1er janvier 2027

Mandat : exécuter un seul rejeu de recalage sur les huit copies REG-09, sans USB, nouvelle fenêtre ou recherche de mobiles. Guide Google Drive relu.
Objectif : mesurer les centres stellaires puis vérifier les sept recalages vers la première pose avec les fonctions historiques inchangées.
Livrables : contrôles d’entrées, catalogues de détection, sept résultats ou refus, comparaison aux modèles conservés et preuves de ressources.
Critère de fin : huit poses comptabilisées, chaque essai et refus conservé, comparaison tracée ; aucun succès imposé ou réglage après résultat.
Responsable : coordinateur ; agent documentaire pour les cinq supports attribués.

- [x] REG-10-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-10-B — Coordinateur : `src/gar/registration_replay.py`, détection/recalage historiques, refus explicites et comparaison après gel des résultats.
- [x] REG-10-C — Coordinateur : `tests/test_registration_replay.py`, vraie géométrie fictive, référence, seuils, exceptions et absence d’influence du cache.
- [x] REG-10-D — Coordinateur : `examples/registration_replay_demo.py`, huit FITS synthétiques étoilés, déplacements connus à part et démonstration native.
- [x] REG-10-E — Coordinateur : `examples/run_registration_replay.py`, `tests/test_run_registration_replay.py`, quatre JSON scellés, copies explicites et sorties privées avec progression.
- [x] REG-10-F — Agent documentaire : `docs/REJEU-RECALAGE-HISTORIQUE.md`, miroir EN, chapitre 116 des deux tutoriels et `docs/images/rejeu-recalage-historique.svg`.
- [x] REG-10-G — Coordinateur : sources testées publiées avant essai réel sous garde, bilan FR/EN, SemVer, revue, PR et synchronisation GitHub.

EX-10-1 : vérifier contrat REG-09, rapport de préparation, manifeste de préparation et rapport historique de la seule fenêtre sélectionnée.
Conserver leurs empreintes, les huit identités SHA-256:HDU0, chemins, ordre, métadonnées et première référence ; aucune substitution.
Le contrat REG-09 reste `sealed_not_executed` dans l’historique : le mandat REG-10 autorise ce nouveau rejeu sans modifier l’ancien fichier.
Lire au plus8 Mio par JSON et32 Mio cumulés ; copies locales régulières sans liens,32 Mio chacune et256 Mio cumulés.
Vérifier les empreintes des copies avant/après et les cartes d’en-tête attendues avant le premier décodage.
EX-10-2 : utiliser `_load_images` et son précontrôle de chargement historiques inchangés ; décoder chaque copie une seule fois.
Ce chargeur ouvre une fois chaque en-tête pour contrôle, puis une fois chaque FITS pour ses pixels ; aucune écriture FITS.
Vérifier les dimensions natives communes et le budget historique de chargement avant toute allocation de pixels.
EX-10-3 : appeler `gar.registration.detect` une fois par pose, sans changer paramètres ou ordre de luminosité.
Conserver centres natifs et statistiques de chaque détection. Une détection refusée bloque les ajustements ; aucune reprise avec un autre profil.
Si les huit détections réussissent, appeler `gar.archive_processing.fit_registration` une fois pour chacune des sept autres poses.
La première pose reste une identité de référence, jamais un contrôle réussi. Aucun modèle conservé ne fournit le nouveau calcul.
Les sept essais sont indépendants et prévus : garder une exception par pose sans essayer une seconde hypothèse de profil ou référence.
Toute erreur de ressources interrompt la mission ; les états encore non exécutés restent visibles dans la progression.
Conserver les six critères20/10,0,75/1,5 pixel,six cellules,quatre quadrants, rayon3 pixels,80 centres et1000 hypothèses.
Ne jamais appeler `process_window`, les détecteurs de mobiles, les catalogues externes, l’interpolation de pixels ou COM-01.
EX-10-4 : figer les sept nouveaux résultats avant de comparer au rapport historique de cette même fenêtre.
Rapporter égalité exacte, différences numériques maximales et changements de verdict, sans sélectionner le meilleur résultat ou remplacer l’ancien.
Une réussite des six critères concerne le recalage relatif stellaire ; elle ne qualifie ni UTC, astrométrie absolue ou objet naturel.
T-10-1 vérifie EX-10-1/2 par refus avant pixels, empreintes, budget et compte de décodages sur FITS fictifs.
T-10-2 vérifie EX-10-3/4 par transformations fictives connues, contrôles exclus du fit historique, refus, cache modifié sans effet et compte des appels.
Garder progression et rapports réels dans `local/` ignoré ; tests et schéma publics entièrement fictifs, documentation et commentaires FR/EN.
Garde conservée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; arrêt explicite sans relance automatique.
Version prévue `0.17.0-alpha.51` / `0.17.0a51`, sans nouvelle commande publique `gar`, tag ou release.

## REG-10 : résultat et prochaine porte

**Rejeu réel terminé : les sept recalages relatifs satisfont les six critères historiques.**
Les huit copies locales fixes ont été décodées une fois chacune ; huit détections et sept appels au recalage historique sont conservés.
La première pose reste une identité de référence, pas un contrôle. Les modèles conservés sont reproduits exactement après gel des résultats.
Copies, JSON, ancien contrat, paramètres, seuils et plafonds restent intacts.
388 tests ciblés et historiques passent ; la surveillance des ressources est terminée sans USB ou réseau d’analyse.
Aucune recherche de mobiles, interpolation de pixels, consultation de catalogue externe ou opération COM-01 n’a été lancée.
Ce résultat qualifie le recalage stellaire relatif de cette fenêtre, pas UTC, l’astrométrie absolue ou un objet naturel.
Voir le [guide illustré REG-10](docs/REJEU-RECALAGE-HISTORIQUE.md) et le chapitre 116 du tutoriel.

**REG-11 autorisé puis livré ci-dessus :** trois recherches terminées ; les propositions reproduisent les signaux déjà enregistrés.
Le plan publié fixe modèles d’entrée, profils historiques, masques et critères ; les refus et propositions non confirmées sont conservés.
La livraison ne couvre aucune fouille générale ou identification externe.

## REG-09 — vérifier les copies et sceller le rejeu, 1er janvier 2027

Mandat : copies locales uniquement, sans USB, écriture sur les FITS ou réseau d’analyse. Guide Google Drive relu.
Objectif : retrouver les huit copies REG-08 par empreinte, vérifier leurs en-têtes et préparer un contrat reproductible de recalage.
Livrables : résolution des identités, empreintes avant/après, comparaison des métadonnées et contrat scellé ou arrêt motivé.
Critère de fin : huit copies conformes et contrat privé vérifié, ou toutes les raisons de blocage conservées ; aucun recalage requis.
Responsable : coordinateur ; agent documentaire pour les cinq supports attribués ci-dessous.

- [x] REG-09-A — Publier le plan et vérifier son commit distant avant code.
- [x] REG-09-B — Coordinateur : `src/gar/replay_contract.py`, résolution des identités, compatibilité des métadonnées et contrat distinct sans fit.
- [x] REG-09-C — Coordinateur : `tests/test_replay_contract.py`, faux manifestes, conflits, références, métadonnées, temps déclarés et arrêts.
- [x] REG-09-D — Coordinateur : `examples/replay_contract_demo.py`, huit FITS entièrement fictifs, vérification d’en-têtes sans décodage de pixels.
- [x] REG-09-E — Coordinateur : `examples/prepare_local_replay.py`, `tests/test_prepare_local_replay.py`, manifeste scellé, chemins limités et vérification réelle bornée.
- [x] REG-09-F — Agent documentaire : `docs/CONTRAT-REJEU-LOCAL.md`, miroir EN, chapitre 115 des deux tutoriels et `docs/images/contrat-rejeu-local.svg`.
- [x] REG-09-G — Coordinateur : sources publiées avant vérification réelle, garde, preuves privées, SemVer, revue, PR et synchronisation GitHub.

EX-09-1 : conserver la sélection, l’ordre, la fenêtre et la référence REG-08 ; aucune substitution après résultat.
Entrées JSON scellées : résultat et manifeste REG-08, checkpoint et rapport de la fenêtre retenue, deux worksets locaux explicitement connus.
Lire seulement ces JSON, chacun≤8 Mio et total≤32 Mio ; ne pas reparcourir l’archive ou charger la grande synthèse.
Rattacher chaque identité SHA-256:HDU aux entrées workset dont les trois empreintes sont égales ; HDU primaire0 seulement pour ce contrat.
Les chemins source externes restent des étiquettes ; ne jamais les résoudre, sonder ou ouvrir.
Conserver les alias locaux de même empreinte ; choisir selon l’ordre des worksets scellés, puis le chemin local lexical.
Les huit chemins de copies retenus sont explicites dans le manifeste avant vérification ; aucun chemin FITS découvert à l’exécution.
EX-09-2 : valider des fichiers réguliers sans lien sous `local/`, au plus32 Mio chacun et256 Mio cumulés.
Calculer leurs empreintes avant et après ; ouvrir chaque FITS une seule fois en lecture seule pour son en-tête, jamais `.data`.
Vérifier le HDU primaire2D, BITPIX standard, dimensions positives et données physiquement non tronquées, sans lire les valeurs des pixels.
Comparer aux cartes en cache les champs structurels, l’instrument, la cible, le filtre, Bayer, exposition, mode et temps déclarés.
Conserver la configuration historique de séance : dimensions, OBJECT, INSTRUME, FILTER, BAYERPAT, EXPTIME, EQMODE et TIMESYS identiques.
Comparer aussi GAIN, BSCALE/BZERO et la date déclarée comme contrôles de compatibilité explicités, sans modifier les moteurs.
EX-09-3 : les huit DATE-OBS doivent être lisibles, strictement croissantes, même date déclarée et écarts≤1800 secondes.
Une heure lisible ou TIMESYS déclaré ne qualifie pas UTC ; conserver cette limite dans le contrat et tous les résultats.
Un champ requis manquant, une empreinte différente, un ordre incohérent ou une incompatibilité bloque le contrat ; ne pas changer la sélection.
EX-09-4 : sceller un futur rejeu d’une seule fenêtre, référence à la première pose, huit images maximum, détection et recalage historiques.
Reprendre les paramètres, critères et empreintes exacts des sources : 80 centres de triangles, tolérance2 pixels,1000 hypothèses,rayon3 pixels.
Conserver les six critères20/10,0,75/1,5 pixel,six cellules,quatre quadrants et les autres paramètres historiques sans remplacement de résultat.
Le contrat n’exécute aucun détecteur, fit, transformation de pixels, recherche de mobile, identification externe ou COM-01.
Le rejeu effectif exige une prochaine étape distincte ; un contrat prêt n’est pas une validation du recalage ou une découverte.
T-09-1 vérifie EX-09-1 par empreintes, alias, ordre et refus des chemins externes avant inspection.
T-09-2 vérifie EX-09-2/3 sur FITS synthétiques : hachages intacts, métadonnées modifiées, troncature, ordre et accès `.data` interdit.
T-09-3 vérifie EX-09-4 par paramètres/source figés, contrat cohérent, aucun fit et conservation des anciens résultats.
Garde conservée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio. Rapports et détails réels privés dans `local/`.
Version prévue `0.17.0-alpha.50` / `0.17.0a50`, sans nouvelle commande publique `gar`, tag ou release.

## REG-09 : résultat et prochaine porte

**Huit copies locales sélectionnées sont conformes ; le contrat de rejeu est scellé et non exécuté.**
Les empreintes avant/après concordent, chaque en-tête a été ouvert une fois en lecture seule et les métadonnées correspondent au cache.
La configuration et l’ordre des heures déclarées satisfont le contrat préparatoire ; une heure lisible ne qualifie pas UTC.
Aucun pixel décodé, détecteur, fit ou recherche de mobile exécuté. Les matrices et résultats historiques restent intacts.
307 tests ciblés et historiques passent. La vérification réelle surveillée est terminée sans USB ou réseau d’analyse.
Chemins, en-têtes, identifiants et contrat réels restent privés ; seules des illustrations fictives sont publiées.
Voir le [guide illustré REG-09](docs/CONTRAT-REJEU-LOCAL.md) et le chapitre 115 du tutoriel.

**REG-10 autorisé puis livré ci-dessus :** rejeu borné terminé ; sept modèles relatifs satisfont les critères historiques.
Utiliser le contrat scellé, le détecteur/recalage historiques inchangés et la première pose comme référence ; conserver chaque refus.
Cette documentation seule n’autorise ni recherche de mobiles, fouille générale ou COM-01.

## REG-08 — repérer des fenêtres locales documentées, 1er janvier 2027

Mandat : JSON déjà locaux seulement ; aucun FITS, USB ou réseau d’analyse. Guide Google Drive relu.
Objectif : inventorier les preuves disponibles et préparer un essai distinct sur une fenêtre mieux documentée, sans nouveau calcul d’image.
Livrables : bilan par fenêtre et pose, refus et inconnues conservés, sélection préparatoire déterministe ou absence motivée de sélection.
Critère de fin : chaque entrée sélectionnée possède sa raison, ses preuves et ses limites ; aucun nouveau modèle ou candidat requis.
Responsable : coordinateur ; agent documentaire pour les cinq supports attribués.

- [x] REG-08-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-08-B — Coordinateur : `src/gar/window_readiness.py`, inventaire séparant positions mesurées, comptages et métriques historiques liées à leur fenêtre.
- [x] REG-08-C — Coordinateur : `tests/test_window_readiness.py`, cas fictifs riches, pauvres, concentrés, incomplets, références identité et modèles exploratoires.
- [x] REG-08-D — Coordinateur : `examples/window_readiness_demo.py`, exemple fictif vérifiable sans fit ou image.
- [x] REG-08-E — Coordinateur : `examples/run_window_readiness.py`, `tests/test_window_readiness_runner.py`, manifeste scellé, lecture bornée et provenance.
- [x] REG-08-F — Agent documentaire : `docs/FENETRES-LOCALES-PREPAREES.md`, miroir EN, chapitre 114 des deux tutoriels et `docs/images/fenetres-locales-preparees.svg`.
- [x] REG-08-G — Coordinateur : calcul JSON réel sous garde après publication des sources, bilan public générique, SemVer, revue, PR et synchronisation.

EX-08-1 : lire les petits checkpoints existants des archives locales v1/v2 et leurs seuls rapports de fenêtres explicitement listés.
Sceller ces chemins et empreintes avant analyse ; aucune découverte récursive, lecture des grandes synthèses ou suivi de chemin FITS.
Limiter à 512 rapports, 8 Mio par rapport et 64 Mio cumulés ; traiter un rapport à la fois.
Conserver chaque rapport manquant ou trop volumineux comme non lu, avec sa raison ; ne pas relever les limites.
Pour la sélection, exiger aussi les indices disjoints d’apprentissage et de contrôle déjà enregistrés.
Les empreintes REG-02 concernent le HDU primaire ; ne les rattacher qu’aux identités de pose suffixées `:0`.
Conserver séparément les contextes v1/v2, sessions, références et profils ; dédupliquer une sélection identique sans mélanger ses métriques.
Huit poses distinctes sont nécessaires pour la sélection préparatoire ; toute autre fenêtre garde son statut et sa raison.
EX-08-2 : relire les six critères des modèles enregistrés, avec unités natives et association exacte pose/référence/fenêtre.
Conserver 20 apprentissages, 10 contrôles, médiane≤0,75 pixel, p95≤1,5 pixel, six cellules et quatre quadrants.
Une référence identité n’est pas un contrôle réussi ; un modèle exploratoire ne devient jamais strict par simple comptage.
Les métriques enregistrées ne revalident ni matrices, étoiles, horloge ou astrométrie absolue.
EX-08-3 : relire le catalogue REG-02 déjà mesuré et son manifeste ; relier les poses par empreinte, jamais par proximité supposée.
Avec les positions conservées, compter les 80 premiers centres et leur répartition sans choisir de nouvelles paires ou référence opérationnelle.
Sans positions, garder la répartition inconnue ; les anciens modèles conservent seulement la portée de leurs métriques enregistrées.
Ne pas additionner des comptages provenant de profils ou de poses différentes pour atteindre 30.
EX-08-4 : proposer une seule fenêtre déterministe dont les sept modèles non identité satisfont les six critères enregistrés et leurs drapeaux stricts.
Choisir par ordre lexical de contexte puis identifiant de fenêtre, sans score de mobile, nouveau résidu ou réglage.
Cette sélection prépare un prochain contrat : disponibilité des copies et métadonnées restent à revérifier ; aucun ajustement n’est autorisé ici.
Si aucune fenêtre ne satisfait ce niveau de preuve, conserver l’absence et décrire les preuves à obtenir, sans fabriquer de sélection.
Les cas REG-07 refusés restent refusés ; aucun plafond relevé, changement de seuil, nouveau détecteur, fit, COM-01 ou recherche générale.
Garde conservée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio. Entrées intactes, rapports réels privés.
T-08-1 vérifie EX-08-1/3 par identités, empreintes, refus et lecture sans suivi de chemins d’observation.
T-08-2 vérifie EX-08-2/4 par frontières des six critères, valeurs absentes/non finies, drapeaux, contexte et sélection déterministe.
Preuves locales dans `local/` ; tests et illustration publics entièrement fictifs, commentaires et documentation FR/EN.
Version prévue `0.17.0-alpha.49` / `0.17.0a49`, sans nouvelle commande publique `gar`, tag ou release.

## REG-08 : résultat et prochaine porte

**Une fenêtre locale de huit poses est retenue pour préparation depuis ses preuves enregistrées.**
Ses sept modèles non identité satisfont les six métriques enregistrées, les drapeaux stricts, la référence et les partitions disjointes.
Il s’agit d’un inventaire de preuves : aucune matrice, identité stellaire, horloge ou nouveau recalage n’est validé.
La sélection suit l’ordre lexical contexte/fenêtre, sans score de mobile ou mélange de contextes et profils de catalogue.
Conserver chaque refus et un rapport volumineux non lu. L’exhaustivité concerne les deux checkpoints scellés, pas toute l’archive.
250 tests ciblés et historiques passent. Entrées lues et sources historiques intactes ; aucun FITS, USB, fit ou COM-01.
Voir le [guide illustré REG-08](docs/FENETRES-LOCALES-PREPAREES.md) et le chapitre 114 du tutoriel.

**REG-09 autorisé puis livré ci-dessus :** copies et en-têtes vérifiés, contrat de rejeu scellé sans exécution.
Vérifier copies exactes, empreintes, HDU et compatibilité d’acquisition ; sceller ensuite un contrat de rejeu borné avant traitement d’image.
Ne pas transporter un modèle en cache entre fenêtres ou déduire un UTC qualifié des dates déclarées.

## REG-07 — capacité exacte avant plafond, 1er janvier 2027

Mandat : rapports et catalogues JSON locaux seulement, sans FITS, USB ou réseau d’analyse. Guide Google Drive relu.
Objectif : savoir si le graphe compatible avant plafond permet davantage de correspondances distinctes que les votes conservés.
Livrables : graphe borné, certificat de cardinalité exacte, comparaison avant/après et décision explicite sur cette piste.
Critère de fin : votes et compteurs historiques reproduits, témoins et couvertures vérifiés, résultat positif ou négatif conservé.
Responsable : coordinateur ; agent documentaire sur les cinq supports attribués ci-dessous.

- [x] REG-07-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-07-B — Coordinateur : `src/gar/precap_capacity.py`, union diagnostique des correspondances compatibles et certificats avant/après.
- [x] REG-07-C — Coordinateur : `tests/test_precap_capacity.py`, oracle indépendant, inclusion, collisions, orientation, filtres, plafond et refus.
- [x] REG-07-D — Coordinateur : `examples/precap_capacity_demo.py`, géométrie fictive, preuves et comparaison vérifiable.
- [x] REG-07-E — Coordinateur : `examples/run_precap_capacity.py` et `tests/test_precap_capacity_runner.py`, six JSON scellés, provenance, sorties neuves et garde.
- [x] REG-07-F — Agent documentaire : `docs/CAPACITE-AVANT-PLAFOND.md`, miroir EN, chapitre 113 des deux tutoriels et `docs/images/capacite-avant-plafond.svg`.
- [x] REG-07-G — Coordinateur : résultats privés, bilan public sans détails réels, SemVer, Markdown, revue, PR et synchronisation GitHub.

EX-07-1 : garder les 80 premiers centres, les filtres `triangles`, l’écart des longueurs≤2 pixels et l’orientation identique.
Pour chaque couple de triangles compatible, ajouter ses trois arêtes de centres dans une matrice booléenne de 80 × 80 au maximum.
Cette union est diagnostique : elle ne produit aucun nouveau vote opérationnel ou appariement admis et ne relève aucun plafond.
Rejouer en parallèle le tas historique des 1000 candidats ; exiger les mêmes votes, nombres de candidats et états de plafond que REG-04.
Comparer chaque incidence avant/après aux traces REG-05 et chaque capacité après plafond au certificat positif REG-06.
Calculer le cardinal injectif maximal par `matching_certificate` inchangé ; vérifier arêtes du témoin, unicité des sommets et couverture de même taille.
Vérifier graphe après inclus dans avant, capacité après≤capacité avant≤borne marginale REG-05.
EX-07-2 : conserver la référence et l’ordre des huit catalogues ; les comparaisons sans matrice restent non examinées.
Une capacité avant<30 ferme cette piste pour cette comparaison et ces centres ; une capacité≥30 n’autorise aucun ajustement.
La répartition spatiale, l’identité physique et les résidus restent non qualifiés. Aucun témoin de preuve ne devient une observation admise.
Ne sélectionner aucune nouvelle recette, paire d’apprentissage, contrôle, modèle ou objet mobile. COM-01 reste non exécuté.
Tester d’abord les cas fictifs par énumération indépendante sur petits graphes et couples de triangles, y compris des collisions de sommets.
Les seuils 20/10,0,75/1,5 pixel,six cellules,quatre quadrants,rayon 3 pixels,80 centres et 1000 candidats restent inchangés.
EX-07-3 : lire six JSON explicitement scellés, chacun≤4 Mio, et vérifier leurs empreintes et chaînes de provenance avant/après.
Entrées : catalogues REG-02, rapport REG-04, trace et manifeste REG-05, résultat et manifeste REG-06, tous déjà locaux.
Publier les sources testées avant le calcul réel. Garder les graphes, indices, comptes par pose et chemins réels dans `local/` ignoré.
Garde conservée : durée≤600 s, mémoire<4 Gio, RAM libre>1 Gio, disque libre>3 Gio ; arrêt explicite sur écart ou limite.
Aucun nouveau FITS, catalogue externe, recalage de pixels, fit ou accès USB ; copies et anciens résultats intacts.
Version prévue `0.17.0-alpha.48` / `0.17.0a48`, sans tag/release ; documentation FR/EN et schéma entièrement fictif.
T-07-1 vérifie EX-07-1 par oracle et rejeu ; T-07-2 vérifie EX-07-2 par certificats et absences conservées.
T-07-3 vérifie EX-07-3 par refus avant calcul, empreintes, garde et revue de confidentialité. Preuves locales conservées.
La revue interne, les tests logiciels et les preuves de graphe ne constituent pas une validation scientifique indépendante.

## REG-07 : résultat et prochaine porte

**Capacités exactes certifiées ; les comparaisons refusées examinées restent sous 30 avant plafond.**
Le plafond perd certaines possibilités, mais une autre répartition ne fournirait pas 20+10 paires distinctes avec ces mêmes centres et règles.
La borne marginale surestime parfois la capacité : des centres se partagent un partenaire.
Clore cette piste de répartition pour les refus examinés. Ne pas étendre cette conclusion à toutes les photos ou archives Seestar.
Le graphe associé au modèle conditionnel antérieur satisfait la condition d’effectif ; aucun nouvel ajustement ou modèle n’est admis.
193 tests ciblés et historiques passent. Votes, incidences, sources et six JSON restent intacts.
Aucun FITS, USB ou réseau d’analyse utilisé. COM-01 reste non exécuté ; aucune nouvelle candidature annoncée.
Voir le [guide illustré REG-07](docs/CAPACITE-AVANT-PLAFOND.md) et le chapitre 113 du tutoriel.

**REG-08 autorisé puis livré ci-dessus :** preuves locales inventoriées et fenêtre préparatoire proposée, sans nouveau recalage.
Repérer celles dont les centres mesurés sont assez nombreux et répartis, puis préparer un contrat distinct de recalage.
Conserver seuils et refus ; cette documentation seule n’autorise ni analyse générale ou ajustement.


<a id="ast-s50"></a>

## Essais prévus de recherche d’astéroïdes avec le Seestar S50

Les essais fictifs peuvent avancer pendant REG-07. Figer le protocole avant d’évaluer le jeu réservé. Les essais réels dépendent du recalage et des autorisations existantes. [Exigences et critères de vérification](docs/DOSSIER-LANCEMENT.md#asteroid-requirements).

- [ ] AST-01 — Consigner le verdict REG-07 et vérifier l’admissibilité des fenêtres réelles.
- [ ] AST-02 — Tester la couverture de la grille entre les vitesses essayées.
- [ ] AST-03 — Mesurer la perte de signal lent pour les deux références stellaires.
- [ ] AST-04 — Vérifier le regroupement des pics, les mesures indépendantes et les limites temporelles.
- [ ] AST-05 — Établir les courbes de récupération et les fausses alertes pour les quatre configurations.
- [ ] AST-06 — Vérifier la récupération naturelle à l’aveugle, puis documenter la couverture de T1 si les critères sont atteints.

<a id="com-s50"></a>

## Essais prévus de recherche de comètes avec le Seestar S50

Les essais fictifs peuvent avancer pendant REG-07 et réutilisent AST-02 à AST-05. Le contrôle réel porte sur les huit poses locales sélectionnées selon les autorisations existantes. [Exigences et critères de vérification](docs/DOSSIER-LANCEMENT.md#comet-requirements).

- [ ] COM-S50-01 - Figer les témoins fictifs, les valeurs injectées et le jeu réservé.
- [ ] COM-S50-02 - Comparer les récupérations ponctuelles et diffuses sur les mêmes empilements à taux de fausses alertes comparable.
- [ ] COM-S50-03 - Mesurer la fraction de flux conservée selon le rayon, la référence stellaire et le canal.
- [ ] COM-S50-04 - Vérifier le diagnostic de forme sur témoins ponctuels et diffus avec le même flou de mouvement.
- [ ] COM-S50-05 - Exécuter le contrôle COM-01 à l’aveugle après admission du recalage. Consigner les recherches indisponibles et les ambiguïtés.

<a id="sat-s50"></a>

## Essais prévus de recherche de satellites artificiels avec le Seestar S50

[Exigences et critères de vérification](docs/DOSSIER-LANCEMENT.md#satellite-requirements). Commencer par les traînées sur une pose. Réserver l’empilement aux fenêtres dont le recalage et la couverture le permettent.

- [ ] SAT-S50-01 — Comparer les trois détecteurs à l’aveugle sur les témoins fictifs, à taux de fausses alertes par pose comparable.
- [ ] SAT-S50-02 — Vérifier sur pixels natifs les orientations et les extrémités visibles, y compris les traces verticales et tronquées.
- [ ] SAT-S50-03 — Rejouer les quatre traces historiques, comparer les satellites distincts et mesurer les associations fortuites aux heures témoins.
- [ ] SAT-S50-04 — Mesurer la couverture de la grille, la perte de flux et le gain de l’empilement sur les séquences admissibles.
- [ ] SAT-S50-05 — Évaluer la méthode figée sur une séance réservée avec revue indépendante. Consigner couverture, omissions, fausses alertes et ambiguïtés.

## REG-06 — ambiguïtés, bornes et essai conditionnel, 1er janvier 2027

Mandat : JSON locaux conservés uniquement, sans FITS, USB ou réseau d’analyse ; plafonds et seuils historiques inchangés. Guide Drive relu.
Objectif : établir la capacité et l’unicité des correspondances, puis essayer une levée d’ambiguïté strictement séparée si ses conditions sont satisfaites.
Livrables : certificats de cardinalité et d’unicité, ambiguïtés conservées, essai conditionnel ou arrêt, comparaison aux résultats historiques.
Critère de fin : certificats vérifiés et essai entièrement tracé sans changement après résultats ; aucun succès exigé pour clore.
Responsable : coordinateur ; agent documentaire pour les cinq supports attribués ci-dessous.

- [x] REG-06-A — Publier le plan et vérifier le commit distant avant code.
- [x] REG-06-B — Coordinateur : `src/gar/vote_feasibility.py`, graphes de faisabilité, preuves d’unicité et profil séparé de sélection sur apprentissage seul.
- [x] REG-06-C — Coordinateur : `tests/test_vote_feasibility.py`, oracle exhaustif sur petits graphes, certificats, ambiguïtés, contrôles exclus du choix et refus.
- [x] REG-06-D — Coordinateur : `examples/vote_feasibility_demo.py`, matrice fictive et positions connues, résultats sauvegardés avant comparaison à la réponse.
- [x] REG-06-E — Coordinateur : `examples/run_vote_feasibility.py`, quatre JSON scellés, sources publiées avant calcul réel, garde et résultats privés.
- [x] REG-06-F — Agent documentaire : `docs/AMBIGUITES-ET-FAISABILITE.md`, miroir EN, chapitre 112 des deux tutoriels et `docs/images/ambiguite-faisabilite.svg` ; coordinateur pour version et publication.

Phase A : reproduire les paires strictes REG-04 depuis les votes ; ne modifier ni votes, ni référence ou seuil.
Étudier deux graphes : tous votes positifs, puis arêtes qui atteignent simultanément un maximum de ligne et de colonne, égalités conservées pour diagnostic.
Calculer le cardinal maximal injectif, un témoin et une couverture de sommets de même taille ; vérifier chaque arête couverte.
Retirer chaque arête du témoin pour savoir si elle est essentielle dans tous les appariements maximaux ; conserver un autre témoin si elle ne l’est pas.
Une unicité de graphe n’est pas une identité stellaire. Les témoins de preuve ne remplacent aucune paire admise par la règle stricte.
Conserver la borne marginale avant plafond REG-05 : elle n’est pas une garantie de paires, de répartition ou de modèle.

Phase B, profil distinct : seulement si le graphe de maxima autorise au moins30 paires, davantage que la règle stricte, et au moins10 arêtes essentielles.
Réserver dix arêtes essentielles par la règle spatiale REG-03 avant tout ajustement ; exiger six cellules et quatre quadrants.
Énumérer les appariements maximaux injectifs, au plus1000 affectations ; si l’énumération est incomplète, arrêter sans sélection.
Les contrôles doivent être identiques dans toutes les hypothèses. Ils ne produisent aucun score de choix ou de réglage.
Pour chaque affectation, ajuster seulement les paires d’apprentissage et exiger au moins20 associations dans le rayon natif3 pixels.
Choisir uniquement le minimum unique de somme des carrés des résidus d’apprentissage, sans retirer de point.
Considérer les scores flottants égaux avec rtol=atol=1e-12, tolérance comptable, jamais un nouveau seuil d’admission astronomique.
Après gel du choix, évaluer une seule fois les contrôles avec `fit_controlled` inchangé ; ne pas essayer un autre choix après refus.
Conserver20 apprentissages,10 contrôles, médiane≤0,75 pixel, p95≤1,5 pixel, six cellules, quatre quadrants et rayon3.
Les candidats restent les mêmes centres mesurés et les mêmes arêtes de maxima ; aucune position prédite ne fabrique une paire.
Préserver la limite80 centres, le plafond1000 triangles de REG-04 et tous ses résultats ; aucun nouveau vote de triangles.
Les contrôles participent à l’attribution géométrique antérieure, pas au fit ou choix de l’hypothèse ; aucune validation d’identité indépendante ou sans biais.
Tester d’abord des matrices et positions fictives contrôlées : solution vraie/fausse, contrôles perturbés sans effet sur le choix, égalités et troncature refusées.
Entrées : REG-02 `local/reg02-control/real-v2/catalogues/report.json`, REG-04 `local/reg04-control/real/comparison/report.json`, REG-05 `local/reg05-control/real/trace/trace.json` et `local/reg05-control/sealed-inputs.json` pour provenance.
Empreintes avant/après, limite4Mio par JSON, sorties neuves privées sans liens ; durée≤600s, mémoire<4Gio, RAM libre>1Gio, disque libre>3Gio sous garde.
Aucun recalage de pixels, nouveau détecteur, recherche de trajet, catalogue externe ou traitement COM-01 ; données déjà vues, résultat exploratoire.
Version `0.17.0-alpha.47` / `0.17.0a47`, sans tag/release ; guide FR/EN, revue, PR et synchronisation locale.

## REG-06 : résultat et prochaine porte

**Certificats livrés ; aucun ajustement réel supplémentaire autorisé par les conditions du profil.**
La capacité injective exacte des graphes positifs conservés atteint déjà le nombre de paires strictes retenues.
Pour les comparaisons refusées examinées, cette capacité reste sous 20+10 ; résoudre autrement les égalités seules ne suffit pas.
L’essai conditionnel réel ne se déclenche pas ; les anciens modèles, refus et votes restent intacts.
Les graphes et témoins sont des preuves numériques, pas des identités stellaires vérifiées. COM-01 reste non exécuté.

**REG-07 autorisé puis livré ci-dessus :** capacité injective exacte avant plafond ; les refus examinés restent insuffisants.
REG-05 ne fournit qu’une borne marginale avant plafond ; elle ne garantit pas l’existence d’un appariement de cette taille.
Ne pas changer seuils, plafonds ou référence pour ce diagnostic. Ne proposer un autre essai qu’après cette preuve et un contrat distinct.
Si la capacité reste insuffisante, clore cette piste et préparer des données adaptées plutôt que forcer des paires.

## REG-05 — tracer le soutien avant et après plafond, 1er janvier 2027

Mandat : JSON locaux conservés seulement, sans FITS, USB ou réseau d’analyse. Guide Google Drive relu.
Objectif : distinguer le manque de compatibilité du soutien perdu lors du plafond, sans nouvel appariement ou modèle.
Livrables : trace par centre source et référence, votes REG-04 exactement reproduits, synthèse des causes algorithmiques et limites.
Critère de fin : trace fictive vérifiée puis votes, nombres de candidats et sélection REG-04 reproduits exactement ; ou arrêt explicite en cas d’écart.
Responsable : coordinateur ; agent documentaire sur les cinq supports attribués.

- [x] REG-05-A — Publier le plan et vérifier le commit distant avant code.
- [x] REG-05-B — Coordinateur : `src/gar/triangle_budget_trace.py`, compteurs de soutien sans nouvelle décision d’appariement ou ajustement.
- [x] REG-05-C — Coordinateur : `tests/test_triangle_budget_trace.py`, filtres, compatibilité, orientation, soutien perdu au plafond et absence de nouveau fit.
- [x] REG-05-D — Coordinateur : `examples/triangle_budget_trace_demo.py`, nouvelle géométrie fictive et traces reproductibles.
- [x] REG-05-E — Coordinateur : `examples/run_triangle_budget_trace.py`, trois JSON scellés, sources publiées avant calcul réel, garde et rapports privés.
- [x] REG-05-F — Agent documentaire : `docs/TRACER-BUDGET-TRIANGLES.md`, miroir EN, chapitre 111 des deux tutoriels et `docs/images/tracer-budget-triangles.svg` ; coordinateur pour version et publication.

Conserver exactement les80 premiers centres, filtres historiques `triangles`, écart des trois longueurs≤2 pixels et orientation identique.
Conserver le même tri écart/indices et les1000 correspondances de triangles retenues au total ; mémoire bornée par la même sélection en flux.
Compter par centre : triangles bruts possibles, triangles après filtres, voisins compatibles en longueur, voisins de même orientation et soutien retenu.
Le soutien avant plafond compte toutes les correspondances compatibles de bonne orientation ; le soutien après plafond correspond aux sommes de votes conservés.
Attribuer une cause descriptive : hors plafond de centres, pas de triangle brut, triangles tous filtrés, longueurs incompatibles, orientation incompatible, tout soutien perdu au plafond ou soutien retenu.
Conserver aussi les pertes partielles et la classe des votes sauvegardés. Ces catégories décrivent le calcul, pas la présence ou l’identité d’une étoile.
Recalculer la matrice retenue et exiger égalité exacte avec REG-04, ainsi que compatible_edges_seen,triangles_used,cap_hit ; aucun résultat approché accepté.
Ne pas tracer de nouvelle comparaison là où REG-04 n’a pas de matrice ; référence et refus d’effectif restent séparés des zéros.
Garder la référence REG-04, les paires, partitions, modèles, scores, plafond et seuils. Aucun nouveau choix de candidat ou réajustement.
Ne pas utiliser les matrices de transformation pour fabriquer des positions ou des correspondances manquantes.
Entrées limitées : `local/reg02-control/real-v2/catalogues/report.json`, `local/reg04-control/real/comparison/report.json` et `local/reg04-control/sealed-inputs.json` pour leur provenance.
Sceller empreintes avant lecture, vérifier les liens de provenance puis empreintes après ; limite4Mio par JSON, sorties neuves sous `local/` et refus des liens.
Tester d’abord sur une nouvelle géométrie fictive et des compteurs contrôlés, y compris une perte complète au plafond1000 sans modifier ce plafond.
Publier les sources avant calcul réel ; durée≤600s, mémoire<4Gio, RAM libre>1Gio, disque libre>3Gio sous garde externe.
Les données réelles déjà vues restent exploratoires. Aucun pixel, nouveau centre, appariement, fit, trajectoire ou traitement COM-01.
Les identités et causes physiques restent inconnues ; détails et traces réels privés, illustrations publiques fictives.
Version `0.17.0-alpha.46` / `0.17.0a46`, sans tag/release ; guide FR/EN, revue, PR et synchronisation locale.

## REG-05 : résultat et prochaine porte

**Trace exacte livrée, sans nouveau modèle.**
Le plafond supprime tout soutien pour certains centres ; d’autres n’ont aucun candidat compatible de bonne orientation avant plafond.
Ces catégories décrivent le calcul, sans identifier les centres ni démontrer une cause physique.
Pour plusieurs comparaisons, les centres soutenus avant plafond ne permettent même pas la borne nécessaire 20+10.
Répartir autrement le seul budget ne suffirait donc pas à résoudre tous les refus dans les règles actuelles.
Un soutien non nul ne prouve aucune paire correcte. Les anciens modèles et résultats restent inchangés ; COM-01 non exécuté.

**REG-06 autorisé puis livré ci-dessus :** examiner l’ambiguïté restante et la faisabilité des paires sur les votes conservés.
Établir les bornes et les contraintes d’unicité avant tout nouvel essai ; ne pas forcer des paires pour atteindre un effectif.
Conserver plafond, seuils, référence et données historiques. Toute méthode distincte exige son contrat et un témoin réservé avant résultat réel.
Si les preuves restent insuffisantes, garder le refus au lieu de déclarer le recalage qualifié.

## REG-04 — votes manquants et triangles compatibles, 1er janvier 2027

Mandat : JSON locaux REG-02 et REG-03 seulement, sans FITS, USB ou réseau d’analyse. Guide Google Drive relu.
Objectif : expliquer les paires manquantes puis comparer une règle distincte de vote, sans forcer des identités.
Livrables : audit des votes sauvegardés, variante fixée avant calcul, comparaison complète par pose, modèle conditionnel ou refus documenté.
Critère de fin : rejouer exactement les décisions de votes REG-03, vérifier le témoin fictif réservé, puis conserver tous les résultats réels.
Une amélioration n’est pas exigée pour déclarer l’essai terminé ; les régressions et incertitudes sont conservées.
Responsable : coordinateur ; agent documentaire sur les supports attribués ci-dessous.

- [x] REG-04-A — Publier le plan et vérifier le commit distant avant code.
- [x] REG-04-B — Coordinateur : `src/gar/catalogue_pairing_all.py`, audit des maxima sauvegardés et profil distinct de triangles compatibles.
- [x] REG-04-C — Coordinateur : `tests/test_catalogue_pairing_all.py`, ambiguïtés, orientation, plafond déterministe, nouveau témoin fictif et refus.
- [x] REG-04-D — Coordinateur : `examples/catalogue_pairing_all_demo.py`, prédictions avant comparaison aux identités fictives connues.
- [x] REG-04-E — Coordinateur : `examples/run_catalogue_pairing_all.py`, deux JSON scellés, sources publiées avant calcul réel, garde de ressources et nouveaux résultats privés.
- [x] REG-04-F — Agent documentaire : `docs/VOTES-TRIANGLES-COMPATIBLES.md`, miroir EN, chapitre 110 des deux tutoriels et `docs/images/votes-triangles-compatibles.svg` ; coordinateur pour version et publication.

Audit : reproduire les maxima mutuels uniques à partir des matrices sauvegardées, sans réajustement des anciens modèles.
Classer chaque centre considéré : aucun vote, maximum de ligne ex æquo, maximum de colonne ex æquo, non-réciprocité ou paire retenue.
Une absence de matrice reste séparée d’un vote nul ; distinguer référence, effectif insuffisant et centres hors plafond80.
Variante : fonctions historiques `triangles`, tous voisins dont l’écart euclidien des trois longueurs≤2 pixels et l’orientation correspond.
Conserver au plus1000 correspondances de triangles au total, triées par écart puis indices source/référence ; ne pas augmenter ce plafond.
Limiter la mémoire par une sélection des1000 meilleurs candidats au fil du calcul, sans liste cartésienne complète.
Garder les80 premiers centres, les mêmes maxima mutuels uniques et le refus des égalités. Aucun autre filtre ou seuil n’est changé.
Garder la référence choisie dans REG-03 et les mêmes centres mesurés. Aucun choix de référence selon le succès.
Nouvelle partition par les mêmes dix contrôles spatiaux avant un seul ajustement, sans sélection selon les résidus.
Conserver20 calculs,10 contrôles, médiane≤0,75 pixel, p95≤1,5 pixel, six cellules, quatre quadrants et rayon3 pixels.
Les groupes peuvent différer parce que les paires proposées diffèrent ; préserver séparément toutes les partitions et matrices REG-03.
Les positions de contrôle participent à l’attribution géométrique, pas au fit ; aucune identité indépendante ou estimation sans biais n’est démontrée.
Tester d’abord une nouvelle géométrie fictive irrégulière, avec distracteurs et vérités non transmises à l’apparieur.
Comparer les catalogues réels seulement après succès des tests ; ces images déjà vues ne constituent pas une validation réservée.
Entrées : `local/reg02-control/real-v2/catalogues/report.json` et `local/reg03-control/real/pairing/report.json`, empreintes avant/après et limites4Mio par JSON.
Sceller entrées et sources avant calcul. Aucun nouveau centre, pixel, trajet ou traitement COM-01 ; détails et matrices réels privés.
Garde : durée≤600s, mémoire<4Gio, RAM libre>1Gio, disque libre>3Gio ; sorties neuves sous `local/`, aucun lien.
Version `0.17.0-alpha.45` / `0.17.0a45`, sans tag/release ; guide FR/EN, revue, publication par PR et synchronisation locale.

## REG-04 : résultat et prochaine porte

**Audit livré ; variante sans gain de paires ou de modèle sur l’essai fixé.**
Les décisions REG-03 sont reproduites exactement. Le modèle conditionnel, les refus et les partitions restent inchangés.
L’absence de vote retenu domine les manques ; elle ne prouve ni absence d’étoile ni cause unique.
Le budget de candidats est atteint dans les comparaisons testées ; les votes peuvent changer sans modifier les paires retenues.
Aucune méthode n’a été réglée après résultat. COM-01 reste non exécuté, sans FITS ou USB.

**REG-05 autorisé puis livré ci-dessus :** tracer le soutien des centres avant et après le plafond de candidats, sans nouveau modèle.
Distinguer géométrie incompatible, filtrage des triangles et soutien perdu lors de la sélection des candidats.
Préserver seuils, plafond et résultats REG-03/04. Toute éventuelle autre répartition du budget exige son contrat avant essai.
Ne pas combler une paire en lui donnant la position prédite par le modèle.

## REG-03 — référence et paires mesurées, 1er janvier 2027

Mandat : catalogues REG-02 locaux uniquement, sans FITS, USB ou catalogue externe ; seuils historiques inchangés. Guide Drive relu.
Objectif : établir des correspondances géométriques explicites, puis tester un modèle séparant calcul et contrôle.
Livrables : référence choisie sans recherche de meilleur résultat, liste des paires tentatives et ambiguïtés, modèle contrôlé ou arrêt expliqué.
Critère de fin : résultat reproductible avec six portes conservées et limites explicites ; une paire géométrique reste conditionnelle.
Responsable : coordinateur ; agent documentaire sur les cinq supports attribués.

- [x] REG-03-A — Publier ce plan et vérifier son commit distant avant code.
- [x] REG-03-B — Coordinateur : `src/gar/catalogue_pairing.py`, appariement par invariants de triangles et nouvelle partition fixe de dix contrôles.
- [x] REG-03-C — Coordinateur : `tests/test_catalogue_pairing.py`, récupération fictive réservée, distracteurs, ambiguïtés, groupes disjoints et refus.
- [x] REG-03-D — Coordinateur : `examples/catalogue_pairing_demo.py`, exemple fictif reproductible et paires connues pour vérification après calcul.
- [x] REG-03-E — Coordinateur : `examples/run_catalogue_pairing.py`, lecture JSON bornée des huit catalogues REG-02 scellés ; résultats réels privés sous garde.
- [x] REG-03-F — Agent documentaire : `docs/APPARIER-CATALOGUES.md`, miroir EN, chapitre 109 des deux tutoriels et `docs/images/apparier-catalogues.svg` ; coordinateur pour version et publication.

Contrat avant calcul : sélectionner la référence avec le plus de centres mesurés, parmi les catalogues permettant dix contrôles répartis et vingt calculs.
Départager par ordre d’époque, sans comparer les succès d’appariement. Aucune référence de secours après échec.
Nouvelle règle distincte : réserver exactement dix paires par répartition cellules3×3/quadrants après attribution géométrique, avant ajustement.
Ne pas remplacer la partition au quart de REG-02. Ne retirer aucun témoin après examen des résidus.
Attribuer les paires par votes de triangles : fonctions historiques `triangles`, distances de côtés≤2 pixels, même orientation, maximum1000 triangles compatibles.
Utiliser au plus les80 premiers centres, ordre de flux déjà enregistré. Trier par distance puis indices, sans réglage sur les images réelles.
Pour chaque centre source/référence, garder seulement un maximum de votes mutuel et unique ; les égalités restent ambiguës et exclues.
Les votes utilisent des positions mesurées, jamais des positions fabriquées par un modèle. Aucun ajustement ou résidu ne choisit les paires ou témoins.
Le groupe de calcul seul produit une rotation/translation via `fit_controlled` ; contrôle ensuite, sans nouvelle variante ou réessai.
Conserver20 calculs,10 contrôles, médiane≤0,75 pixel, p95≤1,5 pixel, six cellules, quatre quadrants et rayon d’association3 pixels.
Les correspondances sont géométriques et conditionnelles ; les positions des témoins participent à leur attribution, pas au modèle.
Ne pas annoncer une vérité stellaire indépendante, une validation absolue ou une estimation sans biais de sélection.
Une identité de référence reste séparée d’un modèle contrôlé. Toute métrique absente reste inconnue.
Lire seulement `local/reg02-control/real-v2/catalogues/report.json`, empreinte avant/après ; sceller ses catalogues avant association.
Mémoire<4Gio, RAM libre>1Gio, disque libre>3Gio et durée≤600s ; garde externe, sorties neuves privées et refus des liens.
Aucun nouveau détecteur, changement de seuil, parcours d’archives, recalage de pixels, trajet ou traitement COM-01.
Tester d’abord sur un nouveau cas fictif sans symétrie régulière, avec vrais identifiants cachés à l’apparieur ; comparer après prédictions sauvegardées.
Les catalogues réels sont déjà vus : résultat exploratoire, jamais validation réservée. Publier les sources avant calcul réel.
Version `0.17.0-alpha.44` / `0.17.0a44`, sans tag/release ; guide FR/EN, revue, PR et synchronisation locale.

## REG-03 : résultat et prochaine porte

**Appariement livré ; un modèle conditionnel satisfait les six portes, ensemble encore insuffisant.**
Les identités géométriques et les groupes sont enregistrés avant ajustement ; aucun témoin ne règle le modèle.
Les positions de contrôle ont participé à l’attribution des paires ; l’indépendance des identités n’est pas démontrée.
Les autres comparaisons restent refusées. Aucun nouveau FITS, recalage de pixels ou traitement COM-01.

**REG-04 autorisé puis livré ci-dessus :** examiner les correspondances manquantes et ambiguës depuis les catalogues et votes conservés.
Préparer un essai distinct seulement si des positions réellement mesurées peuvent fournir assez de paires, avec les mêmes seuils.
Fixer toute nouvelle règle avant l’essai et la vérifier sur un nouveau témoin fictif réservé ; ne pas forcer les paires.
Conserver le choix de référence et les résultats REG-03. Une compatibilité géométrique ne confirme aucune identité physique.

## REG-02 — sélection stellaire locale distincte, 1er janvier 2027

Mandat : copies locales seulement, sans USB ; seuils et moteurs historiques inchangés. Guide Google Drive relu.
Objectif : mesurer davantage d’étoiles admissibles lorsque le fond du ciel varie, avec une méthode séparée fixée avant pixels réels.
Livrables : catalogues de centres mesurés, comparaison historique, partition spatiale prédéfinie, tests fictifs et tutoriel illustré FR/EN.
Critère de fin : positions reproductibles et porte d’effectif/répartition explicite, ou refus documenté. L’éligibilité ne prouve aucune paire réelle.
Responsable : coordinateur ; agent documentaire pour les cinq supports attribués ci-dessous.

- [x] REG-02-A — Publier ce plan et vérifier le commit distant avant code.
- [x] REG-02-B — Coordinateur : `src/gar/local_star_selection.py`, profil distinct de fond local et normalisation du bruit ; aucune modification historique.
- [x] REG-02-C — Coordinateur : `tests/test_local_star_selection.py`, étoiles fictives connues, gradient, masques, saturation, faible effectif et reproductibilité.
- [x] REG-02-D — Coordinateur : `examples/local_star_selection_demo.py`, atelier fictif reproductible ; tester avant images réelles.
- [x] REG-02-E — Coordinateur : `examples/run_local_star_selection.py` ; manifeste privé des huit chemins S36 uniquement, empreintes avant/après, budgets, catalogues privés et bilan par pose.
- [x] REG-02-F — Agent documentaire : `docs/SELECTION-ETOILES-LOCALES.md`, miroir EN, chapitre 108 des deux tutoriels et `docs/images/selection-etoiles-locales.svg` ; coordinateur pour version et publication.

Contrat fixé : moyenne de blocs2×2, pixels non finis ou≥65000 masqués, détection DAO FWHM2, séparation4 cases réduites, seuil5.
Le profil historique reste exécuté comme comparaison, sans réglage. Le nouveau profil soustrait un fond Background2D puis divise par son bruit local.
Mailles64×64 cases réduites, filtre médian3×3, sigma-clipping3, cinq passes, estimateur médian, exclusion des mailles à plus de10% masquées.
Toute estimation locale non finie ou de bruit non positif reste masquée ; aucune réparation selon le résultat.
Garder marge native10, isolement8 et mêmes filtres DAO par défaut ; conversion des centres natifs2×centre+0,5.
Le facteur 5 ne garantit pas une sensibilité identique : la statistique du bruit change. Ne pas confondre un centre détecté avec une étoile identifiée.
Partition : trier par flux normalisé puis réserver un quart, au moins un centre, par parcours déterministe des cellules3×3 et des quatre quadrants.
Les contrôles sont choisis avant tout modèle, indépendamment sur chaque image ; identifiants locaux distincts, pas d’identité commune inventée.
Porte nécessaire : au moins20 apprentissages,10 contrôles, six cellules et quatre quadrants de contrôle. Conserver les six critères historiques pour tout futur recalage.
Aucun appariement, ajustement réel, catalogue externe, seuil abaissé, injection réelle, trajet, récupération de comète ou qualification UTC/astrométrique.
Réutiliser les huit chemins et SHA de `local/s2d36-control/real-comet-plan.json` ; sceller un manifeste avant pixels, sans champ de cible transmis au détecteur.
Au plus un plan natif en mémoire ; durée totale≤600s, mémoire processus<4Gio, RAM libre>1Gio, disque libre>3Gio, provision512Mio.
Refuser les liens, les chemins hors `local/`, les sorties existantes ou les empreintes incohérentes. Aucun parcours d’archives ou support externe.
Publier les sources avant l’essai réel. Nouveaux détails, coordonnées de pixels et médias réels restent privés ; illustrations publiques fictives.
Version visée `0.17.0-alpha.43` / `0.17.0a43`, sans tag/release. Réviser et publier par PR, puis synchroniser les copies.

## REG-02 : résultat et prochaine porte

**Catalogues locaux livrés ; appariement et recalage non qualifiés.**
Le profil local augmente les effectifs retenus sur l’essai fixé, avec entrées intactes et gardes de ressources satisfaites.
La référence ne remplit pas la porte nécessaire ; conserver COM-01 bloqué.
Les centres mesurés ne sont pas des identités stellaires communes confirmées.

**REG-03 autorisé puis livré ci-dessus :** définir un contrat d’appariement et de référence à partir des catalogues enregistrés.
Évaluer d’abord la capacité d’une référence et des groupes d’apprentissage/contrôle disjoints, en conservant les minima 20+10.
Ne pas modifier la partition REG-02 après son résultat. Toute autre règle aura un contrat distinct et une validation réservée.
Un résultat sur des images déjà vues reste exploratoire. Aucun succès de récupération naturelle n’est établi ici.

## REG-01 — contrat de recalage contrôlé, 1er janvier 2027

Date rectifiée : le titre du plan initial indiquait le 30 décembre par erreur ; le commit reste inchangé.
Mandat autorisé : copies locales uniquement, sans USB ; moteurs et seuils historiques inchangés.
Guide de projet Google Drive relu : objectif, livrable, acceptation, étapes, attribution et limites.
Objectif : empêcher qu’un recalage sans témoins suffisants soit présenté comme utilisable.
Livrables : module distinct, tests fictifs, exemple reproductible, bilan JSON privé des sept modèles S36 et tutoriel illustré FR/EN.
Critère de fin : modèle contrôlé selon les six critères existants, ou arrêt explicite avant ajustement si une condition nécessaire échoue.
Une condition nécessaire réussie ne suffit jamais à qualifier un modèle.

- [x] REG-01-A — Coordinateur : publier ce plan et vérifier son commit distant avant code.
- [x] REG-01-B — Coordinateur : `src/gar/controlled_registration.py`, contrat de paires fournies indépendamment ; identifiants source et référence uniques, groupes disjoints.
- [x] REG-01-C — Coordinateur : `tests/test_controlled_registration.py`, cas fictifs de récupération, témoins perturbés, effectifs, géométrie, données invalides et absence de fuite.
- [x] REG-01-D — Coordinateur : `examples/controlled_registration_demo.py`, exemple fictif déterministe ; nouveaux rapports uniquement dans un dossier neuf.
- [x] REG-01-E — Coordinateur : évaluer les effectifs depuis les indices des sept modèles JSON S36 conservés, sans FITS, nouveau catalogue ou nouvelle détection.
- [x] REG-01-F — Agent documentaire dédié : guide FR/EN `docs/RECALAGE-CONTROLE.md`, chapitre 107 et schéma fictif ; coordinateur pour version, README, CHANGELOG et publication.

Contrat fixé avant code : ajustement rigide rotation/translation depuis les seules paires d’apprentissage déclarées avant calcul.
Les témoins ne choisissent ni modèle, ni variante, ni paramètres. Aucun rejet de témoin après résultat.
Conserver `CRITERIA` : 20 associations d’apprentissage, 10 contrôles, médiane ≤0,75 pixel, p95 ≤1,5 pixel, six cases et quatre quadrants.
Conserver tous les détecteurs, seuils de luminosité, masques, moteurs et données historiques.
Le nouveau module n’est ni un détecteur, un apparieur automatique, ni une commande `gar` ; les paires fournies restent une hypothèse à vérifier.
Avant ajustement, exiger des paires uniques, finies, dans les deux images, non colinéaires et des témoins spatialement répartis.
Une source de paires issue du modèle évalué ne constitue pas une vérité indépendante.
Lecture réelle limitée à `local/s2d36-control/comet-real/trial.json`, avec empreinte avant/après ; aucune nouvelle lecture FITS nécessaire.
Le nombre d’indices détectés borne le nombre de correspondances possibles : moins de 30 étoiles exclut toute partition 20+10.
Le rapport sépare borne nécessaire, modèle mesuré et qualification ; identité de référence et métriques manquantes restent distinctes.
Ne pas reconstruire les positions depuis le modèle pour fabriquer des témoins. COM-01 et la fouille ne sont pas lancés.
Version visée `0.17.0-alpha.42` / `0.17.0a42` ; pas de tag ou release. Revue, publication par PR et synchronisation locale.

## REG-01 : résultat et condition de reprise

**État : composant livré ; contrôle réel bloqué avant ajustement.**
Le contrôle d’effectif depuis les JSON S36 exclut toute partition satisfaisant les deux minima inchangés.
Le nouveau composant ne peut pas créer les étoiles manquantes. COM-01 reste fermé.
Une transformation fictive réussie ne qualifie aucune image réelle.

**REG-02 autorisé puis livré ci-dessus :** préparer une sélection stellaire indépendante avec des étoiles effectivement mesurées, avant un nouveau contrat de recalage.
Vérifier la possibilité d’obtenir assez de paires réparties, en gardant les seuils et moteurs historiques intacts.
Aucun modèle ne doit fabriquer les positions attendues de ses propres témoins.
Si les images ne fournissent pas ces preuves, conserver leur état inexploitable pour ce contrat précis.

## 1. Lire cette feuille

Une **pose** est une image prise pendant une exposition.
Le **recalage** place les étoiles des différentes poses aux mêmes endroits.
Un **témoin de contrôle** est une étoile réservée pour vérifier ce placement, sans construire le modèle.

- Une case cochée signifie que le livrable indiqué existe, dans sa portée documentée.
- Une case ouverte conserve une tâche partielle, bloquée ou à faire.
- Le niveau de preuve distingue code construit, essai fictif, essai réel et qualification scientifique.
- Un essai terminé peut conserver un refus. Une candidature ne prouve aucune découverte.

La révision des 69 anciennes cases ouvertes donne **30 tâches réalisées, 8 remplacées et 31 encore ouvertes**.
Les 428 coches déjà présentes sont conservées, sans prétendre avoir rejoué leurs essais.
Ces tâches ont des tailles différentes : leur nombre ne mesure aucun pourcentage global d’avancement.

| Pour trouver… | Ouvrir… |
|---|---|
| La justification de chaque statut révisé | [Registre des 69 décisions](docs/roadmap/TASK-REVIEW.md) |
| Les anciens plans et bilans datés | [Historique complet](ROADMAP-HISTORY.md) |
| Une explication accompagnée et illustrée | [Lire la feuille de route](docs/REVISION-ROADMAP.md) |
| Les opérations de chaque livraison | [Tutoriel historique, chapitre 106](docs/TUTORIEL.md#106-lire-la-feuille-de-route-et-choisir-la-suite) |
| Les règles de rédaction | [Documentation accessible](docs/REDACTION-ACCESSIBLE.md) |

Les prochains jalons suivent le guide de projet Google Drive : objectif, livrable, critère de fin, étapes, responsable et dépendances.
Le guide privé est consulté comme référence ; il n’est ni redistribué ni modifié.

## 2. Ce qui est livré et ce qui reste à démontrer

- [x] Inventaire local, provenance des fichiers et protections des originaux : composants et essais documentés.
- [x] Profils distincts pour points, sources diffuses et traînées : code et contrôles fictifs disponibles.
- [x] Galerie locale et reprise de traitement : composants disponibles, couverture complète de l’archive non démontrée.
- [x] Étude ciblée des séries 3 et 4 : trois correspondances satellitaires plausibles, sans identification confirmée.
- [x] Manuel CLI FR/EN depuis DITA : PDF2/FOP, HTML5, man et GNU Info produits ; contrôle PDF restant décrit plus bas.
- [x] S36 : diagnostic comptable clos et essai réel borné livré avec son résultat partiel.
- [ ] Qualifier le recalage nécessaire à la recherche ponctuelle et diffuse sur T1.
- [ ] Démontrer la récupération automatique de la comète réelle.
- [ ] Traiter une séance complète avec un état explicite pour chaque pose.
- [ ] Mesurer la couverture et les limites d’une fouille étendue.
- [ ] Qualifier datation, astrométrie, photométrie et exports selon leurs usages scientifiques.

**Blocage actuel.** Dans l’essai réel S36, le contrôle du recalage empêche les recherches ponctuelle et diffuse.
Leur état est « indisponible » : il ne signifie pas que les images ne contiennent aucun mobile.
La récupération naturelle de la comète reste non démontrée ; aucun nouveau candidat confirmé n’est annoncé.
Le diagnostic des anciennes incertitudes ne sera pas rouvert comme prochaine étape par défaut.

Preuves et limites : [bilan S36](docs/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md), [journal des correspondances](JOURNAL-CANDIDATS.md), [registre de révision](docs/roadmap/TASK-REVIEW.md).

## 3. Prochains jalons scientifiques proposés

**État : REG-01 à REG-17 livrés avec leurs limites ; les autres jalons restent proposés, non exécutés.** REG-01 possède son mandat ci-dessus ; les autres calculs nécessitent leur propre plan.
Chaque mission commencera par un plan détaillé, committé et publié avant code, avec paramètres et critères fixés avant l’essai.
Aucune nouvelle commande n’est annoncée ici : les commandes exactes seront définies dans ces contrats.
Le travail utilisera les copies locales ; aucun accès USB n’est prévu.

### REG-01 — Contrôler le recalage d’un champ peu étoilé

- **Objectif :** vérifier le placement des poses malgré le faible nombre d’étoiles utilisables.
- **Livrable :** contrat distinct, transformations, témoins indépendants, erreurs mesurées et raisons de refus.
- **Critère de fin :** contrôles réservés suffisants selon une règle fixée avant l’essai, ou arrêt documenté.
- **Étapes :** examiner les preuves conservées ; définir les contrôles ; vérifier un cas fictif ; réaliser seulement l’essai autorisé.
- **Responsable :** coordinateur ; attributions d’agents à fixer dans le prochain plan.
- **État :** fonction et essai fictif livrés ; effectifs réels insuffisants, COM-01 bloqué.
- **Dépendances :** S36 clos. Les critères historiques restent intacts ; aucun contrôle absent ne devient une réussite.

### COM-01 — Retrouver la comète sans guider la recherche

- **Objectif :** montrer qu’une recherche automatique retrouve un objet naturel réellement présent.
- **Livrable :** propositions enregistrées avant comparaison, fiche visuelle et bilan de récupération ou d’échec.
- **Critère de fin :** comparer aux références indépendantes prévues, avec ambiguïtés et limites explicites.
- **Étapes :** vérifier le recalage ; figer le profil ; rechercher ; conserver les propositions ; comparer ensuite à la comète.
- **Responsable :** coordinateur scientifique et revue interne séparée, si attribuée.
- **Dépendances :** REG-01 accepté. Un objet visible dans un GIF ne suffit pas à qualifier sa récupération.

### SESSION-01 — Traiter la séance sélectionnée au complet

- **Objectif :** passer d’un groupe limité à toutes les poses admissibles d’une séance.
- **Livrable :** registre par pose et par profil, progression sauvegardée, galerie et bilan de couverture.
- **Critère de fin :** chaque pose a un état et une raison ; la reprise conserve les résultats vérifiables.
- **Étapes :** sceller le manifeste ; vérifier les ressources ; traiter par fenêtres ; contrôler les doublons ; résumer les limites.
- **Responsable :** coordinateur ; moteur, pipeline et galerie selon un nouveau plan d’attribution.
- **Dépendances :** REG-01 et COM-01 avec leurs critères de passage satisfaits.

### SURVEY-01 — Étendre la fouille à des lots représentatifs

- **Objectif :** parcourir progressivement l’archive en mesurant ce que la recherche couvre ou manque.
- **Livrable :** lots définis avant traitement, registre global, limites de sensibilité et fiches des passages suspects.
- **Critère de fin :** couverture chiffrée, fichiers exclus expliqués et reprise vérifiée, avant toute généralisation.
- **Étapes :** choisir les lots ; fixer les budgets ; traiter ; vérifier les récupérations ; mesurer les absences et faux positifs.
- **Responsable :** coordinateur, avec attributions distinctes publiées avant code.
- **Dépendances :** SESSION-01. L’addition d’images suivant un déplacement reste un essai séparé à évaluer.

### ID-01 — Examiner les identités possibles

- **Objectif :** comparer les passages conservés aux objets connus, selon la qualité des mesures.
- **Livrable :** dossier par candidat, provenance des références et statut expliqué : plausible, non identifié ou confirmé selon preuves.
- **Critère de fin :** comparaison reproductible avec incertitudes, datation et géométrie adaptées ; conserver les alternatives.
- **Étapes :** contrôler temps et positions ; choisir les références ; comparer mouvements ; examiner les explications concurrentes.
- **Responsable :** coordinateur ; chaque requête reste limitée aux autorisations applicables.
- **Dépendances :** candidats issus des essais précédents. L’examen peut commencer avant la fin de toute l’archive.

### PHOTO-01 — Construire la branche photométrie et variables

- **Objectif :** mesurer les variations de luminosité avec des étoiles de comparaison et de contrôle.
- **Livrable :** protocole séparé, courbe de lumière, incertitudes et essais sur références adaptées.
- **Critère de fin :** fidélité mesurée sur témoins et objet connu, dans des conditions et unités documentées.
- **Étapes :** qualifier les images et le temps ; choisir les témoins ; mesurer ; vérifier ; distinguer variation et artefact.
- **Responsable :** coordinateur ; conception et revue à attribuer lors d’une mission dédiée.
- **Dépendances :** qualification instrumentale, temporelle et du placement ; aucune dépendance imposée à ID-01.

### EXPORT-01 — Préparer les formats scientifiques applicables

- **Objectif :** produire des observations réutilisables, avec provenance et qualité adaptées au destinataire.
- **Livrable :** exports MPC ADES, AAVSO WebObs ou ALCDEF selon le type d’observation, avec exemples vérifiés.
- **Critère de fin :** validation de format et contrôles scientifiques pertinents ; aucune soumission automatique implicite.
- **Étapes :** vérifier les exigences ; définir les champs ; générer un exemple ; valider ; documenter les limites.
- **Responsable :** coordinateur et revue du contrat d’export.
- **Dépendances :** astrométrie et temps qualifiés pour ADES ; PHOTO-01 et domaine applicable pour WebObs ou ALCDEF.

![Schéma proposé : recalage, comète, séance, fouille et identification ; photométrie dans une branche distincte.](docs/images/roadmap-prochaines-etapes.svg)

Le schéma représente un plan, sans nouveau résultat. Chaque flèche indique une condition à vérifier, sauf les examens qui peuvent progresser ensemble.
Les exports photométriques dépendent de leur propre qualification ; ils n’attendent pas une identité de satellite.

## 4. Travail documentaire et technique restant

La science garde la priorité. La documentation FR/EN accompagne chaque livraison ; les reprises générales restent planifiées séparément.

- [ ] **MAN4-07 :** observer le clic dans un lien interne du PDF et consigner le lecteur utilisé.
- [ ] **BI-01 à BI-06 et BI-G1 :** poursuivre l’inventaire et la révision bilingue complète, sans confondre miroirs publiés et audit global.
- [ ] **RC-BI-02 à RC-BI-04 :** poursuivre les commentaires utiles FR/EN et vérifier la conservation du comportement.
- [ ] **FOLLOWUP-01 à FOLLOWUP-04 :** examiner les destinations, erreurs et bornes des anciens exemples fictifs.
- [ ] **Gouvernance et distribution :** inventorier les écarts au guide avant de proposer leur correction, sans inventer de canal ou de fichier existant.

Les tâches TR-01 à TR-14 restent détaillées dans le [registre](docs/roadmap/TASK-REVIEW.md) et l’historique.
Les anciens contrats bloqués restent visibles ; ils ne doivent pas imposer la répétition indéfinie d’un diagnostic clos.
La rédaction suit WCAG 2.2 AA et 3.1.5 AAA comme cibles, langage clair, Simple French et repères québécois.
L’anglais s’appuie sur ASD-STE100 ; le manuel conserve DITA 1.3, Diátaxis et le suivi ISO 26514 décrit dans les règles.
Aucune conformité globale, vérification formelle ISO ou réussite d’un essai débutant n’est annoncée.

## 5. Livraison documentaire R37

- [x] R37-01 — Consulter les guides et le cadrage disponibles sur Google Drive, sans les modifier.
- [x] R37-02 — Inventorier les cases ouvertes et leurs preuves avec des attributions séparées.
- [x] R37-03 — Réconcilier les 69 tâches ; distinguer réalisation, remplacement, blocage et travail restant.
- [x] R37-04 — Archiver les plans et conserver leurs textes, titres, ordre et liens avec corrections tracées.
- [x] R37-05 — Fournir le registre FR/EN, le guide, le chapitre 106 et le schéma décrit en texte.
- [x] R37-06 — Vérifier liens, anciennes ancres, parité et version ; publier après revue.

Le [plan R37 publié avant les modifications](ROADMAP-HISTORY.md#r37--réviser-la-feuille-de-route-selon-le-guide-de-projet) conserve le mandat détaillé.
Les preuves de contrôle restent locales. Une publication documentaire ne constitue pas un nouveau résultat astronomique.

## 6. Retrouver les liens des anciens plans

Les ancres historiques restent accessibles ci-dessous. Chaque entrée mène au passage conservé dans l’archive.

- <a id="r37--réviser-la-feuille-de-route-selon-le-guide-de-projet"></a>[R37 — réviser la feuille de route selon le guide de projet](ROADMAP-HISTORY.md#r37--réviser-la-feuille-de-route-selon-le-guide-de-projet)
- <a id="t1-s2d-36--clore-les-deux-refus-puis-essayer-la-comète-locale"></a>[T1-S2D-36 — clore les deux refus puis essayer la comète locale](ROADMAP-HISTORY.md#t1-s2d-36--clore-les-deux-refus-puis-essayer-la-comète-locale)
- <a id="a-clôture-arithmétique-sans-nouvel-ajustement"></a>[A. Clôture arithmétique, sans nouvel ajustement](ROADMAP-HISTORY.md#a-clôture-arithmétique-sans-nouvel-ajustement)
- <a id="b-essai-exploratoire-automatique-borné-sur-huit-copies-déjà-choisies"></a>[B. Essai exploratoire automatique borné, sur huit copies déjà choisies](ROADMAP-HISTORY.md#b-essai-exploratoire-automatique-borné-sur-huit-copies-déjà-choisies)
- <a id="attribution-et-fin"></a>[Attribution et fin](ROADMAP-HISTORY.md#attribution-et-fin)
- <a id="t1-s2d-35--lire-un-document-historique-à-la-fois"></a>[T1-S2D-35 — lire un document historique à la fois](ROADMAP-HISTORY.md#t1-s2d-35--lire-un-document-historique-à-la-fois)
- <a id="t1-s2d-34--distinguer-clé-de-mesure-et-identifiant-de-recette"></a>[T1-S2D-34 — distinguer clé de mesure et identifiant de recette](ROADMAP-HISTORY.md#t1-s2d-34--distinguer-clé-de-mesure-et-identifiant-de-recette)
- <a id="t1-s2d-33--compatibilité-des-deux-historiques-natifs"></a>[T1-S2D-33 — compatibilité des deux historiques natifs](ROADMAP-HISTORY.md#t1-s2d-33--compatibilité-des-deux-historiques-natifs)
- <a id="t1-s2d-32--retrouver-les-rapports-originaux-et-les-règles-historiques"></a>[T1-S2D-32 — retrouver les rapports originaux et les règles historiques](ROADMAP-HISTORY.md#t1-s2d-32--retrouver-les-rapports-originaux-et-les-règles-historiques)
- <a id="t1-s2d-31--auditer-les-preuves-des-conditions-dincertitude"></a>[T1-S2D-31 — auditer les preuves des conditions d’incertitude](ROADMAP-HISTORY.md#t1-s2d-31--auditer-les-preuves-des-conditions-dincertitude)
- <a id="t1-s2d-30--suivre-les-directions-et-les-paramètres-conservés"></a>[T1-S2D-30 — suivre les directions et les paramètres conservés](ROADMAP-HISTORY.md#t1-s2d-30--suivre-les-directions-et-les-paramètres-conservés)
- <a id="t1-s2d-29--compatibilité-des-indicateurs-numériques-natifs"></a>[T1-S2D-29 — compatibilité des indicateurs numériques natifs](ROADMAP-HISTORY.md#t1-s2d-29--compatibilité-des-indicateurs-numériques-natifs)
- <a id="t1-s2d-28--examiner-lasymétrie-des-coûts-enregistrés"></a>[T1-S2D-28 — examiner l’asymétrie des coûts enregistrés](ROADMAP-HISTORY.md#t1-s2d-28--examiner-lasymétrie-des-coûts-enregistrés)
- <a id="t1-s2d-27--essai-limité-sur-une-copie-seestar"></a>[T1-S2D-27 — essai limité sur une copie Seestar](ROADMAP-HISTORY.md#t1-s2d-27--essai-limité-sur-une-copie-seestar)
- <a id="t1-s2d-26--ajouter-une-fonction-distincte-pour-les-petits-déplacements"></a>[T1-S2D-26 — ajouter une fonction distincte pour les petits déplacements](ROADMAP-HISTORY.md#t1-s2d-26--ajouter-une-fonction-distincte-pour-les-petits-déplacements)
- <a id="t1-s2d-25--préparer-lexécuteur-sur-une-image-fictive"></a>[T1-S2D-25 — préparer l’exécuteur sur une image fictive](ROADMAP-HISTORY.md#t1-s2d-25--préparer-lexécuteur-sur-une-image-fictive)
- <a id="t1-s2d-24--préparer-un-essai-à-déplacements-plus-petits"></a>[T1-S2D-24 — préparer un essai à déplacements plus petits](ROADMAP-HISTORY.md#t1-s2d-24--préparer-un-essai-à-déplacements-plus-petits)
- <a id="t1-s2d-23--décrire-léchelle-des-déplacements-depuis-les-rapports"></a>[T1-S2D-23 — décrire l’échelle des déplacements depuis les rapports](ROADMAP-HISTORY.md#t1-s2d-23--décrire-léchelle-des-déplacements-depuis-les-rapports)
- <a id="t1-s2d-22--comparer-les-refus-à-un-témoin-historique-accepté"></a>[T1-S2D-22 — comparer les refus à un témoin historique accepté](ROADMAP-HISTORY.md#t1-s2d-22--comparer-les-refus-à-un-témoin-historique-accepté)
- <a id="t1-s2d-21--essai-h2-limité-aux-deux-primaires-réels-historiques"></a>[T1-S2D-21 — essai H2 limité aux deux primaires réels historiques](ROADMAP-HISTORY.md#t1-s2d-21--essai-h2-limité-aux-deux-primaires-réels-historiques)
- <a id="t1-s2d-20--cartographier-le-centre-fictif-avec-le-profil-rho-séparé"></a>[T1-S2D-20 — cartographier le centre fictif avec le profil rho séparé](ROADMAP-HISTORY.md#t1-s2d-20--cartographier-le-centre-fictif-avec-le-profil-rho-séparé)
- <a id="t1-s2d-19--changer-seulement-le-pas-de-rho-dans-un-essai-séparé"></a>[T1-S2D-19 — changer seulement le pas de rho dans un essai séparé](ROADMAP-HISTORY.md#t1-s2d-19--changer-seulement-le-pas-de-rho-dans-un-essai-séparé)
- <a id="t1-s2d-18--auditer-les-dérivées-aux-vingt-points-fixes-sans-trf"></a>[T1-S2D-18 — auditer les dérivées aux vingt points fixes, sans TRF](ROADMAP-HISTORY.md#t1-s2d-18--auditer-les-dérivées-aux-vingt-points-fixes-sans-trf)
- <a id="t1-s2d-17--tracer-vingt-arrêts-du-solveur-sans-changer-le-calcul"></a>[T1-S2D-17 — tracer vingt arrêts du solveur sans changer le calcul](ROADMAP-HISTORY.md#t1-s2d-17--tracer-vingt-arrêts-du-solveur-sans-changer-le-calcul)
- <a id="t1-s2d-16--profiler-linformation-du-centre-sur-quatre-bases-fictives"></a>[T1-S2D-16 — profiler l’information du centre sur quatre bases fictives](ROADMAP-HISTORY.md#t1-s2d-16--profiler-linformation-du-centre-sur-quatre-bases-fictives)
- <a id="t1-s2d-15--vérifier-h1-sur-deux-primaires-réels-préchoisis"></a>[T1-S2D-15 — vérifier H1 sur deux primaires réels préchoisis](ROADMAP-HISTORY.md#t1-s2d-15--vérifier-h1-sur-deux-primaires-réels-préchoisis)
- <a id="t1-s2d-14--comparer-les-départs-internes-sur-un-banc-fictif-indépendant"></a>[T1-S2D-14 — comparer les départs internes sur un banc fictif indépendant](ROADMAP-HISTORY.md#t1-s2d-14--comparer-les-départs-internes-sur-un-banc-fictif-indépendant)
- <a id="t1-s2d-13--examiner-les-branches-de-bruit-depuis-les-json-conservés"></a>[T1-S2D-13 — examiner les branches de bruit depuis les JSON conservés](ROADMAP-HISTORY.md#t1-s2d-13--examiner-les-branches-de-bruit-depuis-les-json-conservés)
- <a id="t1-s2d-12--préparer-des-hypothèses-vérifiables-sans-les-exécuter"></a>[T1-S2D-12 — préparer des hypothèses vérifiables, sans les exécuter](ROADMAP-HISTORY.md#t1-s2d-12--préparer-des-hypothèses-vérifiables-sans-les-exécuter)
- <a id="t1-s2d-11--expliquer-les-refus-enregistrés-sans-nouvelle-mesure"></a>[T1-S2D-11 — expliquer les refus enregistrés, sans nouvelle mesure](ROADMAP-HISTORY.md#t1-s2d-11--expliquer-les-refus-enregistrés-sans-nouvelle-mesure)
- <a id="t1-s2d-10--essai-guidé-limité-sur-copies-fits-réelles"></a>[T1-S2D-10 — essai guidé limité sur copies FITS réelles](ROADMAP-HISTORY.md#t1-s2d-10--essai-guidé-limité-sur-copies-fits-réelles)
- <a id="t1-s2d-9--chaîne-complète-guidée-sur-images-fictives-nouvelles"></a>[T1-S2D-9 — chaîne complète guidée sur images fictives nouvelles](ROADMAP-HISTORY.md#t1-s2d-9--chaîne-complète-guidée-sur-images-fictives-nouvelles)
- <a id="t1-s2d-8--recalage-et-contrôles-séparés-par-groupe"></a>[T1-S2D-8 — recalage et contrôles séparés par groupe](ROADMAP-HISTORY.md#t1-s2d-8--recalage-et-contrôles-séparés-par-groupe)
- <a id="t1-s2d-7--un-centre-et-une-forme-par-groupe-sur-du-fictif"></a>[T1-S2D-7 — un centre et une forme par groupe, sur du fictif](ROADMAP-HISTORY.md#t1-s2d-7--un-centre-et-une-forme-par-groupe-sur-du-fictif)
- <a id="t1-s2d-6--isoler-les-hypothèses-du-modèle-sur-du-fictif"></a>[T1-S2D-6 — isoler les hypothèses du modèle sur du fictif](ROADMAP-HISTORY.md#t1-s2d-6--isoler-les-hypothèses-du-modèle-sur-du-fictif)
- <a id="t1-s2d-5--examiner-la-géométrie-déclarée-des-parités"></a>[T1-S2D-5 — examiner la géométrie déclarée des parités](ROADMAP-HISTORY.md#t1-s2d-5--examiner-la-géométrie-déclarée-des-parités)
- <a id="reprise-du-14-décembre--terminer-ts2d4-08-sur-huit-copies-locales"></a>[Reprise du 14 décembre — terminer TS2D4-08 sur huit copies locales](ROADMAP-HISTORY.md#reprise-du-14-décembre--terminer-ts2d4-08-sur-huit-copies-locales)
- <a id="t1-s2d-4--essayer-un-départ-stellaire-plus-large-avec-un-autre-réservé"></a>[T1-S2D-4 — essayer un départ stellaire plus large, avec un autre réservé](ROADMAP-HISTORY.md#t1-s2d-4--essayer-un-départ-stellaire-plus-large-avec-un-autre-réservé)
- <a id="t1-s2d-3--mesurer-cinq-repères-guidés-et-vérifier-le-recalage"></a>[T1-S2D-3 — mesurer cinq repères guidés et vérifier le recalage](ROADMAP-HISTORY.md#t1-s2d-3--mesurer-cinq-repères-guidés-et-vérifier-le-recalage)
- <a id="t1-s2d-2--qualifier-le-modèle-intégré-au-pixel-sur-tableaux-fictifs"></a>[T1-S2D-2 — qualifier le modèle intégré au pixel, sur tableaux fictifs](ROADMAP-HISTORY.md#t1-s2d-2--qualifier-le-modèle-intégré-au-pixel-sur-tableaux-fictifs)
- <a id="t1-s2d-1--préparer-cinq-repères-communs-sans-nouvel-estimateur"></a>[T1-S2D-1 — préparer cinq repères communs, sans nouvel estimateur](ROADMAP-HISTORY.md#t1-s2d-1--préparer-cinq-repères-communs-sans-nouvel-estimateur)
- <a id="t1-s2c-1--diagnostiquer-les-repères-avant-un-nouvel-estimateur"></a>[T1-S2C-1 — diagnostiquer les repères avant un nouvel estimateur](ROADMAP-HISTORY.md#t1-s2c-1--diagnostiquer-les-repères-avant-un-nouvel-estimateur)
- <a id="reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses"></a>[Reprise du 13 décembre 2026 — T1-S2B, profil guidé sur huit poses](ROADMAP-HISTORY.md#reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses)
- <a id="priorité-scientifique-du-3-décembre-2026--mission-autonome-à-50-"></a>[Priorité scientifique du 3 décembre 2026 — mission autonome à 50 %](ROADMAP-HISTORY.md#priorité-scientifique-du-3-décembre-2026--mission-autonome-à-50-)
- <a id="plan-t1-s2a--examiner-la-référence-avant-une-mesure-guidée"></a>[Plan T1-S2A — examiner la référence avant une mesure guidée](ROADMAP-HISTORY.md#plan-t1-s2a--examiner-la-référence-avant-une-mesure-guidée)
- <a id="plan-documentaire-parallèle--manuel-dita-13-et-référence-man"></a>[Plan documentaire parallèle — manuel DITA 1.3 et référence man](ROADMAP-HISTORY.md#plan-documentaire-parallèle--manuel-dita-13-et-référence-man)
- <a id="mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats"></a>[Mandat courant MAN4 — publication DITA sans LaTeX en quatre formats](ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats)
- <a id="extension-documentaire--règles-communes-à-tous-les-supports"></a>[Extension documentaire — règles communes à tous les supports](ROADMAP-HISTORY.md#extension-documentaire--règles-communes-à-tous-les-supports)
- <a id="plan-t1-s1--séance-complète-réconciliée-et-vues-dobservation"></a>[Plan T1-S1 — séance complète réconciliée et vues d’observation](ROADMAP-HISTORY.md#plan-t1-s1--séance-complète-réconciliée-et-vues-dobservation)
- <a id="reprise-du-28-novembre-2026"></a>[Reprise du 28 novembre 2026](ROADMAP-HISTORY.md#reprise-du-28-novembre-2026)
- <a id="bilan-de-reprise-et-corrections-à-préparer"></a>[Bilan de reprise et corrections à préparer](ROADMAP-HISTORY.md#bilan-de-reprise-et-corrections-à-préparer)
- <a id="plan-détaillé-r29-c5--intégrer-avant-le-pilote"></a>[Plan détaillé R29-C5 — intégrer avant le pilote](ROADMAP-HISTORY.md#plan-détaillé-r29-c5--intégrer-avant-le-pilote)
- <a id="plan-détaillé-r29-06--préparer-un-pilote-local-borné"></a>[Plan détaillé R29-06 — préparer un pilote local borné](ROADMAP-HISTORY.md#plan-détaillé-r29-06--préparer-un-pilote-local-borné)
- <a id="plan-t1-p--essai-opérationnel-du-lot-local-préparé"></a>[Plan T1-P — essai opérationnel du lot local préparé](ROADMAP-HISTORY.md#plan-t1-p--essai-opérationnel-du-lot-local-préparé)
- <a id="plan-r29-d2--garder-les-profils-désactivés-explicitement-non-demandés"></a>[Plan R29-D2 — garder les profils désactivés explicitement non demandés](ROADMAP-HISTORY.md#plan-r29-d2--garder-les-profils-désactivés-explicitement-non-demandés)
- <a id="bilan-r29-d2--profil-désactivé-restitué-comme-non-demandé"></a>[Bilan R29-D2 — profil désactivé restitué comme non demandé](ROADMAP-HISTORY.md#bilan-r29-d2--profil-désactivé-restitué-comme-non-demandé)
- <a id="plan-r29-d1--diagnostiquer-les-refus-conservés-sans-nouveau-recalage"></a>[Plan R29-D1 — diagnostiquer les refus conservés, sans nouveau recalage](ROADMAP-HISTORY.md#plan-r29-d1--diagnostiquer-les-refus-conservés-sans-nouveau-recalage)
- <a id="bilan-r29-d1--portes-numériques-expliquées-causes-physiques-ouvertes"></a>[Bilan R29-D1 — portes numériques expliquées, causes physiques ouvertes](ROADMAP-HISTORY.md#bilan-r29-d1--portes-numériques-expliquées-causes-physiques-ouvertes)
- <a id="bilan-t1-p--essai-limité-couverture-partielle"></a>[Bilan T1-P — essai limité, couverture partielle](ROADMAP-HISTORY.md#bilan-t1-p--essai-limité-couverture-partielle)
- <a id="bilan-r29-06"></a>[Bilan R29-06](ROADMAP-HISTORY.md#bilan-r29-06)
- <a id="bilan-r29-c5"></a>[Bilan R29-C5](ROADMAP-HISTORY.md#bilan-r29-c5)
- <a id="plan-détaillé-r29-c1--provenance-des-copies"></a>[Plan détaillé R29-C1 — provenance des copies](ROADMAP-HISTORY.md#plan-détaillé-r29-c1--provenance-des-copies)
- <a id="bilan-r29-c1"></a>[Bilan R29-C1](ROADMAP-HISTORY.md#bilan-r29-c1)
- <a id="plan-détaillé-r29-c2--contrôler-avant-de-charger"></a>[Plan détaillé R29-C2 — contrôler avant de charger](ROADMAP-HISTORY.md#plan-détaillé-r29-c2--contrôler-avant-de-charger)
- <a id="bilan-r29-c2"></a>[Bilan R29-C2](ROADMAP-HISTORY.md#bilan-r29-c2)
- <a id="plan-détaillé-r29-c3--cohérence-des-entrées-de-galerie"></a>[Plan détaillé R29-C3 — cohérence des entrées de galerie](ROADMAP-HISTORY.md#plan-détaillé-r29-c3--cohérence-des-entrées-de-galerie)
- <a id="bilan-r29-c3"></a>[Bilan R29-C3](ROADMAP-HISTORY.md#bilan-r29-c3)
- <a id="plan-détaillé-r29-c4--rendre-visibles-les-limites-temporelles"></a>[Plan détaillé R29-C4 — rendre visibles les limites temporelles](ROADMAP-HISTORY.md#plan-détaillé-r29-c4--rendre-visibles-les-limites-temporelles)
- <a id="projet-bilingue-français-et-anglais"></a>[Projet bilingue français et anglais](ROADMAP-HISTORY.md#projet-bilingue-français-et-anglais)
- <a id="plan-bi-02-f--terminer-les-chemins-miroirs-markdown"></a>[Plan BI-02 F — terminer les chemins miroirs Markdown](ROADMAP-HISTORY.md#plan-bi-02-f--terminer-les-chemins-miroirs-markdown)
- <a id="bilan-bi-02-f--six-derniers-chemins-miroirs-complétés"></a>[Bilan BI-02 F — six derniers chemins miroirs complétés](ROADMAP-HISTORY.md#bilan-bi-02-f--six-derniers-chemins-miroirs-complétés)
- <a id="plan-bi-02-e--guides-de-détection-droits-et-ateliers-expliqués"></a>[Plan BI-02 E — guides de détection, droits et ateliers expliqués](ROADMAP-HISTORY.md#plan-bi-02-e--guides-de-détection-droits-et-ateliers-expliqués)
- <a id="bilan-bi-02-e--méthodes-et-droits-traduits-code-préservé"></a>[Bilan BI-02 E — méthodes et droits traduits, code préservé](ROADMAP-HISTORY.md#bilan-bi-02-e--méthodes-et-droits-traduits-code-préservé)
- <a id="plan-bi-02-d--contrats-traduits-et-exemples-fictifs-expliqués"></a>[Plan BI-02 D — contrats traduits et exemples fictifs expliqués](ROADMAP-HISTORY.md#plan-bi-02-d--contrats-traduits-et-exemples-fictifs-expliqués)
- <a id="bilan-bi-02-d--contrats-et-ateliers-conservés"></a>[Bilan BI-02 D — contrats et ateliers conservés](ROADMAP-HISTORY.md#bilan-bi-02-d--contrats-et-ateliers-conservés)
- <a id="rc-f6--harmoniser-une-consigne-documentaire-historique"></a>[RC-F6 — harmoniser une consigne documentaire historique](ROADMAP-HISTORY.md#rc-f6--harmoniser-une-consigne-documentaire-historique)
- <a id="rc-f5--autres-conditions-dusage-des-ateliers-à-examiner"></a>[RC-F5 — autres conditions d’usage des ateliers à examiner](ROADMAP-HISTORY.md#rc-f5--autres-conditions-dusage-des-ateliers-à-examiner)
- <a id="rc-f4--préconditions-des-ateliers-fictifs-à-examiner"></a>[RC-F4 — préconditions des ateliers fictifs à examiner](ROADMAP-HISTORY.md#rc-f4--préconditions-des-ateliers-fictifs-à-examiner)
- <a id="plan-rc-f3--r29-l2--relire-quatre-calculs-sur-les-poses-publiques"></a>[Plan RC-F3 / R29-L2 — relire quatre calculs sur les poses publiques](ROADMAP-HISTORY.md#plan-rc-f3--r29-l2--relire-quatre-calculs-sur-les-poses-publiques)
- <a id="bilan-rc-f3--r29-l2--contrôle-borné-reproduit"></a>[Bilan RC-F3 / R29-L2 — contrôle borné reproduit](ROADMAP-HISTORY.md#bilan-rc-f3--r29-l2--contrôle-borné-reproduit)
- <a id="plan-rc-f3--r29-l1--observer-la-robustesse-dune-mesure-isolée"></a>[Plan RC-F3 / R29-L1 — observer la robustesse d’une mesure isolée](ROADMAP-HISTORY.md#plan-rc-f3--r29-l1--observer-la-robustesse-dune-mesure-isolée)
- <a id="bilan-rc-f3--r29-l1--diagnostic-fictif-conservé"></a>[Bilan RC-F3 / R29-L1 — diagnostic fictif conservé](ROADMAP-HISTORY.md#bilan-rc-f3--r29-l1--diagnostic-fictif-conservé)
- <a id="plan-bi-02-lot-c--parcours-débutant-satellites-et-huit-lectures-de-code"></a>[Plan BI-02, lot C — parcours débutant, satellites et huit lectures de code](ROADMAP-HISTORY.md#plan-bi-02-lot-c--parcours-débutant-satellites-et-huit-lectures-de-code)
- <a id="bilan-bi-02-c--deux-guides-et-huit-lectures-supplémentaires"></a>[Bilan BI-02 C — deux guides et huit lectures supplémentaires](ROADMAP-HISTORY.md#bilan-bi-02-c--deux-guides-et-huit-lectures-supplémentaires)
- <a id="rc-f3--questions-de-robustesse-de-la-mesure-de-ligne"></a>[RC-F3 — questions de robustesse de la mesure de ligne](ROADMAP-HISTORY.md#rc-f3--questions-de-robustesse-de-la-mesure-de-ligne)
- <a id="plan-bi-02-lot-b--traduire-les-grands-parcours-et-les-règles"></a>[Plan BI-02, lot B — traduire les grands parcours et les règles](ROADMAP-HISTORY.md#plan-bi-02-lot-b--traduire-les-grands-parcours-et-les-règles)
- <a id="bilan-bi-02-b-groupe-a--feuille-de-route-complète"></a>[Bilan BI-02 B, groupe A — feuille de route complète](ROADMAP-HISTORY.md#bilan-bi-02-b-groupe-a--feuille-de-route-complète)
- <a id="bilan-bi-02-b-groupe-b--tutoriel-complet"></a>[Bilan BI-02 B, groupe B — tutoriel complet](ROADMAP-HISTORY.md#bilan-bi-02-b-groupe-b--tutoriel-complet)
- <a id="bilan-bi-02-b-groupe-c--quatre-miroirs-complets"></a>[Bilan BI-02 B, groupe C — quatre miroirs complets](ROADMAP-HISTORY.md#bilan-bi-02-b-groupe-c--quatre-miroirs-complets)
- <a id="plan-rc-f2--r29-o1--tracer-les-échantillons-sans-corriger-les-orbites"></a>[Plan RC-F2 / R29-O1 — tracer les échantillons, sans corriger les orbites](ROADMAP-HISTORY.md#plan-rc-f2--r29-o1--tracer-les-échantillons-sans-corriger-les-orbites)
- <a id="bilan-rc-f2--r29-o1--influence-numérique-sur-tableaux-inventés"></a>[Bilan RC-F2 / R29-O1 — influence numérique sur tableaux inventés](ROADMAP-HISTORY.md#bilan-rc-f2--r29-o1--influence-numérique-sur-tableaux-inventés)
- <a id="plan-rc-bi-02-lot-2--expliquer-huit-recettes-sans-changer-leurs-sources"></a>[Plan RC-BI-02, lot 2 — expliquer huit recettes sans changer leurs sources](ROADMAP-HISTORY.md#plan-rc-bi-02-lot-2--expliquer-huit-recettes-sans-changer-leurs-sources)
- <a id="bilan-rc-bi-02-lot-2--huit-recettes-expliquées"></a>[Bilan RC-BI-02, lot 2 — huit recettes expliquées](ROADMAP-HISTORY.md#bilan-rc-bi-02-lot-2--huit-recettes-expliquées)
- <a id="plan-bi-02-lot-a--traduire-les-six-pages-dentrée"></a>[Plan BI-02, lot A — traduire les six pages d’entrée](ROADMAP-HISTORY.md#plan-bi-02-lot-a--traduire-les-six-pages-dentrée)
- <a id="bilan-bi-02-lot-a"></a>[Bilan BI-02, lot A](ROADMAP-HISTORY.md#bilan-bi-02-lot-a)
- <a id="plan-rc-f1--rc-bi-02-lot-1--corriger-puis-expliquer-le-code"></a>[Plan RC-F1 / RC-BI-02, lot 1 — corriger puis expliquer le code](ROADMAP-HISTORY.md#plan-rc-f1--rc-bi-02-lot-1--corriger-puis-expliquer-le-code)
- <a id="bilan-rc-f1--rc-bi-02-lot-1"></a>[Bilan RC-F1 / RC-BI-02, lot 1](ROADMAP-HISTORY.md#bilan-rc-f1--rc-bi-02-lot-1)
- <a id="plan-bi-01--rc-bi-01--inventorier-avant-de-traduire-et-commenter"></a>[Plan BI-01 / RC-BI-01 — inventorier avant de traduire et commenter](ROADMAP-HISTORY.md#plan-bi-01--rc-bi-01--inventorier-avant-de-traduire-et-commenter)
- <a id="bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire"></a>[Bilan BI-01 / RC-BI-01 — premier inventaire et glossaire](ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire)
- <a id="revue-du-code-et-commentaires-pédagogiques-bilingues"></a>[Revue du code et commentaires pédagogiques bilingues](ROADMAP-HISTORY.md#revue-du-code-et-commentaires-pédagogiques-bilingues)
- <a id="bilan-r29-c4"></a>[Bilan R29-C4](ROADMAP-HISTORY.md#bilan-r29-c4)
- <a id="tracking-des-objets-mobiles"></a>[Tracking des objets mobiles](ROADMAP-HISTORY.md#tracking-des-objets-mobiles)
- <a id="recherches-complémentaires-à-prévoir"></a>[Recherches complémentaires à prévoir](ROADMAP-HISTORY.md#recherches-complémentaires-à-prévoir)
- <a id="tâches-et-critères-de-sortie"></a>[Tâches et critères de sortie](ROADMAP-HISTORY.md#tâches-et-critères-de-sortie)
- <a id="jalons-de-déploiement"></a>[Jalons de déploiement](ROADMAP-HISTORY.md#jalons-de-déploiement)
- <a id="lot-29--fouille-automatique-et-résultats-exploratoires"></a>[Lot 29 — fouille automatique et résultats exploratoires](ROADMAP-HISTORY.md#lot-29--fouille-automatique-et-résultats-exploratoires)
- <a id="essai-ciblé--traces-des-séries-3-et-4"></a>[Essai ciblé — traces des séries 3 et 4](ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4)
- <a id="premières-tâches-à-ouvrir"></a>[Premières tâches à ouvrir](ROADMAP-HISTORY.md#premières-tâches-à-ouvrir)
- <a id="journal-public-et-tutoriel-reproductible-des-trois-hypothèses"></a>[Journal public et tutoriel reproductible des trois hypothèses](ROADMAP-HISTORY.md#journal-public-et-tutoriel-reproductible-des-trois-hypothèses)
- <a id="article-scientifique-de-science-citoyenne-ajouté-au-mandat"></a>[Article scientifique de science citoyenne ajouté au mandat](ROADMAP-HISTORY.md#article-scientifique-de-science-citoyenne-ajouté-au-mandat)
- <a id="essai-amos-adapté-aux-séries-3-et-4"></a>[Essai AMOS adapté aux séries 3 et 4](ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4)
- <a id="tâches-initiales-du-projet"></a>[Tâches initiales du projet](ROADMAP-HISTORY.md#tâches-initiales-du-projet)
- <a id="comparaison-orbitale-ciblée--plan-préalable"></a>[Comparaison orbitale ciblée — plan préalable](ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable)
- <a id="tâches-historiques"></a>[Tâches historiques](ROADMAP-HISTORY.md#tâches-historiques)
- <a id="clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille"></a>[Clôture ciblée des séries 3 et 4 avant la grande fouille](ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille)
- <a id="lot-de-travail-1--inventaire-exécutable-plan-du-15-novembre-2026"></a>[Lot de travail 1 — inventaire exécutable (plan du 15 novembre 2026)](ROADMAP-HISTORY.md#lot-de-travail-1--inventaire-exécutable-plan-du-15-novembre-2026)
- <a id="lot-de-travail-2--regroupement-indicatif-des-séances"></a>[Lot de travail 2 — regroupement indicatif des séances](ROADMAP-HISTORY.md#lot-de-travail-2--regroupement-indicatif-des-séances)
- <a id="lot-de-travail-3--diagnostic-des-horodatages"></a>[Lot de travail 3 — diagnostic des horodatages](ROADMAP-HISTORY.md#lot-de-travail-3--diagnostic-des-horodatages)
- <a id="note-communautaire--propositions-fits-pour-le-seestar-s50"></a>[Note communautaire — propositions FITS pour le Seestar S50](ROADMAP-HISTORY.md#note-communautaire--propositions-fits-pour-le-seestar-s50)
- <a id="version-anglaise-de-la-note-communautaire"></a>[Version anglaise de la note communautaire](ROADMAP-HISTORY.md#version-anglaise-de-la-note-communautaire)
- <a id="lot-de-travail-4--diagnostic-des-informations-wcs-disponibles"></a>[Lot de travail 4 — diagnostic des informations WCS disponibles](ROADMAP-HISTORY.md#lot-de-travail-4--diagnostic-des-informations-wcs-disponibles)
- <a id="lot-de-travail-5--échantillon-local-et-en-têtes-complets"></a>[Lot de travail 5 — échantillon local et en-têtes complets](ROADMAP-HISTORY.md#lot-de-travail-5--échantillon-local-et-en-têtes-complets)
- <a id="lot-de-travail-6--comparaison-astrométrique-sur-étoiles"></a>[Lot de travail 6 — comparaison astrométrique sur étoiles](ROADMAP-HISTORY.md#lot-de-travail-6--comparaison-astrométrique-sur-étoiles)
- <a id="lot-de-travail-7--recalage-des-trois-poses-locales"></a>[Lot de travail 7 — recalage des trois poses locales](ROADMAP-HISTORY.md#lot-de-travail-7--recalage-des-trois-poses-locales)
- <a id="lot-de-travail-8--contrôle-gaia-des-trois-poses"></a>[Lot de travail 8 — contrôle Gaia des trois poses](ROADMAP-HISTORY.md#lot-de-travail-8--contrôle-gaia-des-trois-poses)
- <a id="actualisation-documentaire-et-github--alpha-08"></a>[Actualisation documentaire et GitHub — Alpha 0.8](ROADMAP-HISTORY.md#actualisation-documentaire-et-github--alpha-08)
- <a id="lot-de-travail-9--préparer-la-qualification-temporelle"></a>[Lot de travail 9 — préparer la qualification temporelle](ROADMAP-HISTORY.md#lot-de-travail-9--préparer-la-qualification-temporelle)
- <a id="lot-de-préparation-10--fiche-opérationnelle-dune-future-campagne-temporelle"></a>[Lot de préparation 10 — fiche opérationnelle d’une future campagne temporelle](ROADMAP-HISTORY.md#lot-de-préparation-10--fiche-opérationnelle-dune-future-campagne-temporelle)
- <a id="lot-de-travail-11--prototype-de-mobiles-entièrement-synthétique-et-parcours-débutant"></a>[Lot de travail 11 — prototype de mobiles entièrement synthétique et parcours débutant](ROADMAP-HISTORY.md#lot-de-travail-11--prototype-de-mobiles-entièrement-synthétique-et-parcours-débutant)
- <a id="lot-de-travail-12--limites-du-détecteur-gelé-jeu-synthétique-indépendant"></a>[Lot de travail 12 — limites du détecteur gelé, jeu synthétique indépendant](ROADMAP-HISTORY.md#lot-de-travail-12--limites-du-détecteur-gelé-jeu-synthétique-indépendant)
- <a id="lot-de-travail-13--recalage-des-positions-puis-recherche-de-mobiles-fictifs"></a>[Lot de travail 13 — recalage des positions puis recherche de mobiles fictifs](ROADMAP-HISTORY.md#lot-de-travail-13--recalage-des-positions-puis-recherche-de-mobiles-fictifs)
- <a id="lot-de-travail-14--réserver-des-contrôles-spatialement-répartis"></a>[Lot de travail 14 — réserver des contrôles spatialement répartis](ROADMAP-HISTORY.md#lot-de-travail-14--réserver-des-contrôles-spatialement-répartis)
- <a id="lot-de-travail-15--préparer-au-moins-huit-poses-seestar-réelles"></a>[Lot de travail 15 — préparer au moins huit poses Seestar réelles](ROADMAP-HISTORY.md#lot-de-travail-15--préparer-au-moins-huit-poses-seestar-réelles)
- <a id="complément-autorisé--images-réelles-diffusées-sous-cc0"></a>[Complément autorisé — images réelles diffusées sous CC0](ROADMAP-HISTORY.md#complément-autorisé--images-réelles-diffusées-sous-cc0)
- <a id="lot-16--premier-pilote-exploratoire-de-mobiles-sur-les-huit-copies-réelles"></a>[Lot 16 — premier pilote exploratoire de mobiles sur les huit copies réelles](ROADMAP-HISTORY.md#lot-16--premier-pilote-exploratoire-de-mobiles-sur-les-huit-copies-réelles)
- <a id="lot-17--diffuser-le-gif-et-les-illustrations-réels-autorisés-sous-cc0"></a>[Lot 17 — diffuser le GIF et les illustrations réels autorisés sous CC0](ROADMAP-HISTORY.md#lot-17--diffuser-le-gif-et-les-illustrations-réels-autorisés-sous-cc0)
- <a id="lot-18--injections-et-récupération-sur-le-fond-des-copies-seestar"></a>[Lot 18 — injections et récupération sur le fond des copies Seestar](ROADMAP-HISTORY.md#lot-18--injections-et-récupération-sur-le-fond-des-copies-seestar)
- <a id="lot-19--diagnostiquer-les-manques-sans-modifier-la-recherche"></a>[Lot 19 — diagnostiquer les manques sans modifier la recherche](ROADMAP-HISTORY.md#lot-19--diagnostiquer-les-manques-sans-modifier-la-recherche)
- <a id="lot-20--tracer-les-décisions-internes-du-détecteur-pour-les-17-manques"></a>[Lot 20 — tracer les décisions internes du détecteur pour les 17 manques](ROADMAP-HISTORY.md#lot-20--tracer-les-décisions-internes-du-détecteur-pour-les-17-manques)
- <a id="lot-21--diagnostiquer-les-115-absences-de-maxima-sans-changer-les-seuils"></a>[Lot 21 — diagnostiquer les 115 absences de maxima sans changer les seuils](ROADMAP-HISTORY.md#lot-21--diagnostiquer-les-115-absences-de-maxima-sans-changer-les-seuils)
- <a id="lot-22--éprouver-la-détection-sur-des-déplacements-astronomiques-représentatifs"></a>[Lot 22 — éprouver la détection sur des déplacements astronomiques représentatifs](ROADMAP-HISTORY.md#lot-22--éprouver-la-détection-sur-des-déplacements-astronomiques-représentatifs)
- <a id="complément-de-préparation--contexte-hors-contrat-dinjection"></a>[Complément de préparation — contexte hors contrat d'injection](ROADMAP-HISTORY.md#complément-de-préparation--contexte-hors-contrat-dinjection)
- <a id="complément-demandé--adoption-de-semver"></a>[Complément demandé — adoption de SemVer](ROADMAP-HISTORY.md#complément-demandé--adoption-de-semver)
- <a id="lot-23--profil-expérimental-pour-mobiles-lents"></a>[Lot 23 — profil expérimental pour mobiles lents](ROADMAP-HISTORY.md#lot-23--profil-expérimental-pour-mobiles-lents)
- <a id="lot-24--comprendre-les-trois-manques-brillants-et-contrôler-lorientation"></a>[Lot 24 — comprendre les trois manques brillants et contrôler l'orientation](ROADMAP-HISTORY.md#lot-24--comprendre-les-trois-manques-brillants-et-contrôler-lorientation)
- <a id="lot-25--suivre-les-décisions-du-détecteur-sur-les-six-absences-initiales"></a>[Lot 25 — suivre les décisions du détecteur sur les six absences initiales](ROADMAP-HISTORY.md#lot-25--suivre-les-décisions-du-détecteur-sur-les-six-absences-initiales)
- <a id="lot-26--comparer-un-profil-à-voisinage-réduit"></a>[Lot 26 — comparer un profil à voisinage réduit](ROADMAP-HISTORY.md#lot-26--comparer-un-profil-à-voisinage-réduit)
- <a id="lot-27--essai-élargi-sur-les-séries-seestar-locales"></a>[Lot 27 — essai élargi sur les séries Seestar locales](ROADMAP-HISTORY.md#lot-27--essai-élargi-sur-les-séries-seestar-locales)
- <a id="lot-28--préparer-un-contrôle-positif-réel-avec-une-comète"></a>[Lot 28 — préparer un contrôle positif réel avec une comète](ROADMAP-HISTORY.md#lot-28--préparer-un-contrôle-positif-réel-avec-une-comète)
