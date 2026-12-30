# Registre de révision des tâches — R37

[English version](TASK-REVIEW.en.md).

Révision du 30 décembre 2026, à partir des sources publiées et des rapports conservés.
Aucun essai scientifique n’a été rejoué pour cette révision.
Les 69 tâches auparavant ouvertes ont chacune une décision : 30 réalisées, 8 remplacées et 31 encore ouvertes.
Les tâches ouvertes comprennent 24 tâches partielles, une tâche historiquement bloquée et six tâches à faire.
Les 428 coches existantes sont conservées ; elles n’ont pas été testées de nouveau de manière indépendante.

Une réalisation informatique ou un arrêt documenté ne constitue pas une qualification scientifique.
Par exemple, une comparaison orbitale peut être livrée alors que l’identification reste plausible.
Le contrat remplacé du manuel utilise maintenant DITA-OT PDF2/FOP, HTML5, roff et GNU Info.
Le LaTeX de l’article scientifique reste préservé. MAN4-07 attend encore un clic interactif observé dans un lien PDF.
L’exception de publication des seize poses ne s’applique pas au reste des archives.

Les entrées conservent l’identifiant original, ou un identifiant R37 stable si aucun identifiant n’existait.
Les constats décrivent les preuves retrouvées, sans nouvelle validation ou nouvelle détection.
Les chemins et rapports privés sont exclus des liens de preuve.

[Feuille de route active](../../ROADMAP.md) · [Plans datés](../../ROADMAP-HISTORY.md) · [Guide de lecture](../REVISION-ROADMAP.md)

<a id="r37-h001"></a>

## TS2D25-07

**Décision : Réalisé, dans la portée indiquée.**

TS2D25-07 — Futur lot : définir une primitive au domaine des petits déplacements, avec les mêmes mathématiques et un nouveau contrat.

La primitive distincte est livrée par S26 ; l’ancien arrêt S25 reste conservé.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#t1-s2d-25--préparer-lexécuteur-sur-une-image-fictive).

Preuves publiques : [examples/small_displacement_profile.py](../../examples/small_displacement_profile.py) ; [examples/run_small_displacement_trial_v2.py](../../examples/run_small_displacement_trial_v2.py) ; [tests/test_distinct_small_domain.py](../../tests/test_distinct_small_domain.py) ; [docs/ESSAYER-FONCTION-PETITS-PAS-T1.md](../../docs/ESSAYER-FONCTION-PETITS-PAS-T1.md)

<a id="r37-h002"></a>

## TS2D3-09

**Décision : Bloqué dans son contrat historique.**

**TS2D3-09 — Lire les huit copies réelles, sous condition.** Coordinateur seulement, après tests, reproduction propre, gel publié et reçu réservé admis. Reçu épinglé au plan, avec mêmes sources, paramètres et bibliothèques que l’exécution. Les anciennes preuves S1/S2A/S2C gardent leur version historique et leurs empreintes ; elles ne prétendent pas reproduire le nouvel environnement. Prélecture des huit copies avant tout décodage, puis une lecture par pose et cinq profils. Conserver états, centres conditionnels, covariances, neuf variantes, résidus et extrapolations, en JSON/CSV et figures privées. Sauvegarder une progression après chaque pose. Lecture/mémoire/écriture ou intégrité rompue : résultat partiel, code non nul. Un refus de modèle documenté n’est pas une absence d’étoile. Code 0 peut seulement décrire une exécution bornée complète ; les comptes d’admission restent séparés. Une source ou entrée modifiée invalide tous les produits et disponibilités.

Le réservé requis avait échoué ; cet ancien parcours réel n’a pas été exécuté.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#t1-s2d-3--mesurer-cinq-repères-guidés-et-vérifier-le-recalage).

Preuves publiques : [docs/MESURER-ETOILES-PRF.md](../../docs/MESURER-ETOILES-PRF.md) ; [docs/en/MESURER-ETOILES-PRF.md](../../docs/en/MESURER-ETOILES-PRF.md)

<a id="r37-h003"></a>

## TS2B-02

**Décision : Partiel.**

**TS2B-02 — Préparer les choix guidés.** Agent moteur : nouveaux `examples/guided_profile_math.py` et `examples/measure_guided_profile.py`, hors API `gar`. Préparation : lire les huit copies une à une avec le détecteur historique exact ; conserver catalogues, empreintes et vues natives avec contraste d’affichage déclaré. Aucun ajustement de profil à ce stade. Le coordinateur fixe ensuite, par époque, trois identifiants stellaires d’ajustement, deux contrôles distincts et une région guidée. Fixer les cinq étoiles avant l’ajustement ; les contrôles ne choisissent ni ne réajustent le modèle. La référence reprend les rôles S2A figés. Déclarer le jeu de développement déjà vu, sans validation aveugle.

La préparation existe ; les cinq mêmes étoiles n’ont pas été retrouvées à chaque époque.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses).

Preuves publiques : [docs/MESURER-PROFIL-GUIDE.md](../../docs/MESURER-PROFIL-GUIDE.md) ; [docs/en/MESURER-PROFIL-GUIDE.md](../../docs/en/MESURER-PROFIL-GUIDE.md) ; [examples/measure_guided_profile.py](../../examples/measure_guided_profile.py) ; [examples/guided_profile_math.py](../../examples/guided_profile_math.py)

<a id="r37-h004"></a>

## TS2B-05

**Décision : Partiel.**

**TS2B-05 — Comparer aux étoiles.** Seules les trois correspondances d’ajustement entrent dans la fonction rigide historique inchangée, du plan courant vers la référence. Vérifier ensuite les deux contrôles, sans les réinjecter. Cinq indices distincts, hauteur des triangles au moins 20 pixels, RMS d’ajustement et chaque résidu de contrôle au plus 1,5 pixel. Conserver extrapolation et distance à la géométrie stellaire. Ces critères expérimentaux ne remplacent pas les anciens 20/10 étoiles. Produire les déplacements relatifs admissibles et, avec quatre époques admissibles au moins, une tendance en pixels par seconde déclarée. Décrire covariance partagée et erreurs manquantes ; aucun mouvement physique validé, vitesse angulaire ou soumission scientifique.

Le parcours fictif passe ; le prérequis réel des cinq identités reste non atteint.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses).

Preuves publiques : [docs/MESURER-PROFIL-GUIDE.md](../../docs/MESURER-PROFIL-GUIDE.md) ; [docs/en/MESURER-PROFIL-GUIDE.md](../../docs/en/MESURER-PROFIL-GUIDE.md)

<a id="r37-h005"></a>

## TS2B-08

**Décision : Partiel.**

**TS2B-08 — Exécuter et publier.** Coordinateur : revue, tests ciblés et reproduction propre avant deux lectures bornées des huit copies réelles, préparation puis mesure. Sceller les choix entre ces lectures. JSON/CSV, figures, GIF et explications réels restent dans `local/` ignoré. Publier seulement sources, tests, figures fictives et documentation, avec refus et limites. Vérifier GitHub et intégrer par PR après revue ; aucun tag/release. Contrôler le quota entre étapes ; arrêt sûr à 50 % restant ou un peu moins.

Code, tests et publication sont livrés ; la mesure réelle prévue reste partielle.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#reprise-du-13-décembre-2026--t1-s2b-profil-guidé-sur-huit-poses).

Preuves publiques : [docs/MESURER-PROFIL-GUIDE.md](../../docs/MESURER-PROFIL-GUIDE.md) ; [docs/en/MESURER-PROFIL-GUIDE.md](../../docs/en/MESURER-PROFIL-GUIDE.md) ; [CHANGELOG.md](../../CHANGELOG.md)

<a id="r37-h006"></a>

## MAN4-07

**Décision : Partiel.**

**MAN4-07 — Lire les produits et retirer l’ancien mode.** Coordinateur et vérification : XML bien formé puis validité officielle séparée, PDF ouvert avec procédure illustrée/accents/signets/lien interne, HTML ouvert hors ligne et liens suivis depuis l’entrée, pages man affichées, Info ouvert dans GNU Info ou Emacs avec menu et renvoi réellement suivis. Après réussite du nouveau PDF et comparaison du contenu, retirer uniquement TeX/gabarits/projecteur/tests de l’ancienne chaîne du manuel, leurs dépendances et consignes courantes. Garder les preuves historiques privées et l’article LaTeX exact. Contrôles pertinents, revue puis publication des sorties vérifiées et intégration par PR.

Les formats et lecteurs sont contrôlés ; seul le clic interne PDF reste non vérifié.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/en/MANUEL-CLI.md](../../docs/en/MANUEL-CLI.md) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md) ; [docs/manual-cli/VERIFICATION.en.md](../../docs/manual-cli/VERIFICATION.en.md) ; [docs/dita/fr/manual.ditamap](../../docs/dita/fr/manual.ditamap) ; [docs/dita/en/manual.ditamap](../../docs/dita/en/manual.ditamap) ; [scripts/publish_dita_manual.py](../../scripts/publish_dita_manual.py) ; [scripts/dita_support.py](../../scripts/dita_support.py) ; [scripts/build-cli-manual.ps1](../../scripts/build-cli-manual.ps1) ; [tests/test_dita_publication.py](../../tests/test_dita_publication.py)

<a id="r37-h007"></a>

## PUB-01

**Décision : Réalisé, dans la portée indiquée.**

**PUB-01 — Structurer tout le manuel CLI.** Agent documentaire : compléter les deux maps et les sujets sous `docs/dita/fr/` et `docs/dita/en/`. Couvrir mission, limites, vocabulaire, démarrage, une référence par chacune des douze commandes avec tous ses arguments/codes, exemples, protections, dépannage et bibliographie. Les quatre sujets S1 peuvent rester un parcours relié. Le manuel CLI DITA devient canonique ; les autres Markdown et les 64 chapitres restent distincts. Mettre à jour les explications FR/EN sans élargir les garanties scientifiques.

Les cartes complètes et références CLI sont livrées par la chaîne MAN4.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/en/MANUEL-CLI.md](../../docs/en/MANUEL-CLI.md) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md) ; [docs/manual-cli/VERIFICATION.en.md](../../docs/manual-cli/VERIFICATION.en.md) ; [docs/dita/fr/manual.ditamap](../../docs/dita/fr/manual.ditamap) ; [docs/dita/en/manual.ditamap](../../docs/dita/en/manual.ditamap) ; [scripts/publish_dita_manual.py](../../scripts/publish_dita_manual.py) ; [scripts/dita_support.py](../../scripts/dita_support.py) ; [scripts/build-cli-manual.ps1](../../scripts/build-cli-manual.ps1) ; [tests/test_dita_publication.py](../../tests/test_dita_publication.py)

<a id="r37-h008"></a>

## PUB-02

**Décision : Remplacé, sans coche de réussite.**

**PUB-02 — Exporter sans perte.** Agent moteur : seul nouveau `scripts/export_dita_manual.py`, outil documentaire distinct de `gar`. Réutiliser le validateur XSD officiel/catalogue déjà éprouvé, avec archive DITA 1.3 figée et contrôle d’empreinte dans `local/`. Lecture hors réseau ; refus des liens sortants non autorisés, entités, cycles et éléments non gérés. Produire `docs/manual-cli/manuel-fr.tex` et `manual-en.tex` depuis les maps, sujets et gabarits publics `template-fr.tex`/`template-en.tex` attribués à l’agent documentaire. Préserver texte, commandes, nombres, images décrites et liens. Journaler les empreintes de toutes les entrées et du TeX dans un rapport local. Les TeX sont conservés comme sorties générées, pas comme autre source éditoriale. Pas de promesse de prise en charge de toutes les fonctions DITA ; toute limite du sous-ensemble est explicite.

Le contrat de projection TeX est remplacé par la publication DITA-OT sans LaTeX.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [scripts/publish_dita_manual.py](../../scripts/publish_dita_manual.py) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md)

<a id="r37-h009"></a>

## PUB-03

**Décision : Remplacé, sans coche de réussite.**

**PUB-03 — Vérifier le projecteur.** Agent vérification : seul nouveau `tests/test_dita_manual_export.py`. Cas fictifs de contenu, commandes, caractères LaTeX, liens/chemins, élément inconnu, cycles, sortie existante et provenance. Distinguer fixtures de tests et vraie validation officielle des deux manuels. Ne charger aucun FITS ou rapport réel. Le coordinateur contrôle la correspondance avec les aides CLI et les deux langues.

Les tests du projecteur TeX sont remplacés par ceux de la chaîne MAN4.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [tests/test_dita_publication.py](../../tests/test_dita_publication.py) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md)

<a id="r37-h010"></a>

## PUB-04

**Décision : Remplacé, sans coche de réussite.**

**PUB-04 — Construire et relire les PDF issus de DITA.** Coordinateur : compléter `scripts/build-cli-manual.ps1`, `requirements/docs-tested.txt`, guide de reconstruction, tutoriel et CHANGELOG. Valider les deux maps et tous les sujets avant génération ; compiler au moins deux fois, jusqu’à stabilité de `.aux`/`.toc`/`.out`, avec cinq passes au maximum. Garder les journaux et anciens essais. Revoir toutes les pages finales et vérifier que sources, TeX, PDF et preuves appartiennent au même état. Publier le tout après revue par PR. La conformité documentaire globale et l’accessibilité PDF restent des vérifications distinctes et ouvertes sans preuve.

La reconstruction PDF LaTeX du manuel est remplacée par PDF2/FOP ; le clic PDF reste ouvert.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [scripts/build-cli-manual.ps1](../../scripts/build-cli-manual.ps1) ; [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md)

<a id="r37-h011"></a>

## MAN-01

**Décision : Réalisé, dans la portée indiquée.**

**MAN-01 — Écrire la référence CLI.** Agent documentaire : `docs/man/fr/man1/gar.1`, `docs/man/en/man1/gar.1`, guide `docs/MANUEL-CLI.md` et miroir anglais. Page roff section 1 pour les douze sous-commandes présentes ; syntaxes/options exactes, valeurs par défaut, indices, prérequis, fichiers, protections, exemples fictifs, codes par commande et dépannage par symptôme. Distinguer code 2 avec rapport produit et échec avant sortie ; aucun code ne confirme une découverte. Les scripts d’exemples ne sont pas des commandes `gar`. Windows : ne pas confondre l’alias PowerShell `man` avec un lecteur de pages man.

La référence man FR/EN est livrée dans les produits canoniques MAN4.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/en/MANUEL-CLI.md](../../docs/en/MANUEL-CLI.md) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md) ; [docs/manual-cli/VERIFICATION.en.md](../../docs/manual-cli/VERIFICATION.en.md) ; [docs/dita/fr/manual.ditamap](../../docs/dita/fr/manual.ditamap) ; [docs/dita/en/manual.ditamap](../../docs/dita/en/manual.ditamap) ; [scripts/publish_dita_manual.py](../../scripts/publish_dita_manual.py) ; [scripts/dita_support.py](../../scripts/dita_support.py) ; [scripts/build-cli-manual.ps1](../../scripts/build-cli-manual.ps1) ; [tests/test_dita_publication.py](../../tests/test_dita_publication.py)

<a id="r37-h012"></a>

## DITA-01

**Décision : Réalisé, dans la portée indiquée.**

**DITA-01 — Produire un premier parcours réel.** Même agent : `docs/dita/fr/` et `docs/dita/en/`, chacun avec `manual.ditamap` et quatre sujets : concept inspection/mesure, tâche stricte d’observation fictive S1, référence des états, dépannage d’une sortie existante. Vrais éléments DITA 1.3 Technical Content, langues et identifiants stables, courtes descriptions, relations et renvois vers les sources Markdown au commit de référence. Ces sources restent canoniques ; le parcours dérivé ne prétend pas convertir les 64 chapitres. Inventorier la suite de la migration, sans modifier les anciens bilans.

Le prototype de quatre sujets est livré puis étendu par les cartes complètes MAN4.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/dita/fr/inspection-vs-measurement.dita](../../docs/dita/fr/inspection-vs-measurement.dita) ; [docs/dita/fr/inspect-synthetic-session.dita](../../docs/dita/fr/inspect-synthetic-session.dita) ; [docs/dita/fr/observation-states.dita](../../docs/dita/fr/observation-states.dita) ; [docs/dita/fr/existing-output.dita](../../docs/dita/fr/existing-output.dita) ; [docs/dita/en/manual.ditamap](../../docs/dita/en/manual.ditamap) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md)

<a id="r37-h013"></a>

## DITA-02

**Décision : Réalisé, dans la portée indiquée.**

**DITA-02 — Vérifier les structures et les langues.** Même agent, coordinateur pour outils : grammaires officielles DITA 1.3 figées et empreintes dans `local/` ; validation de chaque sujet et map, contrôle des liens/identifiants et de la parité FR/EN. Télécharger seulement références/outils documentaires nécessaires, sans donnée d’observation. Ne pas redistribuer les grammaires sans revue des droits. Vérifier le rendu roff avec un vrai outil compatible, et le rendu DITA si un processeur est disponible ; garder les limites techniques explicites.

Les sources du manuel CLI ont une validation officielle DITA documentée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/en/MANUEL-CLI.md](../../docs/en/MANUEL-CLI.md) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md) ; [docs/manual-cli/VERIFICATION.en.md](../../docs/manual-cli/VERIFICATION.en.md) ; [docs/dita/fr/manual.ditamap](../../docs/dita/fr/manual.ditamap) ; [docs/dita/en/manual.ditamap](../../docs/dita/en/manual.ditamap) ; [scripts/publish_dita_manual.py](../../scripts/publish_dita_manual.py) ; [scripts/dita_support.py](../../scripts/dita_support.py) ; [scripts/build-cli-manual.ps1](../../scripts/build-cli-manual.ps1) ; [tests/test_dita_publication.py](../../tests/test_dita_publication.py)

<a id="r37-h014"></a>

## MAN-02

**Décision : Réalisé, dans la portée indiquée.**

**MAN-02 — Relier et publier.** Agent documentaire : compléter `docs/REDACTION-ACCESSIBLE.md`, `docs/BILINGUISME.md`, leurs miroirs, liens des deux README et nouveau schéma fictif `docs/images/schema-manuel-structure.svg`. Le coordinateur ajoute le tutoriel FR/EN et CHANGELOG. Expliquer les rôles distincts de Diátaxis, DITA et man avec vocabulaire simple ; conserver accessibilité, références UQAM-APA, commandes et réserves scientifiques. Contrôles adaptés, revue, commit/push et PR. Révision globale, essai débutant et audits formels restent ouverts jusqu’à preuves.

Guides, liens et schémas sont livrés ; les limites de conformité restent explicites.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#mandat-courant-man4--publication-dita-sans-latex-en-quatre-formats).

Preuves publiques : [docs/MANUEL-CLI.md](../../docs/MANUEL-CLI.md) ; [docs/en/MANUEL-CLI.md](../../docs/en/MANUEL-CLI.md) ; [docs/REDACTION-ACCESSIBLE.md](../../docs/REDACTION-ACCESSIBLE.md) ; [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [README.md](../../README.md) ; [README.en.md](../../README.en.md) ; [docs/images/schema-manuel-structure.svg](../../docs/images/schema-manuel-structure.svg) ; [docs/manual-cli/VERIFICATION.md](../../docs/manual-cli/VERIFICATION.md)

<a id="r37-h015"></a>

## FOLLOWUP-01

**Décision : À faire.**

Examiner dans un lot documentaire distinct la consigne ancienne de VALIDATION-PILOTE demandant des sorties hors du dépôt. Certaines commandes actuelles imposent `local/` ignoré dans la copie du projet. Le chapitre 63 explique déjà comment suivre le contrat de la commande choisie ; aucune garde ou destination n’est modifiée par la traduction. Conserver la distinction entre règle historique et périmètre actuel lors d’une future révision de cette section.

La divergence des destinations du pilote reste à examiner dans le guide concerné.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#rc-f6--harmoniser-une-consigne-documentaire-historique).

Preuves publiques : [docs/VALIDATION-PILOTE.md](../../docs/VALIDATION-PILOTE.md) ; [docs/TUTORIEL.md](../../docs/TUTORIEL.md)

<a id="r37-h016"></a>

## FOLLOWUP-02

**Décision : À faire.**

Définir séparément le comportement attendu de `make_time_evidence_demo.py` sur une racine déjà présente : seul le sous-dossier `copies` doit être neuf ; `workset.json` peut être remplacé. Le commentaire FR/EN décrit ce comportement, sans ajout de garde ni exécution sur des fichiers existants dans le lot E.

Le contrat du générateur temporel sur une racine existante reste à définir.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#rc-f5--autres-conditions-dusage-des-ateliers-à-examiner).

Preuves publiques : [examples/make_time_evidence_demo.py](../../examples/make_time_evidence_demo.py)

<a id="r37-h017"></a>

## FOLLOWUP-03

**Décision : À faire.**

Examiner le placement des étoiles de `make_moving_demo.py`, dont la boucle n’a pas de plafond explicite. Aucun échec des graines fixes ou exercice historique n’est établi par cette lecture. Fixer les conditions d’entrée et de refus avant une éventuelle correction, avec plan préalable ; les moteurs et anciens résultats restent gelés.

Le placement aléatoire des étoiles reste une piste de revue, sans échec historique établi.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#rc-f5--autres-conditions-dusage-des-ateliers-à-examiner).

Preuves publiques : [examples/make_moving_demo.py](../../examples/make_moving_demo.py)

<a id="r37-h018"></a>

## FOLLOWUP-04

**Décision : À faire.**

Relire séparément les erreurs d’usage de trois petits générateurs : `make_workset_demo.py` lit `sys.argv[1]` sans vérifier le nombre d’arguments ; `make_astrometry_demo.py` crée ses produits avant le contrôle de la racine de copies ; `render` dans `make_registration_demo.py` suppose une taille paire pour son motif Bayer. La revue du lot D relève ces limites. Les appels documentés et les valeurs par défaut restent intacts ; aucun échec d’un exercice historique n’est établi par cette lecture. Avant une éventuelle correction, définir les entrées admises, les refus attendus et les tests, puis publier un plan distinct. Ne pas présenter ces questions d’usage comme un défaut de détection réelle.

Les trois générateurs demandent une revue séparée de leurs entrées et refus.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#rc-f4--préconditions-des-ateliers-fictifs-à-examiner).

Preuves publiques : [examples/make_workset_demo.py](../../examples/make_workset_demo.py) ; [examples/make_astrometry_demo.py](../../examples/make_astrometry_demo.py) ; [examples/make_registration_demo.py](../../examples/make_registration_demo.py)

<a id="r37-h019"></a>

## BI-G1

**Décision : Partiel.**

**BI-G1 — Harmoniser les termes existants.** Revoir notamment *exposure* utilisé pour « pose » dans les anciens guides anglais, selon le contexte. Le glossaire distingue `frame` et `exposure` sans changer commandes, données ou résultats.

Le glossaire existe ; l’harmonisation des anciens emplois de frame et exposure reste ouverte.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#plan-bi-01--rc-bi-01--inventorier-avant-de-traduire-et-commenter).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [docs/LIRE-EN-DEUX-LANGUES.md](../../docs/LIRE-EN-DEUX-LANGUES.md)

<a id="r37-h020"></a>

## BI-01

**Décision : Partiel.**

**BI-01 — Inventorier et organiser.** Recenser tous les documents, messages, aides, galeries, légendes, textes de remplacement et ressources distribuées. Définir un glossaire FR/EN et une arborescence stable, avec liens réciproques de langue. Conserver les liens français existants ; prévoir `README.en.md` et une documentation anglaise en miroir dans `docs/en/`.

Les inventaires datés et miroirs sont livrés ; le périmètre global doit rester suivi.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [docs/i18n/inventory.json](../../docs/i18n/inventory.json)

<a id="r37-h021"></a>

## BI-02

**Décision : Partiel.**

**BI-02 — Traduire les Markdown.** Couvrir README, ROADMAP, installation, contribution, gouvernance, sécurité, versions, journal des changements, contrats et guides. Distinguer les états courants et les historiques datés. Expliquer les textes légaux dans les deux langues tout en conservant leur version officielle de référence.

Le lot F couvre 76 sources Markdown de son inventaire ; le bilinguisme global n’est pas attesté.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [docs/LIRE-EN-DEUX-LANGUES.md](../../docs/LIRE-EN-DEUX-LANGUES.md)

<a id="r37-h022"></a>

## BI-03

**Décision : Partiel.**

**BI-03 — Traduire le parcours complet.** Fournir tutoriel et démarrage depuis zéro en FR/EN, avec mêmes étapes, commandes, résultats attendus, erreurs et limites. Appliquer les normes de rédaction du projet et l'objectif pédagogique dès 10 ans dans les deux versions, sans certification ou essai utilisateur inventé.

Les parcours et 105 chapitres ont leurs miroirs ; la revue globale selon toutes les normes reste ouverte.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/TUTORIEL.md](../../docs/TUTORIEL.md) ; [docs/en/TUTORIEL.md](../../docs/en/TUTORIEL.md) ; [docs/DEMARRER-DE-ZERO.md](../../docs/DEMARRER-DE-ZERO.md) ; [docs/en/DEMARRER-DE-ZERO.md](../../docs/en/DEMARRER-DE-ZERO.md)

<a id="r37-h023"></a>

## BI-04

**Décision : À faire.**

**BI-04 — Localiser l'application.** Prévoir le choix de langue pour aides, messages d'erreur, rapports lisibles, galeries, boutons et libellés. Conserver identifiants techniques, commandes, mots-clés FITS et clés des formats machine ; documenter leur sens dans les deux langues. Fixer le contrat et la version SemVer avant toute modification publique.

Le choix de langue pour toutes les aides et erreurs applicatives n’est pas livré.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [src/gar/cli.py](../../src/gar/cli.py)

<a id="r37-h024"></a>

## BI-05

**Décision : Partiel.**

**BI-05 — Adapter les images et publications.** Produire légendes, descriptions et alternatives textuelles FR/EN. Adapter les schémas depuis leurs sources et garder les valeurs identiques. Les captures restent authentiques ; une capture française peut recevoir une description anglaise. Prévoir les articles, résumés, exemples et contenus communautaires, avec résultats et réserves scientifiques équivalents.

Légendes et schémas bilingues existent ; anciennes inscriptions et publications restent à inventorier.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [docs/LIRE-EN-DEUX-LANGUES.md](../../docs/LIRE-EN-DEUX-LANGUES.md)

<a id="r37-h025"></a>

## BI-06

**Décision : Partiel.**

**BI-06 — Maintenir la parité.** Relier les versions linguistiques et suivre la dernière synchronisation. Vérifier les liens, les commandes et l'équivalence des nombres, unités, statuts et limites. Prévoir des contrôles de traduction manquante et une revue humaine linguistique lorsque disponible, sans la présenter comme déjà faite.

La parité est contrôlée par livraison ; une couverture globale et une revue humaine restent à établir.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#bilan-bi-01--rc-bi-01--premier-inventaire-et-glossaire).

Preuves publiques : [docs/BILINGUISME.md](../../docs/BILINGUISME.md) ; [docs/REDACTION-ACCESSIBLE.md](../../docs/REDACTION-ACCESSIBLE.md)

<a id="r37-h026"></a>

## RC-BI-02

**Décision : Partiel.**

**RC-BI-02 — Expliquer les modules et fonctions.** Ajouter des docstrings et commentaires FR/EN détaillés : objectif, entrées/sorties, unités, repères, hypothèses, étapes difficiles, erreurs, invariants et limites scientifiques. Les exemples et les tests expliquent aussi ce qu'ils prouvent et ce qu'ils ne prouvent pas.

Les copies de lecture et nouveaux commentaires sont livrés ; tous les originaux ne sont pas revus.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#revue-du-code-et-commentaires-pédagogiques-bilingues).

Preuves publiques : [docs/code-bilingue/README.md](../../docs/code-bilingue/README.md) ; [docs/BILINGUISME.md](../../docs/BILINGUISME.md)

<a id="r37-h027"></a>

## RC-BI-03

**Décision : Partiel.**

**RC-BI-03 — Préserver le comportement.** Séparer annotations et corrections fonctionnelles. Une correction découverte reçoit son plan et ses tests de non-régression avant intégration. Préserver les résultats et les recettes historiques ; identifier tout changement d'empreinte de source et l'effet sur la reprise. Conserver une trace lisible des états gelés.

Les lots annotés préservent le comportement ; la révision intégrale des sources reste ouverte.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#revue-du-code-et-commentaires-pédagogiques-bilingues).

Preuves publiques : [docs/code-bilingue/README.md](../../docs/code-bilingue/README.md) ; [docs/i18n/review-code-lot1.json](../../docs/i18n/review-code-lot1.json)

<a id="r37-h028"></a>

## RC-BI-04

**Décision : Partiel.**

**RC-BI-04 — Vérifier et publier.** Contrôler l'équivalence des commentaires FR/EN, les noms du glossaire, les avis GPL et les tests adaptés. Publier les avancées par étapes, avec statut clair. Une revue par agent reste interne et ne constitue pas une validation scientifique indépendante.

Les revues sont publiées par lots ; une revue exhaustive et indépendante n’est pas attestée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#revue-du-code-et-commentaires-pédagogiques-bilingues).

Preuves publiques : [docs/code-bilingue/README.md](../../docs/code-bilingue/README.md) ; [docs/BILINGUISME.md](../../docs/BILINGUISME.md)

<a id="r37-h029"></a>

## TR-01

**Décision : Partiel.**

**TR-01 — Comptabiliser toute l'archive.** Partir des manifestes locaux existants et distinguer poses individuelles, empilements, autres images et doublons. Produire un état par fichier : analysé, partiellement exploitable, à préparer ou refusé, avec sa raison. Aucun fichier ne doit disparaître silencieusement du bilan.

Inventaire global décrit et registre logiciel disponible ; aucune preuve ici d’une fouille scientifique complète de chaque fichier.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [ROADMAP-HISTORY.md — Lot 29 — fouille automatique et résultats exploratoires](../../ROADMAP-HISTORY.md#lot-29--fouille-automatique-et-résultats-exploratoires) ; [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [ROADMAP-HISTORY.md — Bilan T1-P — essai limité, couverture partielle](../../ROADMAP-HISTORY.md#bilan-t1-p--essai-limité-couverture-partielle)

<a id="r37-h030"></a>

## TR-02

**Décision : Réalisé, dans la portée indiquée.**

**TR-02 — Protéger les données.** Réutiliser les copies vérifiées et copier seulement les chemins explicitement sélectionnés depuis les manifestes, si nécessaire. Garder les supports en lecture seule, sans parcours ou écriture non autorisés. Conserver les empreintes, la provenance et les inconnues historiques ; analyser uniquement les copies locales.

Protection opérationnelle des périmètres traités : provenance exacte, copies locales, SHA et contrôles avant pixels ; règle permanente à conserver.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_provenance.py](../../src/gar/archive_provenance.py) ; [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h031"></a>

## TR-03

**Décision : Partiel.**

**TR-03 — Évaluer l'usage possible de chaque série.** Séparer repérage exploratoire, mesure relative, identification et mesure scientifique qualifiée. Une heure incertaine peut limiter l'identification sans exclure automatiquement tout examen des pixels. Quantifier les différences de métadonnées de site et leur effet selon l'usage. Documenter toute nouvelle règle sans modifier les en-têtes, les critères ou décisions historiques.

Usages et inconnues distingués ; effets de site étudiés sur satellites, sans qualification de toutes les séries.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [README.md](../../README.md)

<a id="r37-h032"></a>

## TR-04

**Décision : Partiel.**

**TR-04 — Préparer les images comparables.** Contrôler dimensions, Bayer, saturation, masque, fond et forme des étoiles. Aligner les étoiles avec des contrôles réservés et conserver les transformations. Évaluer les différences d'images en vérifiant que la référence ne supprime pas les objets lents. Garder les pixels et coordonnées d'origine pour les mesures ; réserver les images rééchantillonnées à l'affichage lorsque le contrat l'exige.

Préparation native et contrôles réservés implémentés ; S36 reste bloqué au recalage. Sensibilité complète aux mobiles lents non établie.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [src/gar/archive_detection.py](../../src/gar/archive_detection.py) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h033"></a>

## TR-05

**Décision : Réalisé, dans la portée indiquée.**

**TR-05 — Définir les profils de points et de comètes.** Fixer des domaines de vitesse, de forme et de support temporel adaptés aux familles recherchées. Conserver l'ancien moteur et le seuil de luminosité actuel pour les comparaisons prévues. Chaque profil supplémentaire devra avoir son plan, ses critères et ses tests distincts. Aucun réglage après examen du jeu réservé pour faire disparaître un échec.

Profils point/diffus séparés, domaines et tests fixés ; réalisation de la définition, pas qualification naturelle.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_detection.py](../../src/gar/archive_detection.py) ; [ROADMAP-HISTORY.md — Bilan R29-C5](../../ROADMAP-HISTORY.md#bilan-r29-c5) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h034"></a>

## TR-06

**Décision : Partiel.**

**TR-06 — Examiner les séances complètes.** Employer des fenêtres temporelles adaptées aux poses disponibles, avec recouvrement documenté lorsque nécessaire. Réconcilier les poses utilisées, les intervalles et les zones de champ réellement examinées. Traiter les doublons de candidatures entre fenêtres ou profils sans les compter comme des objets distincts. Conserver les passages courts et les cas sans association comme incertains lorsqu'ils restent plausibles.

Fenêtres, recouvrement et déduplication existent ; une séance source entière n’a pas encore livré de mouvement naturel récupéré.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [docs/OBSERVER-SEANCE-COMPLETE.md](../../docs/OBSERVER-SEANCE-COMPLETE.md) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h035"></a>

## TR-07

**Décision : Partiel.**

**TR-07 — Ajouter la recherche de traînées.** Détecter les segments dans les poses individuelles, mesurer leur orientation et leur longueur, puis examiner les images voisines. Garder une fiche par trace et les motifs de rejet ou de doute. Ne pas imposer à ces traces les mêmes conditions temporelles qu'aux mobiles lents. Évaluer séparément satellites, avions, rayons cosmiques et défauts d'image.

Recherche indépendante de traînées et étude ciblée exécutées ; classification générale satellite/avion/météore/artefact non validée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_detection.py](../../src/gar/archive_detection.py) ; [journal/study-results.json](../../journal/study-results.json) ; [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md)

<a id="r37-h036"></a>

## TR-08

**Décision : Partiel.**

**TR-08 — Évaluer les objets faibles.** Tester le décalage et l'addition sur une grille de déplacements avant son éventuelle intégration. Mesurer récupération, fausses alertes, consommation mémoire et temps de calcul. Limiter explicitement le domaine essayé ; ne pas promettre une récupération sous tous les niveaux de bruit. Cette extension suit la validation du premier pilote de fouille.

Addition décalée bornée implémentée et testée sur fictif ; contrôle naturel, gains/pertes et coûts avant généralisation restent ouverts.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [tests/test_archive_detection.py](../../tests/test_archive_detection.py) ; [ROADMAP-HISTORY.md — Bilan R29-C5](../../ROADMAP-HISTORY.md#bilan-r29-c5) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h037"></a>

## TR-09

**Décision : Réalisé, dans la portée indiquée.**

**TR-09 — Produire une galerie locale de candidats.** Fournir vignettes originales, vues alignées pour affichage et GIF lorsque plusieurs poses montrent le passage. Ajouter un équivalent fixe et textuel aux animations. Inclure positions, heures déclarées, déplacement mesuré, incertitudes ou limites, profil utilisé, raisons d'intérêt ou de doute et liens vers les fichiers locaux d'origine.

Galerie locale, vues fixes/GIF, fiches et limites livrées ; la couverture de toute l’archive reste TR-14.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_gallery.py](../../src/gar/archive_gallery.py) ; [ROADMAP-HISTORY.md — Bilan R29-C5](../../ROADMAP-HISTORY.md#bilan-r29-c5) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h038"></a>

## TR-10

**Décision : Partiel.**

**TR-10 — Confronter les candidats aux références.** Prévoir les recherches de petits corps par champ et date, puis la comparaison de plusieurs positions et mouvements. Pour les satellites, employer des éléments orbitaux proches de la date des photos et un modèle de propagation adapté. Contrôler temps, position d'observation, géométrie et limites des catalogues. Mettre les réponses en cache localement. Toute requête externe devra respecter son autorisation précise ; celle du lot 28 ne couvre pas de nouveaux champs, sites ou dates.

SGP4 réel ciblé et références locales disponibles ; pas d’identification qualifiée générale ni requête JPL automatique dans archive_identification.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [examples/satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) ; [journal/study-results.json](../../journal/study-results.json) ; [src/gar/archive_identification.py](../../src/gar/archive_identification.py) ; [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md)

<a id="r37-h039"></a>

## TR-11

**Décision : Partiel.**

**TR-11 — Revoir les propositions et conserver les statuts.** Distinguer artefact probable, candidat à revoir, correspondance plausible, identification étayée et non identifié. Vérifier les défauts du capteur, résidus d'étoiles, nuages, saturation et autres causes possibles. Un score interne ne devient pas une probabilité de fiabilité sans calibration. Aucun candidat non associé ne sera automatiquement déclaré faux ou nouveau ; aucune annonce ou soumission automatique.

Trois hypothèses plausibles et une trace non identifiée revues ; toutes les futures propositions de fouille restent à examiner.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h040"></a>

## TR-12

**Décision : Partiel.**

**TR-12 — Mesurer la couverture et les manques.** Utiliser des objets réels connus et des ajouts artificiels distincts sur copies ou dérivés autorisés. Séparer données de développement et validation réservée ; figer les critères avant cette validation. Rapporter récupération, manques, indisponibilités et fausses alertes selon vitesse, intensité, forme et conditions du fond. Une intensité relative au bruit ne sera pas appelée magnitude calibrée. Les résultats fictifs ne remplaceront pas un contrôle positif naturel.

Nombreux témoins fictifs et manques documentés ; S36 ne lance pas la recherche mobile réelle, donc aucun contrôle positif naturel automatique validé.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [tests/test_archive_detection.py](../../tests/test_archive_detection.py) ; [ROADMAP-HISTORY.md — Bilan R29-C5](../../ROADMAP-HISTORY.md#bilan-r29-c5) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h041"></a>

## TR-13

**Décision : Partiel.**

**TR-13 — Passer au traitement par lots.** Prévoir mémoire bornée, résultats intermédiaires vérifiés, progression sauvegardée et reprise après arrêt. Réutiliser les calculs compatibles et les références en cache. Mesurer le coût sur un lot représentatif avant de choisir le parallélisme de calcul ou une accélération matérielle. Ne pas annoncer une durée pour toute l'archive sans ces mesures. Aucun catalogue ou candidat ne sera tronqué silencieusement pour respecter une limite de calcul.

Reprise et budgets par fenêtres disponibles et reproduits ; déploiement général et coût représentatif de l’archive non établis.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [src/gar/archive_survey.py](../../src/gar/archive_survey.py) ; [ROADMAP-HISTORY.md — Bilan R29-C5](../../ROADMAP-HISTORY.md#bilan-r29-c5) ; [ROADMAP-HISTORY.md — Bilan T1-P — essai limité, couverture partielle](../../ROADMAP-HISTORY.md#bilan-t1-p--essai-limité-couverture-partielle)

<a id="r37-h042"></a>

## TR-14

**Décision : À faire.**

**TR-14 — Livrer le bilan de fouille.** Réconcilier chaque fichier avec son état et chaque profil avec son domaine examiné. Fournir la galerie, les références, les paramètres et versions nécessaires à la reproduction. Présenter les domaines non couverts et les raisons des exclusions. Un résultat sans candidat portera sur ce domaine mesuré ; il ne prouvera pas l'absence de tout mobile dans l'archive.

Aucun bilan final de fouille de toute l’archive ; bilans ciblés et indisponibilités conservés.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#tâches-et-critères-de-sortie).

Preuves publiques : [ROADMAP-HISTORY.md — Bilan T1-P — essai limité, couverture partielle](../../ROADMAP-HISTORY.md#bilan-t1-p--essai-limité-couverture-partielle) ; [journal/study-results.json](../../journal/study-results.json) ; [ROADMAP-HISTORY.md — Attribution et fin](../../ROADMAP-HISTORY.md#attribution-et-fin)

<a id="r37-h043"></a>

## ROADMAP-L3128

**Décision : Réalisé, dans la portée indiquée.**

Relever les traces dans les copies locales des deux séries, avec leurs poses et leurs empreintes.

Seize poses revues, quatre traces retenues et empreintes vérifiées.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [journal/study-results.json](../../journal/study-results.json) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md)

<a id="r37-h044"></a>

## ROADMAP-L3129

**Décision : Réalisé, dans la portée indiquée.**

Vérifier les heures déclarées, les informations de site et le lien entre pixels et ciel. Ne pas les qualifier par défaut.

Dates/site et pont pixels-ciel examinés ; horloge et budget absolu demeurent non qualifiés.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h045"></a>

## ROADMAP-L3130

**Décision : Réalisé, dans la portée indiquée.**

Télécharger les orbites historiques disponibles depuis SatChecker. Autorisation explicite : seule la date d'observation, sans heure précise, lieu, champ ou image.

Échecs initiaux conservés, puis catalogue historique reçu ; ne pas confondre premier échec et état final.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/study-results.json](../../journal/study-results.json) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json)

<a id="r37-h046"></a>

## ROADMAP-L3131

**Décision : Réalisé, dans la portée indiquée.**

Vérifier la couverture et les dates des éléments orbitaux ; comparer localement les positions, orientations et durées si les références le permettent.

Ancienneté/couverture et comparaisons orbitales effectuées sous hypothèses explicites, sans identité confirmée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [journal/study-results.json](../../journal/study-results.json) ; [examples/satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) ; [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md)

<a id="r37-h047"></a>

## ROADMAP-L3132

**Décision : Partiel.**

Examiner aussi les hypothèses avion, météore et effet du capteur. Une trace sans correspondance reste non identifiée.

Hypothèses concurrentes listées et trace faible conservée ; avion/météore/défaut non exclus indépendamment.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md) ; [journal/study-results.json](../../journal/study-results.json) ; [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex)

<a id="r37-h048"></a>

## ROADMAP-L3133

**Décision : Remplacé, sans coche de réussite.**

Conserver mesures, réponses et illustrations réelles en privé ; documenter méthode et limites dans le tutoriel.

Confidentialité générale remplacée pour les seuls seize FITS par autorisation publique ; méthode, journal et article livrés.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-ciblé--traces-des-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Journal public et tutoriel reproductible des trois hypothèses](../../ROADMAP-HISTORY.md#journal-public-et-tutoriel-reproductible-des-trois-hypothèses) ; [journal/publication-verification.json](../../journal/publication-verification.json) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md)

<a id="r37-h049"></a>

## ROADMAP-L3218

**Décision : Réalisé, dans la portée indiquée.**

Tester sur images fictives un prototype de différences et de recherche de lignes par accumulateur de Hough.

Prototype Hough vérifié sur témoins fictifs selon bilan daté ; pas de nouvelle exécution dans cet audit.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Essai AMOS adapté aux séries 3 et 4](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4)

<a id="r37-h050"></a>

## ROADMAP-L3219

**Décision : Réalisé, dans la portée indiquée.**

Réutiliser les huit modèles existants de chaque série, sans les réajuster ; conserver les masques et empreintes.

Premier essai : seize poses avec modèles existants et empreintes inchangées. Le rejeu public ultérieur est distinct.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Essai AMOS adapté aux séries 3 et 4](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json)

<a id="r37-h051"></a>

## ROADMAP-L3220

**Décision : Réalisé, dans la portée indiquée.**

Produire les différences, le composite maximum avec indice de pose et des propositions par pose ; mesurer les limites de la grille angulaire.

Différences/composite maximal/indice temporel et limites angulaires consignés ; manques préservés.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Essai AMOS adapté aux séries 3 et 4](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4)

<a id="r37-h052"></a>

## ROADMAP-L3221

**Décision : Réalisé, dans la portée indiquée.**

Fixer avant essai : seuil cinq fois le bruit des différences, angles de 0 à 179 degrés par pas d'un degré, au moins 30 votes, longueur d'au moins 24 pixels réduits ; regrouper les maxima voisins sans modifier les moteurs historiques.

Paramètres Hough historiques fixés avant essai ; ne pas les confondre avec le complément ultérieur à 0,5 degré.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Essai AMOS adapté aux séries 3 et 4](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4) ; [examples/satellite_recipe/imaging.py](../../examples/satellite_recipe/imaging.py)

<a id="r37-h053"></a>

## ROADMAP-L3222

**Décision : Remplacé, sans coche de réussite.**

Conserver les propositions, limites et illustrations réelles en privé. Documenter les témoins fictifs, les réussites et les manques.

Conservation initiale privée et méthode documentée ; publication ensuite limitée aux seize entrées autorisées.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [ROADMAP-HISTORY.md — Essai AMOS adapté aux séries 3 et 4](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4) ; [ROADMAP-HISTORY.md — Journal public et tutoriel reproductible des trois hypothèses](../../ROADMAP-HISTORY.md#journal-public-et-tutoriel-reproductible-des-trois-hypothèses) ; [journal/publication-verification.json](../../journal/publication-verification.json)

<a id="r37-h054"></a>

## ROADMAP-L3223

**Décision : Réalisé, dans la portée indiquée.**

Comparer ultérieurement aux trajectoires SGP4 seulement avec des orbites historiques disponibles et une géométrie contrôlée ; ne pas déclarer une identité à partir d'une ligne détectée.

Comparaison SGP4 ciblée ultérieure réalisée, avec géométrie relative contrôlée et réserves absolues.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#essai-amos-adapté-aux-séries-3-et-4).

Preuves publiques : [examples/satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) ; [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h055"></a>

## ROADMAP-L3239

**Décision : Réalisé, dans la portée indiquée.**

Retenter le catalogue historique SatChecker par un autre client HTTPS, avec la seule date déjà autorisée ; consigner accès, pagination et ancienneté.

Nouvel accès HTTPS historique réussi, pagination et ancienneté consignées.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h056"></a>

## ROADMAP-L3240

**Décision : Réalisé, dans la portée indiquée.**

Vérifier si le recalage et le WCS de référence déjà locaux permettent de relier la série 3 au ciel ; vérifier les empreintes et les modèles utilisés.

Pont vers WCS fournie recalculé et contrôlé par étoiles réservées ; calibration absolue initiale non reconstruite indépendamment.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json)

<a id="r37-h057"></a>

## ROADMAP-L3241

**Décision : Réalisé, dans la portée indiquée.**

Mesurer les extrémités dans les pixels d'origine et préparer un contrôle céleste, sans assimiler cette préparation à une identification.

Quatre lignes guidées mesurées sur pixels natifs ; extrémités de modèle, pas détections indépendantes.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [examples/satellite_recipe/imaging.py](../../examples/satellite_recipe/imaging.py) ; [journal/study-results.json](../../journal/study-results.json) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md)

<a id="r37-h058"></a>

## ROADMAP-L3242

**Décision : Réalisé, dans la portée indiquée.**

Si un catalogue approprié est disponible, calculer localement les passages SGP4 au lieu déclaré ; conserver erreurs, ambiguïtés de temps, différences angulaires et hypothèses concurrentes.

Propagation SGP4 locale exécutée avec hypothèses de site/temps, erreurs et alternatives conservées.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [examples/satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) ; [journal/study-results.json](../../journal/study-results.json) ; [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md)

<a id="r37-h059"></a>

## ROADMAP-L3243

**Décision : Remplacé, sans coche de réussite.**

Sans catalogue exploitable, conserver l'état « comparaison non exécutée », un bilan reproductible et les étapes encore nécessaires.

Branche conditionnelle sans catalogue devenue sans objet après réception ; ne pas prétendre qu’elle a été exécutée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h060"></a>

## ROADMAP-L3244

**Décision : Remplacé, sans coche de réussite.**

Documenter le résultat et ses limites avec une figure explicative sans données privées publiées.

Résultat illustré livré ; restriction sans données privées remplacée pour les seules données explicitement rendues publiques.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#comparaison-orbitale-ciblée--plan-préalable).

Preuves publiques : [journal/publication-verification.json](../../journal/publication-verification.json) ; [ROADMAP-HISTORY.md — Journal public et tutoriel reproductible des trois hypothèses](../../ROADMAP-HISTORY.md#journal-public-et-tutoriel-reproductible-des-trois-hypothèses) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md)

<a id="r37-h061"></a>

## ROADMAP-L3252

**Décision : Réalisé, dans la portée indiquée.**

Préserver le code et les résultats en pause ; utiliser uniquement les copies locales et le catalogue historique déjà reçu.

Préservation/lecture des copies au moment historique attestées ; reprise ultérieure n’annule pas cet arrêt daté.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json) ; [ROADMAP-HISTORY.md — Reprise du 28 novembre 2026](../../ROADMAP-HISTORY.md#reprise-du-28-novembre-2026)

<a id="r37-h062"></a>

## ROADMAP-L3253

**Décision : Réalisé, dans la portée indiquée.**

Convertir localement la hauteur cartographique CGVD28 avec une grille géodésique documentée ; garder les inconnues de terrain, hauteur du télescope et repère horizontal.

Conversion de hauteur et aller-retour exécutés ; terrain exact, hauteur instrumentale et repère horizontal restent inconnus.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [examples/satellite_recipe/pipeline.py](../../examples/satellite_recipe/pipeline.py) ; [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h063"></a>

## ROADMAP-L3254

**Décision : Réalisé, dans la portée indiquée.**

Examiner toutes les poses et dresser un registre illustré des traces proposées, y compris les manques du Hough initial. Garder les moteurs et résultats antérieurs.

Revue des seize poses, registre de quatre traces et conservation de 935 propositions.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/study-results.json](../../journal/study-results.json) ; [docs/REPRODUIRE-SATELLITES.md](../../docs/REPRODUIRE-SATELLITES.md)

<a id="r37-h064"></a>

## ROADMAP-L3255

**Décision : Réalisé, dans la portée indiquée.**

Évaluer un complément distinct par intégration de lignes, sur plans réduits de quatre pixels natifs : angles tous les 0,5 degré, support d'au moins 100 cases, seuil de huit dispersions robustes de l'accumulateur. Ce score n'est pas une probabilité et ne remplace pas le seuil historique.

Complément distinct d’intégration de lignes implémenté, paramètres et résultats conservés.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [examples/satellite_recipe/imaging.py](../../examples/satellite_recipe/imaging.py) ; [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h065"></a>

## ROADMAP-L3256

**Décision : Réalisé, dans la portée indiquée.**

Contrôler le complément sur témoins fictifs avant essai réel, puis mesurer les traces proposées dans les pixels natifs ; conserver ambiguïtés et faux alignements possibles.

Témoins fictifs documentés avant essai réel, puis mesures natives des traces guidées.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [examples/satellite_recipe/imaging.py](../../examples/satellite_recipe/imaging.py) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json)

<a id="r37-h066"></a>

## ROADMAP-L3257

**Décision : Réalisé, dans la portée indiquée.**

Contrôler la géométrie sur étoiles réservées pour relier chaque série au ciel ; classer les hypothèses orbitales avec les incertitudes et sans confirmation automatique.

Contrôles réservés du pont géométrique et classements orbitaux réalisés ; aucune qualification absolue ou identité confirmée.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/study-results.json](../../journal/study-results.json) ; [JOURNAL-CANDIDATS.md](../../JOURNAL-CANDIDATS.md)

<a id="r37-h067"></a>

## ROADMAP-L3258

**Décision : Réalisé, dans la portée indiquée.**

Évaluer les plages temporelles compatibles, sous hypothèses début/milieu/fin, à partir de passages distincts. Ne pas qualifier l'horloge avec les seuls passages utilisés pour choisir les identités.

Intervalles début/milieu/fin évalués ; contrôle distinct partage les références et ne qualifie pas l’horloge.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [docs/REVUE-TRACES-CIBLEE.md](../../docs/REVUE-TRACES-CIBLEE.md) ; [docs/article-satellites/article.tex](../../docs/article-satellites/article.tex) ; [journal/study-results.json](../../journal/study-results.json)

<a id="r37-h068"></a>

## ROADMAP-L3259

**Décision : Remplacé, sans coche de réussite.**

Produire galerie et rapport privés, tutoriel illustré avec figures publiques fictives, Markdown actualisés et publication documentaire vérifiée.

Galerie/rapport/tutoriel/publication livrés ; portée publique étendue aux seize FITS autorisés, pas aux autres archives.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [journal/publication-verification.json](../../journal/publication-verification.json) ; [ROADMAP-HISTORY.md — Journal public et tutoriel reproductible des trois hypothèses](../../ROADMAP-HISTORY.md#journal-public-et-tutoriel-reproductible-des-trois-hypothèses)

<a id="r37-h069"></a>

## ROADMAP-L3260

**Décision : Réalisé, dans la portée indiquée.**

Arrêt obligatoire après le bilan ciblé : aucun lancement du traitement de toute l'archive, aucune nouvelle copie USB, aucune acquisition instrumentale.

Arrêt ciblé atteint au 18 novembre ; reprise du 28 novembre est une décision ultérieure explicite.

[Plan original et bilan daté](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille).

Preuves publiques : [ROADMAP-HISTORY.md — Clôture ciblée des séries 3 et 4 avant la grande fouille](../../ROADMAP-HISTORY.md#clôture-ciblée-des-séries-3-et-4-avant-la-grande-fouille) ; [ROADMAP-HISTORY.md — Reprise du 28 novembre 2026](../../ROADMAP-HISTORY.md#reprise-du-28-novembre-2026) ; [journal/reproduction-verification.json](../../journal/reproduction-verification.json)
