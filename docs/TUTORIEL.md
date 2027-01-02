# Tutoriel illustré — construire et comprendre GNU Astrophotography Recycle

[English version](en/TUTORIEL.md).

**Tu commences, même à 10 ans ? Ouvre d’abord [Construire l’application, pas à pas](DEMARRER-DE-ZERO.md).** Ce parcours fait partie du tutoriel : images à chaque grande mission, mots expliqués, installation depuis zéro, commandes à copier, résultats attendus et dépannage pour tous les modules disponibles. Le présent fichier est le carnet détaillé des étapes de développement ; les contrats permettent ensuite d’approfondir.

Ce carnet conserve l’historique des modules et des vérifications.
Les figures distinguent schémas, résultats fictifs et médias réels autorisés.
Depuis le 18 novembre 2026, les [seize FITS des séries 3 et 4](../examples/data/seestar-series34/README.md) sont publics, avec leurs en-têtes.
Les autres archives restent privées. Les tests logiciels de la nouvelle recette utilisent des données fictives.

**Nouveau parcours complet : [reproduire les trois passages possibles depuis zéro](REPRODUIRE-SATELLITES.md).**
Il explique installation, copies, empreintes, références, étalonnage fourni, mesures natives, recherche orbitale et lecture des résultats.
Il comprend neuf figures réelles ou calculées, avec descriptions textuelles.
Le [journal](../JOURNAL-CANDIDATS.md) conserve trois associations plausibles ; aucune identité n’est confirmée.
Le [manuscrit scientifique](article-satellites/README.md) est illustré, avec résumé français, abstract anglais et bibliographie UQAM-APA.

![Extrait réel STARLINK-1301 proposé : image seule, puis mesure et prévision](images/satellites/S03-08-comparison.png)

**Lire sans image.** S03-08 contient une trace brillante. La ligne mesurée est proche de la prévision de STARLINK-1301.
La première vue ne contient pas de ligne ajoutée. La seconde superpose des calculs à la même vraie photo.
Le rapprochement reste plausible, sans identification ou horloge qualifiée.

Les plans `97060a4`, `6e4f821` et `8b49410` ont été publiés avant leur réalisation respective.
La recette est séparée des moteurs historiques. Elle ne relance pas l’analyse de toute l’archive.
Le bilan de reproduction et les vérifications de publication sont consignés dans [ROADMAP.md](../ROADMAP.md).

Rejeu vérifié depuis une copie Git entièrement nouvelle du commit `d0653a4` : six phases terminées, seize empreintes préservées et neuf figures identiques.
Les mesures, classements et 935 propositions concordent avec le parcours utilisant les références fraîchement téléchargées.
Les 51 contrôles ciblés réussissent. Ce sont des vérifications logicielles, pas une validation scientifique indépendante.
La recette prend environ 31 secondes avec références en cache sur la machine de vérification ; installation et téléchargement sont exclus.
La [preuve détaillée](../journal/reproduction-verification.json) garde les durées par phase.

Le contrôle final a corrigé l’empreinte du CSV stellaire pour les fins de ligne LF réellement stockées par Git.
Le premier rejeu `5a2b32b` conservait les mêmes résultats, mais ne prouvait pas cette identité d’octets après téléchargement.
La nouvelle preuve compare directement le CSV de la copie aux octets du commit Git et conserve l’explication de la correction.
Les centres stellaires, les FITS, les classements et les figures ne changent pas.

La [PR nº 14](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/14) est fusionnée dans `main`.
Son commit de fusion `b94cc9b` correspond à la référence GitHub récupérée localement après intégration.
Les tests sont locaux ; aucun contrôle automatique GitHub n’est annoncé.
Le manuscrit reste un document de travail non évalué par les pairs.

Accès direct : [installation](#2-installation-et-exécution), [recalage des poses](#12-recaler-trois-poses-locales-avec-un-contrôle-réservé), [comparaison Gaia](#13-comparer-les-trois-poses-à-gaia-sans-réajuster-les-modèles), [publication GitHub](#14-mettre-à-jour-github-et-vérifier-la-publication), [préparation temporelle](#15-préparer-la-qualification-des-horodatages-sur-les-copies-locales), [fiche de campagne](#16-préparer-la-fiche-opérationnelle-de-campagne-temporelle).

## 1. Planifier avant de coder

Le premier lot transforme le relevé exploratoire en une commande réutilisable. Les sous-étapes P1-A à P1-I sont consignées dans [ROADMAP.md](../ROADMAP.md). Le plan a été enregistré dans le commit **`6c79043` avant l’implémentation**. Les règles de suivi figurent dans [AGENTS.md](../AGENTS.md).

![Schéma du traitement prévu, des archives en lecture seule aux rapports séparés](images/plan-inventaire.svg)

*Schéma d’architecture, pas une capture d’écran ni un résultat scientifique.*

L’inventaire parcourt les fichiers, calcule leurs empreintes, relève chaque HDU et produit des rapports dans un dossier distinct. Les heures restent brutes tant que leur convention n’est pas validée. Les données personnelles ne font pas partie de ce tutoriel public.

## 2. Installation et exécution

Installer les dépendances avec les instructions de [INSTALL.md](../INSTALL.md). La combinaison retenue est Python 3.13.6, Astropy 7.2.0, NumPy 2.4.1 et pytest 7.4.4. Les premiers essais utilisaient le NumPy 2.4.0 déjà installé ; l’installation isolée a signalé que cette version avait été retirée des versions recommandées pour un défaut de compatibilité. Le fichier de dépendances a été corrigé et les 25 tests passent aussi dans l’environnement corrigé. [Version NumPy retenue sur PyPI](https://pypi.org/project/numpy/2.4.1/).

Depuis PowerShell à la racine du projet, créer les cinq fichiers fictifs de l’exemple :

```powershell
.\.venv\Scripts\python.exe examples/make_demo.py ".\local\demo-tutoriel"
.\scripts\gar-inventory.bat ".\local\demo-tutoriel" --output ".\local\demo-rapport"
```

Le générateur crée deux images 2D, une copie identique, un empilement RGB et un FITS avec primaire vide et extension image. Il n’utilise aucune observation personnelle. Les noms des dossiers sont des exemples ; s’ils existent déjà, choisir de nouveaux noms. Ni le générateur ni l’inventaire n’écrasent leurs sorties.

Le lanceur Windows utilise `.venv` si elle existe, sinon le Python disponible. La commande équivalente depuis les sources est :

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
.\.venv\Scripts\python.exe -m gar inventory ".\local\demo-tutoriel" --output ".\local\demo-rapport-02"
```

Pour vos archives, remplacer la source par leur dossier et garder la sortie dans `local/`, hors des archives. Le calcul SHA-256 lit chaque fichier entier ; les images ne sont pas chargées en mémoire. Un rapport peut contenir des chemins, dates et coordonnées : il reste local.

## 3. Comprendre les résultats

Le lancement synthétique a produit :

```text
5 fichiers, 6 HDU, 1 doublon(s).
```

![Graphique tiré du manifeste réel des cinq FITS synthétiques](images/exemple-inventaire.png)

*Illustration PNG produite à partir des comptages du manifeste avec Matplotlib, puis vérifiée visuellement. Le module produit aussi son [graphique SVG réel](images/exemple-inventaire.svg). Ces figures utilisent les données fictives de `examples/make_demo.py`, pas l’archive de l’utilisateur. Matplotlib n’est pas nécessaire à l’inventaire.*

La primaire vide et son extension sont deux HDU : cela explique les six HDU pour cinq fichiers. Les quatre images 2D comprennent la copie et l’extension ; le graphique compte les occurrences, pas seulement les images uniques. Le doublon est identifié par l’empreinte complète ; il n’est ni supprimé ni déplacé.

Ouvrir les produits dans le dossier de sortie :

- `report.md` : synthèse et limites ; `summary.svg` : graphique.
- `inventory.csv` : une ligne par HDU, lisible dans un tableur ; certains textes sont protégés contre l’interprétation comme formules.
- `manifest.json` : document de référence, avec empreintes, chaque HDU, métadonnées sélectionnées, commentaires, provenance et incidents.

Une date brute sans convention confirmée n’est pas un temps de milieu de pose. Une présence de `CTYPE1`/`CTYPE2` n’est pas une validation WCS. Un mot-clé Bayer sur un empilement RGB ne rend pas cette image mosaïquée. Lire le [contrat 1.0](CONTRAT-INVENTAIRE.md) avant d’exploiter les colonnes.

## 4. Vérifier et connaître les limites

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

L’inventaire est couvert par **25 cas** : préservation des octets, absence de chargement des pixels, types entiers avec `BZERO`, primaire vide et extensions, absence d’héritage implicite, doublons, gzip et compression en tuiles, fichiers invalides/tronqués, Bayer sur RGB, sorties dangereuses, dossiers vides, accès refusé, modification pendant lecture, liens/jonctions, CSV/JSON, valeurs non finies et appels Windows avec espaces et accents. Les séances ajoutent 42 cas, le diagnostic temporel 33, le diagnostic WCS 36, les copies vérifiées 11, la comparaison stellaire neuf, le recalage 21, le contrôle Gaia des poses 20, la préparation temporelle 26, le prototype de mobiles 18, le banc de limites 19, la chaîne recalage/mobiles 17, les contrôles spatiaux 20 et la préparation de série 19, soit **316 tests réussis au total**.

Les tests ont révélé un problème de guillemets dans l’appel de test du lanceur Windows ; cet appel a été corrigé puis la suite relancée avec succès. Dans l’environnement de travail contrôlé, les tests de jonctions et de permissions ont nécessité une exécution avec accès au dossier temporaire ; cela ne démontre pas une exigence d’administrateur de l’application. La distribution autonome sur compte standard reste à valider.

Le pilote réel a été traité séparément : toutes ses empreintes indépendantes sont identiques avant inventaire, dans le manifeste et après inventaire. Les preuves détaillées restent dans `local/` : aucune image réelle, coordonnée ni liste privée de fichiers n’entre dans ce tutoriel public. Ce pilote a été exécuté avec l’environnement déjà installé ; la suite complète a ensuite été vérifiée dans l’environnement isolé corrigé. La création du paquet modifiable, la commande `gar --version` et la cohérence des dépendances (`pip check`) ont aussi été contrôlées.

Le succès des tests d’inventaire ne prouve ni l’exactitude de l’horloge, ni la validité d’une WCS, ni la qualité photométrique des pixels. Le regroupement indicatif est disponible avec la commande séparée décrite ci-dessous ; l’alignement, les détections, les courbes de lumière et les exports scientifiques restent à développer. Le verrouillage complet des dépendances, leur audit de redistribution et le paquet portable restent ouverts.

## 5. Retenir une méthode de travail pour la suite

Pour chaque nouveau lot : planifier les sous-étapes, compléter `ROADMAP.md`, faire un commit du plan, implémenter, tester, enrichir ce tutoriel avec des visuels vérifiables et actualiser les autres Markdown. Faire ensuite un commit de réalisation. Une publication GitHub est une action distincte ; les rapports personnels demeurent exclus de Git.

## 6. Regrouper les poses en séances candidates

Le plan S1 à S9 a été enregistré dans **`1523035` avant le développement**. Les commits du lot précédent, `6c79043` et `de15e8f`, ont été publiés sur GitHub avant ce nouveau lot. La commande `gar sessions` utilise uniquement le manifeste déjà enregistré sur l’ordinateur. Elle ne déplace aucun fichier et ne crée ni rapport, ni cache, ni dossier sur la clé USB ou un autre support d’observation.

Elle sépare les cibles, filtres, configurations, dossiers et dates déclarées, puis les interruptions dépassant le seuil. Elle conserve les heures brutes, sans attribuer UTC ou un fuseau à un champ inconnu. Les empilements, copies binaires et dates inutilisables deviennent des exclusions explicites.

### Produire un exemple public sans observations personnelles

Les dossiers ci-dessous doivent être nouveaux ; remplacer leur nom s’ils existent déjà :

```powershell
.\.venv\Scripts\python.exe examples/make_sessions_demo.py ".\local\demo-seances-input"
.\scripts\gar-inventory.bat ".\local\demo-seances-input" --output ".\local\demo-seances-inventory"
.\scripts\gar-sessions.bat ".\local\demo-seances-inventory\manifest.json" --output ".\local\demo-seances-report"
```

Le premier générateur crée neuf FITS fictifs : six poses avec des cibles, filtres, dates et interruptions variés, une pose sans date, une copie et un empilement. L’inventaire produit réellement le manifeste consommé par le regroupement. Le résultat vérifié est :

```text
5 séance(s) candidate(s), 6 HDU retenues, 3 exclues.
```

![Cinq groupes réellement calculés sur les observations synthétiques](images/exemple-seances.png)

*Illustration PNG produite avec Matplotlib à partir du résultat réel de l’exemple synthétique, puis vérifiée visuellement. Le module produit aussi son [graphique SVG](images/exemple-seances.svg). Les dates et cibles de cette illustration sont fictives ; ce n’est pas une capture d’écran.*

Les deux premières poses du champ A restent ensemble. Le champ B et le filtre LP forment des groupes distincts. L’interruption de près d’une heure puis le changement de date créent encore deux groupes. La copie binaire, l’empilement et la pose sans date sont exclus. La commande retourne **`2`** pour inviter à examiner ces trois exclusions attendues ; cela ne signifie pas que les rapports n’ont pas été produits.

### Examiner et ajuster le résultat

Ouvrir `report.md`, `sessions.csv` et `sessions.json` dans la sortie. Le JSON conserve chaque membre et chaque motif d’exclusion ; le CSV résume les groupes. `sessions.svg` donne le nombre de HDU par groupe dans l’ordre du JSON, jusqu’à 30 groupes.

Pour essayer un seuil de séparation de 15 minutes sur le même manifeste :

```powershell
.\scripts\gar-sessions.bat ".\local\demo-seances-inventory\manifest.json" --gap-seconds 900 --output ".\local\demo-seances-seuil-900"
```

La couverture temporelle est l’écart entre premier et dernier horodatages, sans ajouter le temps de pose final. La somme des expositions est une autre valeur. Si une durée manque, le total reste `null` ; la somme partielle connue est conservée à part. Des horodatages identiques sur des HDU différentes sont signalés pour revue, sans fusion arbitraire.

### Vérifications et précautions

Les 42 nouveaux cas couvrent les changements de configuration, dates, dossiers, interruptions et seuils, les doublons, extensions, durées inconnues, dates non prises en charge, manifestes incorrects, destinations refusées et l’appel Windows. Un test interdit explicitement toute ouverture de FITS pendant `sessions`. Les tests du lot précédent restent exécutés, soit 67 cas réussis.

Le pilote a été vérifié sur son **manifeste local uniquement** : tous les membres retenus se réconcilient avec l’inventaire, sans perte ni doublon, et l’empreinte du manifeste est inchangée. Les détails restent privés. Des variations de `SITELAT`/`SITELONG` peuvent créer plusieurs groupes : cela ne prouve pas un déplacement réel du télescope. Le regroupement utilise les valeurs exactes et ne corrige pas implicitement une position GPS.

Le découpage à minuit peut diviser une véritable séance. Les dates seules, suffixes de fuseau, secondes intercalaires et fractions de seconde de plus de six décimales sont explicitement non prises en charge par ce premier parseur, plutôt que converties ou arrondies silencieusement. Ce sont des limites de regroupement, pas une validation scientifique des heures. Voir le [contrat des séances candidates](CONTRAT-SEANCES.md).

## 7. Diagnostiquer les horodatages sans certifier l’horloge

Le lot T1 à T9 a été planifié dans le commit **`e21a5e8` avant le développement**. Il utilise uniquement les manifestes locaux, sans rouvrir les FITS ni créer quoi que ce soit sur le support externe. Le diagnostic distingue le standard, les déclarations de l’en-tête et les preuves instrumentales encore manquantes. Ses [références et limites](CONTRAT-HORODATAGES.md) expliquent cette distinction.

### Reproduire un cas fictif avec des anomalies connues

Choisir des noms de dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_timing_demo.py ".\local\demo-timing-input"
.\scripts\gar-inventory.bat ".\local\demo-timing-input" --output ".\local\demo-timing-inventory"
.\scripts\gar-timing.bat ".\local\demo-timing-inventory\manifest.json" --output ".\local\demo-timing-report"
```

Le générateur crée onze petits FITS fictifs : neuf images individuelles, une copie et un empilement. Il introduit volontairement une date absente, une date sans heure, une seconde intercalaire non prise en charge, un conflit de durées, une interruption, une date dupliquée et un intervalle court. Une des poses déclare UTC et un début de pose ; cela ne constitue pas une mesure de son exactitude.

Résultat réellement produit et vérifié :

```text
10 HDU candidates, 6 retenues pour cadence, 0 heure scientifiquement qualifiée.
```

![Diagnostic réel des horodatages fictifs et absence de qualification d’horloge](images/exemple-horodatages.png)

*Illustration PNG produite avec Matplotlib à partir du résultat synthétique, puis vérifiée visuellement. Le module produit aussi ce [graphique SVG](images/exemple-horodatages.svg). Ce n’est pas une capture d’écran ni une mesure des archives personnelles. Les barres représentent des contrôles qui se recouvrent ; elles ne s’additionnent pas.*

L’exemple donne trois dates inutilisables dans ce parseur, un conflit de durée, une interruption, un intervalle court et une date dupliquée. Les six poses retenues servent seulement au diagnostic de cadence. La copie et l’empilement n’augmentent pas artificiellement cette cadence. Le programme reste incapable de certifier une horloge fictive simplement parce qu’elle écrit six décimales.

### Lire les résultats

Ouvrir `report.md`, `timing.csv`, `timing.json` et `timing.svg` dans le dossier de sortie. Le JSON conserve les statuts, commentaires, séquences et intervalles. Le CSV présente les champs principaux et protège les textes interprétables comme formules. Le SHA-256 du manifeste permet de vérifier quelle entrée a été analysée.

`written_quantum_seconds` décrit le pas écrit, **pas une incertitude mesurée**. `clock_accuracy_seconds` reste inconnu ; `mid_exposure_utc` reste vide et `time_validated` faux. Les indications normatives sont séparées de `timesys_declared` ; aucun fuseau ni milieu de pose n’est appliqué automatiquement. Le commentaire « Image created time » ne prouve pas à lui seul le début ou la fin d’une pose.

La commande retourne **`2`** après production des rapports pour rappeler la non-qualification scientifique, même sans anomalie. Le code `1` reste réservé aux erreurs d’entrée, de paramètres ou d’écriture. Il n’existe pas d’option pour transformer un commentaire ou une cadence régulière en certification.

Pour modifier le seuil d’interruption sans relire les observations :

```powershell
.\scripts\gar-timing.bat ".\local\demo-timing-inventory\manifest.json" --gap-seconds 900 --output ".\local\demo-timing-seuil-900"
```

### Vérifier et interpréter la conclusion

La suite complète passe **100 tests**. Les 33 nouveaux cas vérifient notamment la séparation entre résolution et exactitude, les échelles déclarées, commentaires, formes non prises en charge, durées contradictoires, doublons, interruptions et frontières de comparaison. Ils couvrent aussi les cartes brutes mal formées, les chemins répétés dans un manifeste, la protection des sorties et l’appel Windows. Un contrôle interdit explicitement toute ouverture de FITS pendant cette commande.

Le manifeste privé du pilote est inchangé et ses identifiants sont tous réconciliés. Aucune observation externe n’a été rouverte. Le diagnostic n’a pas relevé d’anomalie dans les séquences comparées, mais les informations disponibles ne suffisent pas à qualifier les heures. Les valeurs et rapports personnels demeurent locaux.

Les sources officielles consultées n’ont pas permis de confirmer une convention et une borne d’erreur applicables à ce firmware. Pour avancer, il faudra une description instrumentale applicable ou une comparaison indépendante de synchronisation et de déclenchement, avec incertitude. Cette preuve ne peut pas être remplacée par les noms de fichiers, les heures de modification Windows ou une longue série régulière. Les champs non sélectionnés par l’inventaire ne sont pas déclarés absents des FITS.

## 8. Préparer des propositions à la communauté Seestar

À la demande du fondateur, une [note autonome de propositions FITS](PROPOSITIONS-SEESTAR-S50.md) a été préparée pour qu’il puisse la partager lui-même. Le plan documentaire a été enregistré dans `2f3302c` avant la rédaction finale.

La préparation a consisté à vérifier les constats dans les rapports locaux existants, consulter les références officielles FITS, Siril et AAVSO, puis séparer les faits limités à l’échantillon, les champs non collectés et les suggestions d’amélioration. Aucun FITS de la clé USB n’a été rouvert ni modifié. La note ne contient ni coordonnées, ni identifiants d’instrument, ni dates d’observation personnelles.

![Priorités conceptuelles des propositions communautaires](images/priorites-seestar.png)

*Schéma de synthèse créé pour la note ; ce n’est ni une capture d’écran ni un résultat de test du télescope.*

Les demandes prioritaires portent sur un dictionnaire versionné, la datation et les traitements appliqués aux pixels. Les autres propositions concernent Bayer/RGB, filtres, WCS par pose, empilements, incertitudes et intégrité. Chaque proposition est assortie d’un bénéfice et d’un moyen de vérification ; aucune acceptation automatique de données scientifiques n’est promise.

Les liens, avis de confidentialité et illustrations ont été vérifiés. Aucun code applicatif n’est modifié par ce travail documentaire ; la suite de 100 tests du logiciel n’a pas besoin d’être relancée pour cette note. L’envoi à la communauté reste l’action du fondateur.

### Ajouter la version anglaise

À la demande du fondateur, la [traduction anglaise complète](SEESTAR-S50-FITS-RECOMMENDATIONS.en.md) a été ajoutée après le plan `76c7e56`. Elle conserve les huit propositions, leurs limites, les références et la distinction entre constats et demandes. Le français reste disponible ; les deux versions se renvoient l’une à l’autre.

![English conceptual summary of the recommendations](images/seestar-priorities.en.png)

*Illustration traduite, vérifiée visuellement ; schéma conceptuel, pas une mesure ou une capture d’écran.*

La vérification porte sur la fidélité de la traduction, les mots-clés FITS inchangés, les liens et la lisibilité des images PNG/SVG. Aucun code applicatif ni donnée d’observation ne change. La traduction est enregistrée dans un commit documentaire local pour relecture et partage par le fondateur.

## 9. Diagnostiquer les informations WCS conservées

Le lot W1 à W9 a été enregistré dans **`a7044f1` avant le code**. Les notes communautaires française et anglaise ont été publiées avant ce nouveau lot. Le travail WCS, repris le 16 novembre 2026 après une interruption d’exécution des tests, utilise uniquement les manifestes locaux. Aucun FITS du support externe n’est rouvert, déplacé ou modifié ; aucun fichier n’y est créé.

### Comprendre la limite de la collecte

Le manifeste 1.0 ne capture pas toutes les unités, distorsions, matrices alternatives et informations de référentiel. Le diagnostic ne fabrique donc pas de transformation pixels-vers-ciel avec des valeurs implicites. Une matrice CD numériquement cohérente reste distincte d’une solution astrométrique vérifiée sur des étoiles. Les RA/DEC de pointage ne sont pas assimilées à une WCS.

### Reproduire l’exemple public

Choisir des dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_wcs_demo.py ".\local\demo-wcs-input"
.\scripts\gar-inventory.bat ".\local\demo-wcs-input" --output ".\local\demo-wcs-inventory"
.\scripts\gar-wcs.bat ".\local\demo-wcs-inventory\manifest.json" --output ".\local\demo-wcs-report"
```

Le générateur crée huit petits FITS fictifs avec pointage seul, axes incomplets, bloc CD cohérent, matrice singulière, déclaration SIP, paramètre manquant, copie et primaire vide avec extension image. L’inventaire produit le manifeste réellement utilisé par le diagnostic. Certaines informations présentes dans ces FITS fictifs, notamment unités et coefficients SIP, ne sont pas collectées par l’inventaire actuel : l’exemple illustre cette perte de contexte, sans déclarer les champs absents des fichiers.

Résultat vérifié :

```text
8 fichiers, 9 HDU, 1 doublon(s).
9 HDU examinées, 0 WCS scientifiquement validée.
```

![Catégories réellement produites sur le cas WCS synthétique](images/exemple-wcs.png)

*Illustration PNG produite avec Matplotlib à partir du résultat synthétique et vérifiée visuellement. Le module produit aussi ce [graphique SVG](images/exemple-wcs.svg). Les catégories sont exclusives et totalisent neuf HDU ; ce n’est pas une capture d’écran ni une mesure d’archives personnelles.*

Trois blocs linéaires passent les contrôles numériques limités ; ils restent dans la catégorie « contexte incomplet ». La copie, la primaire vide et les déclarations problématiques sont explicitement comptées. Une WCS partielle SIP n’est pas transformée en WCS simplifiée en supprimant sa distorsion.

### Lire les rapports

`wcs.json` conserve les paramètres observés, statuts, raisons et prochaine action indicative. `wcs.csv` est la vue de consultation, `wcs.svg` le graphique et `report.md` la synthèse. Le programme retourne **`2`** après production du diagnostic pour rappeler qu’aucune WCS n’est scientifiquement validée. Le code `1` indique une erreur d’entrée, de destination ou d’écriture.

Le seuil de conditionnement peut être modifié explicitement :

```powershell
.\scripts\gar-wcs.bat ".\local\demo-wcs-inventory\manifest.json" --max-condition 1000000000 --output ".\local\demo-wcs-seuil"
```

Ce seuil ne définit pas une précision angulaire. Un pixel de référence hors image peut être légitime ; une autre paramétrisation linéaire peut être valide même si ce module ne l’analyse pas. Les [statuts et limites](CONTRAT-WCS.md) doivent être lus avant toute exploitation des nombres.

### Vérifier et décider de la suite

Les **136 tests** passent, dont 36 nouveaux cas : absence de champs, pointage seul, axes inversés, paramètres invalides, matrices incomplètes/singulières/mal conditionnées, limites numériques extrêmes, SIP partiel, références hors image, unités de déclinaison observées ou inconnues, extensions, copies, protections et appel Windows. Un test interdit explicitement toute ouverture de FITS pendant le diagnostic.

Le manifeste privé du pilote reste inchangé et tous ses identifiants sont rapprochés. Ses champs d’axes primaires ne fournissent pas de WCS observable dans cette collecte ; cela ne tranche pas l’existence d’une solution ailleurs ou dans d’autres champs. Aucun catalogue, solveur ou pixel n’a été utilisé. Les détails privés restent dans `local/`.

L’installation modifiable de la version `0.4.0a1`, l’affichage de `gar --version`, l’aide de `gar wcs` et la cohérence des dépendances avec `pip check` ont aussi été vérifiés.

La suite scientifique demandera un contexte WCS complet et des copies locales d’images, puis une comparaison des étoiles à un catalogue ou une résolution si nécessaire. Elle fera l’objet d’un nouveau plan ; les archives d’origine restent intactes et les heures demeurent non qualifiées tant qu’aucune preuve temporelle indépendante n’est fournie.

## 10. Préparer un échantillon local et collecter les en-têtes complets

Plan préalable enregistré dans **`34930d0`**, le 16 novembre 2026. Le choix réel est limité à trois poses chronologiques et un empilement compatible, sélectionnés à partir des rapports locaux. La concordance cible/filtre/nombre ne constitue pas une preuve exacte d’appartenance des poses à l’empilement.

Le nouveau module ouvre chaque source uniquement en `rb`, puis vérifie les empreintes avant copie, sur la copie et après relecture source. Les trois poses ont aussi été rapprochées de leurs empreintes historiques. Les copies et tous les rapports restent dans `local/`, sans déplacement ni écriture sur la clé USB. Le programme lit ensuite les en-têtes **des copies**, sans réenregistrer les images.

### Reproduire sur des données fictives

Choisir trois dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_workset_demo.py ".\local\demo-workset-input"
.\.venv\Scripts\python.exe -m gar workset ".\local\demo-workset-input\selection.json" --output ".\local\demo-workset-report"
```

Le générateur réutilise le cas WCS synthétique et sélectionne trois fichiers fictifs : pointage seul, modèle céleste simple et modèle SIP. Le résultat vérifié est :

```text
3 copies vérifiées ; en-têtes complets collectés.
```

![Résultats réels de l’exemple synthétique de copie et capture complète](images/exemple-workset.png)

*Graphique produit depuis le rapport synthétique et vérifié visuellement. Aucun fichier ou renseignement personnel n’est illustré. Construire deux modèles ne démontre pas leur précision sur des étoiles.*

### Examiner la collecte complète

`copies/` contient les FITS identiques, `headers/` les représentations textuelles de chaque en-tête et `workset.json` les cartes complètes ordonnées, commentaires, empreintes et résultats de construction. Les champs historiquement non collectés, comme unités, coefficients de distorsion et informations de logiciel, deviennent consultables sans revenir aux originaux. Les textes sont des représentations Astropy ; les FITS copiés sont la référence exacte des octets.

Le modèle est essayé avec le contexte complet disponible dans les HDU locales, sans correction automatique (`fix=False`). Les unités normalisées ou valeurs par défaut de la bibliothèque ne sont pas confondues avec des déclarations écrites. Une information de logiciel ne prouve pas à elle seule la version exacte du firmware. Aucune précision d’horloge, coordonnée céleste ou mesure de résidu n’est inventée.

### Résultats et vérifications

Les **147 tests** passent, dont 11 nouveaux cas sur les copies, empreintes historiques erronées, différences de copie, source changée, jonctions, destinations refusées, extensions et conservation des cartes. Les premiers échecs étaient liés au nom réservé d’un utilitaire de test et à son contrôle d’arguments ; ils ont été corrigés avant toute copie réelle.

Sur l’échantillon privé autorisé, les quatre fichiers copiés sont identiques aux sources aux contrôles avant/après. Trois copies n’ont pas d’axes célestes primaires déclarés ; l’empilement permet la construction d’un modèle SIP, sans validation sur catalogue. Les rapports et cartes complets restent privés. L’horloge et l’exactitude astrométrique demeurent à qualifier.

Lire le [contrat de l’échantillon local](CONTRAT-WORKSET.md) pour les sélections, destinations et dossiers partiels en cas d’erreur. Ce lot n’ajoute pas de résolution astrométrique ni de transfert de WCS entre images.

L’installation modifiable de la version 0.5.0a1, `gar --version`, l’aide de `gar workset` et `pip check` ont été vérifiés. Seuls le code, les tests et illustrations fictives sont destinés à GitHub.

## 11. Comparer la WCS originale à des étoiles de référence

Le plan a été committé dans **`d349984`**, puis les paramètres de détection et de sélection ont été figés dans **`fe3b1c4`**, avant les mesures réelles. Les seuils exploratoires demandent au moins 30 associations, médiane ≤2″, percentile 95 ≤4″, au moins six cellules sur neuf et les quatre quadrants. Aucun de ces seuils n’est une norme de soumission scientifique.

### Préparer les références et préserver la confidentialité

Aucun catalogue adapté n’était disponible dans le dossier du projet. La première tentative d’acquisition a été bloquée avant exécution par le contrôle automatique, car la zone céleste provenait d’observations privées. Le fondateur a ensuite explicitement autorisé sa transmission à l’archive Gaia de l’ESA. Seules les coordonnées du champ et sa taille ont servi à extraire des données publiques ; aucune image, aucun en-tête et aucune position terrestre n’ont été envoyés.

L’extrait Gaia DR3, la requête et son empreinte sont conservés localement. L’analyse ultérieure est hors ligne. Les mouvements propres sont pris en compte à la date approximative de l’image, sans certifier son horloge. Le [contrat astrométrique](CONTRAT-ASTROMETRIE.md) précise les colonnes, l’époque et les limites.

### Reproduire un essai fictif complet

Après installation des nouvelles dépendances, choisir de nouveaux dossiers :

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
.\.venv\Scripts\python.exe examples/make_astrometry_demo.py ".\local\demo-astrometry-input"
.\.venv\Scripts\python.exe -m gar astrometry ".\local\demo-astrometry-input\workset\workset.json" --file-index 1 --catalog ".\local\demo-astrometry-input\catalog.csv" --output ".\local\demo-astrometry-report"
```

Le générateur crée 36 étoiles et un catalogue **entièrement fictifs**. Un biais de WCS connu de 0,5 seconde d’arc vers l’Est est injecté ; il ne doit pas être soustrait par l’outil de contrôle. Le résultat réellement obtenu est d’environ 0,501″ de médiane pour 36 associations, neuf cellules et quatre quadrants.

![Positions et résidus du cas synthétique avec biais connu de 0,5 seconde d’arc](images/exemple-astrometrie.png)

*Figure créée à partir du rapport synthétique et vérifiée visuellement ; aucune observation personnelle n’est affichée. Le biais injecté est toujours visible, car aucun nouveau modèle n’est ajusté. Le [SVG produit par l’application](images/exemple-astrometrie.svg) est également disponible.*

### Lire les diagnostics

Le programme calcule les positions célestes depuis la WCS originale, avec SIP lorsqu’il est présent. Les étoiles détectées et références sont sélectionnées avec les paramètres enregistrés, puis associées au plus proche de manière mutuelle et unique dans un rayon de 8″. Aucune source n’est retirée après association pour améliorer les résidus. Le rayon initial demeure une sélection : les erreurs dépassant ce rayon ne sont pas représentées par les seuls résidus.

`astrometry.json` contient critères, paramètres, effectifs de sélection, métriques, empreintes et provenance. `matches.csv` conserve les identifiants et résidus par étoile. `residuals.svg` montre les positions des associations et leurs écarts Est/Nord ; `report.md` rassemble les résultats et limites. Pour le pilote, un graphique PNG privé est conservé dans la sortie locale et n’est pas publié.

Les statistiques comprennent biais, RMS radial, médiane, percentile 95 et couverture. L’intervalle bootstrap de la médiane est conditionnel à cet échantillon ; il ne remplace pas une incertitude absolue par position ni un modèle complet des corrélations. L’indépendance par rapport aux étoiles qui auraient servi à construire la WCS initiale n’est pas établie. Les limites de distance/vitesse radiale, parallaxe, centroides et date approximative restent explicites.

### Vérifications et résultat du pilote

Les **156 tests** passent, dont neuf nouveaux cas : champ de géométrie connue, biais conservé, WCS incorrecte avec associations fortuites, faibles effectifs/couverture, associations uniques, absence de modification des entrées, colonnes manquantes, saturation et absence de connexion réseau pendant la comparaison. Un premier essai a révélé une incompatibilité de représentation des repères célestes ; la correction consiste à comparer les positions propagées dans un même repère ICRS, sans changer la WCS.

Sur l’empilement privé, les critères préenregistrés sont satisfaits et le SHA-256 est identique avant/après. Les valeurs détaillées, catalogue et images de contrôle restent privés. La conclusion est une **compatibilité géométrique exploratoire avec les références sélectionnées**, sans certification de soumission, sans qualification d’horloge et sans transfert automatique de WCS aux poses individuelles.

Code `0` : critères exploratoires satisfaits ; `2` : résultat produit mais critères non satisfaits ; `1` : analyse impossible. Une mauvaise WCS peut donner quelques associations fortuites, d’où les exigences d’effectif et de couverture, en plus des résidus.

L’installation modifiable 0.6.0a1, l’aide de la commande, `gar --version` et `pip check` ont été vérifiés. Les graphiques fictifs publics et réels privés ont été inspectés visuellement. Les grands résidus du pilote ne sont pas supprimés pour embellir la présentation.

## 12. Recaler trois poses locales avec un contrôle réservé

Plan enregistré dans **`6480df2` avant le code**, le 16 novembre 2026. Ce lot utilise exclusivement les quatre copies locales déjà vérifiées ; aucun accès à la clé USB, aucune nouvelle acquisition de catalogue. Les rapports réels, leurs coordonnées et en-têtes restent sous `local/`, ignoré par Git. Les exemples ci-dessous sont entièrement synthétiques.

### Reproduire le recalage fictif

À la racine du projet, choisir deux dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_registration_demo.py ".\local\demo-recalage-input"
.\.venv\Scripts\python.exe -m gar register ".\local\demo-recalage-input\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\demo-recalage-report"
```

Le générateur produit 180 étoiles aléatoires espacées, trois poses avec une réponse Bayer **fictive**, et une référence à trois plans. Les rotations injectées sont −12°, +3° et +18°, avec translations connues conservées dans `truth.json`. Les poses ne contiennent pas de WCS copiée. La moyenne de blocs 2×2 atténue la mosaïque de couleur ; les centres sont ramenés aux pixels natifs. Cette opération ne calibre ni les couleurs ni les flux.

Le programme réserve un quart des détections de chaque pose **avant** recherche de triangles et ajustement. Seules les autres détections servent à déterminer rotation et translation. Le modèle est ensuite gelé et les étoiles réservées sont associées à la référence pour mesurer les écarts. Les critères préalables demandent au moins 20 associations d’ajustement, 10 contrôles, médiane ≤0,75 pixel, P95 ≤1,5 pixel, six cellules sur neuf et les quatre quadrants.

Résultats réellement produits par cet exemple :

| Pose synthétique | Rotation retrouvée | Contrôles associés | Médiane (pixel) | P95 (pixel) | Cellules |
|---|---:|---:|---:|---:|---:|
| 1 | −11,9994° | 44 | 0,122 | 0,212 | 9/9 |
| 2 | +2,9982° | 45 | 0,105 | 0,338 | 9/9 |
| 3 | +18,0005° | 39 | 0,105 | 0,220 | 8/9 |

Les trois cas satisfont les critères. Ils démontrent le fonctionnement sur ces injections, sans garantir ces performances pour les observations réelles.

![Recalage réellement mesuré sur trois images synthétiques, avec étoiles réservées au contrôle](images/exemple-recalage.png)

*Figure calculée depuis le rapport synthétique et inspectée visuellement, pas une capture d’écran. À gauche : répartition spatiale et vecteurs de résidus amplifiés ×20 ; à droite : résidus de contrôle, avec nombre de points éventuellement hors cadre. Le cercle de 0,75 pixel est un repère, pas une obligation pour chaque étoile. Le [SVG directement produit](images/exemple-recalage.svg) est également disponible. Aucune observation personnelle n’est publiée.*

Le SVG ne nécessite aucun outil supplémentaire. Pour reproduire le PNG, utiliser un interpréteur disposant de Matplotlib (outil graphique facultatif, distinct des dépendances d’analyse) :

```powershell
python examples/plot_registration.py ".\local\demo-recalage-report\registration.json" ".\local\demo-recalage-report\registration.png" --synthetic
```

Ne passer `--synthetic` que pour des données effectivement fictives. Pour un rapport réel, l’omettre : le graphique indique alors son caractère privé et doit rester dans `local/`.

### Lire la composition et ses limites

`registration.json` contient modèles, paramètres, indices de détections réservées, effectifs associés/non associés, empreintes et provenance. `matches.csv` sépare ajustement et contrôle. `registration.svg` et `report.md` présentent les résultats par pose ; une pose en échec reste explicitement signalée. Codes : `0` pour tous les critères satisfaits, `2` pour un rapport avec échec, `1` pour une analyse impossible.

La transformation explicite est `p_reference = R @ p_pose + t`, puis la WCS céleste originale de la référence, avec SIP. Aucune réflexion, échelle libre ou déformation n’est ajustée ; aucun FITS n’est réécrit. Le programme ne copie pas la WCS de l’empilement dans les en-têtes des poses. Pour utiliser une composition acceptée depuis Python :

```python
import json
from gar.registration import composed_sky
with open("local/demo-recalage-report/registration.json", encoding="utf-8") as stream:
    report = json.load(stream)
position = composed_sky(report["frames"][0], 384, 384)
print(position)
```

Les entrées sont x, y en pixels natifs d’origine zéro. Les modèles refusés et points hors du recouvrement sont bloqués. L’erreur de référence reste héritée ; le contrôle réservé à l’ajustement ne démontre pas l’indépendance des images par rapport à l’empilement. L’association à 3 pixels sélectionne les résidus observables, même sans retrait après association. Le [contrat de recalage](CONTRAT-RECALAGE.md) détaille les triangles, sélections, distorsions prises en charge et limites.

### Vérifications et essai privé

Les **177 tests passent**, dont 21 nouveaux cas : rotations positives/négatives jusqu’à 145°, perturbation des seules étoiles réservées sans effet sur le modèle, échecs de réflexion/champ distinct/faible effectif/couverture, mosaïque Bayer fictive, saturation, préservation des pixels et empreintes, refus des chemins externes avant sondage, absence de réseau, sorties et conservation de la distorsion SIP dans la composition.

Les trois copies réelles satisfont séparément les critères préenregistrés ; les quatre empreintes sont inchangées et les cartes de résidus ont été inspectées localement. Les nombres, positions, modèles et illustrations du champ réel restent privés. Aucun seuil n’a été assoupli après lecture des résultats. L’installation modifiable 0.7.0a1, l’aide `gar register`, la version et la cohérence des dépendances sont vérifiées avant livraison.

Les contrôles de recalage ne remplacent ni un budget d’erreur astrométrique absolue ni une qualification d’horloge. Les prochaines mesures de mobiles ou de flux nécessiteront leurs propres plans, tests et critères. Aucune vitesse, soumission scientifique ou précision UTC n’est annoncée.

## 13. Comparer les trois poses à Gaia, sans réajuster les modèles

Le plan **`93c13cb`** fixe les sous-étapes et critères avant code et mesure réelle. Les entrées réelles sont exclusivement les copies, le recalage gelé et le catalogue déjà locaux. Aucun accès USB, aucune nouvelle requête réseau. Les coordonnées du champ, les en-têtes et rapports réels restent privés sous `local/` ; les illustrations publiques ci-dessous sont synthétiques.

### Reproduire la chaîne sur des données fictives

Avec les dépendances installées, choisir trois dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_gaia_frames_demo.py ".\local\demo-gaia-poses-input"
.\.venv\Scripts\python.exe -m gar register ".\local\demo-gaia-poses-input\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\demo-gaia-poses-recalage"
.\.venv\Scripts\python.exe -m gar gaia-frames ".\local\demo-gaia-poses-input\workset.json" --registration ".\local\demo-gaia-poses-recalage\registration.json" --catalog ".\local\demo-gaia-poses-input\catalog.csv" --output ".\local\demo-gaia-poses-report"
```

Le générateur produit trois poses Bayer fictives, une référence et un catalogue de forme Gaia, **sans observation Gaia réelle ni téléchargement**. Le catalogue décrit les positions vraies ; la WCS de référence reçoit un biais connu de 0,5″ vers l’Est avant le recalage. Les copies fictives reçoivent une date déclarée pour permettre la propagation des références. Les poses restent sans WCS copiée dans leurs en-têtes.

Le recalage doit d’abord conserver un quart des détections à l’écart de l’ajustement. La comparaison Gaia reproduit cette partition et utilise la composition déjà calculée, sans nouvel ajustement. Tous les seuils restent ceux du plan : ≥20 associations réservées, médiane ≤2″, P95 ≤4″, six cellules et quatre quadrants. Les seuils temporels et de soumission scientifique ne sont pas définis par ce contrôle.

Résultats réellement obtenus sur cet exemple :

| Pose fictive | Contrôles associés | Médiane (″) | P95 (″) | Biais Est (″) | Cellules |
|---|---:|---:|---:|---:|---:|
| 1 | 44 | 0,510 | 0,775 | +0,517 | 9/9 |
| 2 | 45 | 0,502 | 0,774 | +0,492 | 9/9 |
| 3 | 39 | 0,463 | 0,773 | +0,456 | 8/9 |

Les trois cas satisfont les critères et le biais injecté reste visible. Les écarts entre poses reflètent notamment les centroïdes et les échantillons de contrôle différents ; ils ne démontrent pas un mouvement réel.

![Comparaison réellement calculée sur trois poses synthétiques et un catalogue fictif, sans correction du biais](images/exemple-gaia-poses.png)

*Graphique issu du JSON synthétique, inspecté visuellement ; ce n’est pas une capture d’écran. À gauche, les associations du bilan secondaire sont grises et les contrôles réservés colorés. À droite, tous les résidus de contrôle sont représentés avec la même échelle entre poses ; le biais vers l’Est n’a pas été soustrait. Les couleurs indiquent ≤2″, ≤4″ ou au-delà ; les seuils portent sur médiane/P95, pas sur chaque point. Le [SVG applicatif](images/exemple-gaia-poses.svg) est disponible sans dépendance graphique supplémentaire.*

Pour reproduire le PNG avec un interpréteur disposant de Matplotlib, facultatif :

```powershell
python examples/plot_gaia_frames.py ".\local\demo-gaia-poses-report\gaia-frames.json" ".\local\demo-gaia-poses-report\gaia-frames.png" --synthetic
```

Omettre `--synthetic` pour des observations réelles et conserver leur figure dans `local/`. Les SVG ne nécessitent pas Matplotlib.

### Comprendre les populations et les sorties

Le contrôle porte sur **toutes les détections réservées dans le recouvrement**, y compris celles qui n’avaient pas trouvé de correspondance dans l’empilement. Le nombre d’associations Gaia peut donc dépasser le nombre du contrôle pose/empilement, sans ajout d’étoiles d’ajustement au verdict. Les points hors recouvrement et les détections non associées sont comptés séparément.

`gaia-frames.json` distingue `control` (verdict principal) de `all_diagnostic` (bilan secondaire incluant les étoiles d’ajustement, sans verdict). Il conserve les critères, associations, résidus Est/Nord, séparations sphériques, biais, RMS, médiane/P95, intervalle bootstrap conditionnel, références partagées, SHA-256 et provenance. Les deux échantillons du CSV se chevauchent : ne pas additionner leurs lignes. `gaia-frames.svg` et `report.md` présentent le contrôle principal par pose.

La sélection Gaia conserve G 9–17,5, RUWE <1,4, mouvements propres disponibles et isolation 16″ ; l’époque est midi TCB de la date calendaire approximative de la pose. L’association est mutuelle et unique à 8″. Aucun modèle ni biais n’est réajusté, aucun grand résidu n’est retiré après association ; **le rayon sélectionne toutefois les erreurs observables**. Les références sont limitées au recouvrement avec une marge de 10 pixels dans les deux images. Lire le [contrat Gaia des poses](CONTRAT-GAIA-POSES.md) pour les contrôles de provenance et limites.

Codes de retour : `0` si toutes les poses satisfont les critères principaux ; `2` si le rapport contient un échec ; `1` si la comparaison est impossible ou incohérente. Un effectif insuffisant reste un échec, sans abaisser le seuil après lecture du résultat.

### Vérifications et contrôle privé

Les **197 tests passent**, dont 20 nouveaux cas : biais injecté conservé, étoiles d’ajustement exclues du verdict, mauvaise composition, champ incorrect, faible effectif/couverture, mouvement propre connu, distorsion SIP et passage à zéro en ascension droite, catalogue incomplet ou identifiants dupliqués, provenance/partition/centroïdes/WCS incohérents, absence de réseau et de nouvel ajustement, préservation des entrées et recalage préalablement refusé. La sélection et la propagation Gaia sont mises en commun avec `gar astrometry`, dont les tests sont conservés.

Commande de vérification depuis l’environnement installé :

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp="local/pytest-gaia-poses-verification"
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe gaia-frames --help
.\.venv\Scripts\python.exe -m pip check
```

Choisir un dossier de tests neuf : pytest peut nettoyer son dossier temporaire. L’installation modifiable 0.8.0a1, l’aide et les dépendances sont vérifiées avant livraison. Les entrées du pilote réel restent inchangées ; les trois poses satisfont séparément les critères fixés et leurs cartes sont inspectées localement. Les valeurs détaillées, modèles et images du champ restent privés ; seules les données fictives sont illustrées publiquement.

Des références sont communes aux poses. Leur présence dans Gaia ne prouve pas leur indépendance par rapport au solveur initial de l’empilement. Les résultats ne fournissent ni budget d’erreur absolue complet, ni qualification de l’horloge, ni certification MPC. Le bootstrap de la médiane n’est pas l’incertitude absolue de chaque position. La qualification temporelle reste nécessaire avant une future mesure de vitesse d’objet mobile.

## 14. Mettre à jour GitHub et vérifier la publication

Actualisation documentaire planifiée dans **`835eac9`**. Avant cette mise à jour, la présence de la réalisation applicative `9bcf431` sur `main` a été vérifiée directement via GitHub. Le code, les 197 tests du lot 0.8 et les mesures ne sont pas modifiés ici. Le travail complète les accès aux exemples illustrés et corrige les anciens statuts documentaires. Aucun accès USB, aucune réouverture des observations et aucune publication des rapports réels.

![Schéma conceptuel : du plan de documentation au commit publié et vérifié, avec données privées conservées localement](images/publication-github.png)

*Schéma de procédure, sans capture d’écran ni résultat scientifique. Le [SVG](images/publication-github.svg) est aussi disponible. Les figures de résultats visibles dans les sections précédentes proviennent des exemples synthétiques réellement calculés.*

### Examiner les fichiers à publier

Depuis la racine du dépôt, examiner l’état et les différences :

```powershell
git status --short
git diff --stat
git diff --check
```

Le dernier contrôle vérifie les espaces et fins de ligne, pas la confidentialité. Lire les différences et vérifier que les données, en-têtes, coordonnées, chemins et rapports réels restent exclus de Git. Ne pas ajouter tout `local/` ; `.gitignore` ne retire pas une donnée déjà suivie. Pour ce lot documentaire, vérifier les liens Markdown, le XML des SVG et l’affichage des PNG ; les 197 tests sont ceux du lot applicatif précédent, sans nouvelle qualification scientifique.

### Enregistrer puis envoyer les fichiers relus

Exemple pour cette mise à jour, avec une sélection explicite :

```powershell
git add README.md GOVERNANCE.md ROADMAP.md docs/DOSSIER-LANCEMENT.md docs/TUTORIEL.md docs/images/publication-github.png docs/images/publication-github.svg
git diff --cached --check
git diff --cached --stat
git commit -m "docs: actualiser le tutoriel illustre et le statut alpha 0.8"
git push origin main
```

Arrêter à chaque erreur et en résoudre la cause avant l’étape suivante. L’authentification relève de Git/GitHub ; aucun jeton n’est copié dans les documents ou commandes publiées. Si d’autres changements distants sont signalés, les examiner avant de synchroniser ; ne pas utiliser un envoi forcé pour les remplacer.

### Confirmer la publication distante

```powershell
git rev-parse HEAD
git ls-remote origin refs/heads/main
git status --short
```

Après un envoi réussi, les deux premières commandes doivent indiquer le même identifiant de commit pour ce lot. Un état local propre ne prouve pas à lui seul la publication. Vérifier également sur [GitHub](https://github.com/steveprudhomme/gnu-astrophotography-recycle) les documents et illustrations attendus. La publication de fichiers dans `main` ne crée ni version GitHub Releases, ni paquet PyPI, ni logiciel portable certifié.

## 15. Préparer la qualification des horodatages sur les copies locales

Plan préalable **`a157beb`**, enregistré avant code et examen des copies. Ce lot complète le diagnostic du manifeste partiel par une lecture des **en-têtes complets des copies déjà vérifiées**. Aucun accès USB, aucune ouverture des sources historiques, aucun pixel chargé et aucune mesure instrumentale. Le résultat est un dossier de préparation, pas un certificat d’horloge.

### Produire un dossier fictif complet

Choisir deux dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_time_evidence_demo.py ".\local\demo-preuves-temps-input"
.\.venv\Scripts\python.exe -m gar time-evidence ".\local\demo-preuves-temps-input\workset.json" --output ".\local\demo-preuves-temps-report"
$LASTEXITCODE
```

Le dernier résultat attendu est **2** : le dossier est produit mais l’heure reste non qualifiée. Ce code ne signifie pas que l’installation a échoué. Le code 1 indique au contraire une entrée ou une analyse impossible. Le générateur crée directement quatre FITS synthétiques sous `local/` ; il ne copie aucune source externe.

| Fichier fictif | Cas injecté | Résultat préparatoire attendu et obtenu |
|---|---|---|
| 1 | Date de création lisible, échelle et début/fin absents | Informations insuffisantes, précision réelle inconnue |
| 2 | Début/fin, UTC, unité, firmware fictif et erreurs déclarées | Déclarations riches ; aucune preuve indépendante, heure non qualifiée |
| 3 | DATE-OBS dupliquée, fin avant début, durées divergentes, erreur négative | Ambiguïtés et contradictions conservées dans les alertes |
| 4 | Cube de trois plans et compteur d’empilement | Séparé des poses individuelles, aucune heure moyenne supposée |

Résumé réellement produit : quatre fichiers/HDU, trois candidates individuelles, deux `DATE-OBS` lisibles non dupliquées, deux paires début/fin lisibles, deux échelles déclarées et **zéro HDU qualifiée**. Huit exigences de preuve sont à compléter. Une paire lisible peut être contradictoire : la barre « début et fin lisibles » inclut ici le cas 3 et ne signifie pas un intervalle valide.

![Comptages réellement produits sur le dossier synthétique, avec déclarations présentes et aucune horloge qualifiée](images/exemple-preuves-temps.png)

*Figure calculée depuis le JSON fictif et inspectée visuellement ; aucune capture d’écran ni observation personnelle. Les barres se recouvrent et ne doivent pas être additionnées. Ce ne sont pas des scores de confiance. Le [SVG applicatif](images/exemple-preuves-temps.svg) est également disponible.*

Pour reproduire le PNG avec un interpréteur disposant de Matplotlib, facultatif :

```powershell
python examples/plot_time_evidence.py ".\local\demo-preuves-temps-report\time-evidence.json" ".\local\demo-preuves-temps-report\time-evidence.png" --synthetic
```

Omettre `--synthetic` pour un dossier réel et garder sa figure dans `local/`. Le SVG applicatif n’a pas besoin de Matplotlib.

### Lire les six produits et leurs limites

- `time-evidence.json` : cartes, commentaires, doublons, absences dans la liste sélectionnée, diagnostics par HDU, empreintes et provenance.
- `cards.csv` : cartes sélectionnées avec index et textes protégés contre les formules de tableur ; le JSON garde les valeurs originales.
- `time-evidence.svg` et `report.md` : comptages et points à examiner, avec maintien de la non-qualification.
- `evidence-template.json` : canevas de huit exigences, configuration, protocole, incertitudes et résultats encore inconnus.
- `measurement-plan.md` : étapes de mesure à préparer, avec lien vers le protocole détaillé.

Le programme distingue déclarations et preuves. Il ne déduit pas le firmware exact de `PROGRAM`, ne remplace pas une échelle absente par UTC pour convertir les dates et ne transforme pas des décimales écrites en précision réelle. Les coordonnées numériques JD/MJD et origines sont conservées sans interprétation. Les extensions ne reçoivent pas silencieusement les informations du primaire.

Une différence début/fin est uniquement calendaire et naïve ; elle ne constitue pas un temps physique écoulé certifié. La comparaison avec `TELAPSE` exige une unité seconde explicitement déclarée. Les écarts de durées ou erreurs négatives sont signalés sans conclure à une panne de l’instrument. `DATE-AVG` n’est pas automatiquement un milieu arithmétique d’exposition. Le [contrat des preuves temporelles](CONTRAT-PREUVES-TEMPS.md) fixe précisément ces limites.

### Préparer les preuves indépendantes

![Schéma conceptuel des relations à mesurer entre référence indépendante, événement physique, exposition et horodatage](images/schema-qualification-temps.png)

*Schéma d’un essai futur, sans délai, instant ou mesure réelle représenté ; les flèches désignent des relations à caractériser. [Version SVG](images/schema-qualification-temps.svg).*

Le [protocole préparatoire](PROTOCOLE-QUALIFICATION-TEMPS.md) demande de fixer l’usage et les critères avant essai, caractériser une référence indépendante traçable, dater les événements réellement émis/observés, mesurer début/fin, décalage, dérive, dispersion et durée, puis construire un budget avec dépendances et incertitudes. Les 30 répétitions proposées par configuration sont un choix de planification à adapter et préenregistrer, pas une norme de certification.

Le canevas doit être complété et revu séparément. La commande ne l’ingère pas et n’approuve aucune mesure, même si quelqu’un remplit ses champs. Le rattachement aux archives anciennes doit être démontré avec des éléments applicables à leur configuration et à leur époque. Un essai futur ne les qualifie pas rétroactivement ; les statuts temporels et d’export restent faux, et aucun milieu de pose UTC ou vitesse scientifique n’est produit.

### Vérifications et dossier privé

Les **223 tests passent**, dont 26 nouveaux cas : déclarations riches sans qualification, dates hors du sous-ensemble pris en charge, doublons, ordre début/fin, unités et erreurs, firmware non déduit de PROGRAM, distinction pose/cube/table/extension, intégrité, sources ignorées, absence de pixels/réseau, mutations pendant lecture, canevas non ingéré et protection CSV. Les empreintes et les propriétés d’accès sont contrôlées sur des FITS synthétiques.

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider --basetemp="local/pytest-preuves-temps-verification"
.\.venv\Scripts\gar.exe --version
.\.venv\Scripts\gar.exe time-evidence --help
.\.venv\Scripts\python.exe -m pip check
```

Choisir un dossier de tests neuf : pytest peut nettoyer son dossier temporaire. L’installation modifiable 0.9.0a1, l’aide et les dépendances sont vérifiées avant livraison. Le dossier privé a été produit sur les quatre copies locales ; celles-ci et le workset restent inchangés. Les en-têtes examinés ne constituent pas des preuves indépendantes, et leur détail reste dans `local/`. Les figures fictives publiques et le dossier réel privé sont inspectés séparément ; aucun contenu réel n’est destiné à GitHub.

## 16. Préparer la fiche opérationnelle de campagne temporelle

Plan préalable **`0ad755c`**. Le dossier logiciel 0.9 existe déjà : ce complément prépare les documents d’un futur essai, sans refaire l’audit, rouvrir un FITS ou consulter une source historique. Aucun code d’analyse ni version applicative n’est modifié. Les moyens matériels et versions non fournis restent **à confirmer**, sans déduire de l’absence d’information qu’un matériel serait disponible ou absent.

![Schéma conceptuel des documents et décisions à préparer avant une campagne, puis de la revue distincte des archives](images/fiche-campagne-temps.png)

*Schéma de procédure non exécutée, sans capture d’écran ni mesure instrumentale. Les blocs indiquent des travaux à réaliser et des décisions humaines à documenter ; ils ne décrivent pas un essai approuvé. [Version SVG](images/fiche-campagne-temps.svg).*

### Copier et renseigner les canevas

La [fiche opérationnelle](CAMPAGNE-TEMPORELLE.md) fournit les commandes complètes de copie vers un dossier local neuf. Les cinq sources publiques sont :

- [configuration.example.json](../examples/timing-campaign/configuration.example.json) : configuration, usage, référence, critères et état historique ; valeurs inconnues nulles.
- [planned-runs.example.csv](../examples/timing-campaign/planned-runs.example.csv) : proposition non exécutée de trois blocs de dix répétitions ; durées et positions dans la séance restent vides.
- [measurement-log.blank.csv](../examples/timing-campaign/measurement-log.blank.csv) : en-tête de journal, sans ligne de mesure.
- [uncertainty-budget.blank.csv](../examples/timing-campaign/uncertainty-budget.blank.csv) : contributions proposées, sans valeur ni combinaison d’incertitudes.
- [review.blank.md](../examples/timing-campaign/review.blank.md) : questions de revue avant essai puis après résultats, toutes non renseignées.

Après la copie décrite dans la fiche, ces commandes permettent de consulter la configuration et le planning locaux :

```powershell
Get-Content -LiteralPath '.\local\ma-campagne-temps-01\configuration.json'
Import-Csv -LiteralPath '.\local\ma-campagne-temps-01\planned-runs.csv' | Format-Table
Import-Csv -LiteralPath '.\local\ma-campagne-temps-01\measurement-log.csv' | Measure-Object
```

Le journal initial doit contenir **zéro ligne de mesure**. Les trois blocs proposent 30 répétitions au total, sans date, durée d’exposition ou référence inventée. Adapter ce planning à une configuration réellement confirmée avant de le figer ; ce nombre n’est ni un standard instrumental ni une garantie de précision. Conserver les lignes rejetées et leurs motifs lors d’un essai futur.

### Préparer les pièces et la revue

Renseigner l’usage, le mesurande, la tolérance et sa définition ; documenter ensuite la référence indépendante disponible, sa traçabilité, son incertitude et la méthode reliant l’événement physique au timestamp. Les versions firmware/application et le mode doivent être confirmés avec leurs pièces. Les valeurs PROGRAM/CREATOR de l’ancien dossier ne sont pas transformées en firmware vérifié.

Fixer critères, exclusions, durée de session et blocs avant l’essai. Conserver une version figée et son empreinte avec le responsable et l’instant de revue ; une modification après examen des résultats doit rester une révision explicite. Le budget comporte unités, types d’incertitude, couverture et dépendances à examiner ; les blancs ne valent pas zéro et les contributions ne sont pas combinées automatiquement.

Les décisions pour la configuration/époque testées et pour les anciennes archives restent distinctes. Cocher une revue ou modifier un booléen dans un fichier n’est pas un contrôle logiciel, une preuve de performance ou un déblocage des exports. Les anciennes archives restent non qualifiées sans rattachement applicable.

### Résultats de cette préparation et contrôles

Les canevas JSON/CSV et leurs colonnes sont vérifiés, avec trois blocs cohérents, aucune ligne de mesure, aucun résultat inventé et les statuts de qualification faux. Les commandes de copie PowerShell ont été exécutées dans un dossier local de vérification neuf : cinq fichiers copiés, trois blocs proposés, zéro mesure. Les liens, illustrations PNG/SVG et fichiers destinés à Git sont contrôlés. **Les 223 tests sont ceux du lot applicatif 0.9, sans nouvelle exécution revendiquée dans ce complément documentaire.**

Un dossier privé de travail est préparé à partir du seul rapport temporel local déjà produit, dont l’empreinte est conservée avant/après. Le rapport reste inchangé ; aucun FITS ni chemin source historique n’est ouvert. Les canevas renseignés, informations d’opérateur, pièces de matériel et statut local restent dans `local/`, exclus de Git. La préparation ne réalise aucune acquisition et ne déclare pas la campagne prête à qualifier une horloge.

## 17. Chercher des mobiles dans des images inventées

Le plan **`a072ff1`**, du 17 novembre 2026, précède le code et les évaluations. La qualification des heures réelles attend toujours une preuve indépendante ; nous pouvons entraîner et tester un algorithme avec des positions et temps fictifs connus. Aucune image réelle ou clé USB n’est utilisée. Le [parcours dès 10 ans](DEMARRER-DE-ZERO.md#13-mission--retrouver-les-points-qui-bougent) explique cette mission avec des mots simples.

### Fabriquer, chercher, puis compter

Choisir deux dossiers nouveaux :

```powershell
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\python.exe -m gar moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

Le générateur fabrique 18 séquences de huit images : six situations, répétées avec trois graines de bruit. Une graine est un nombre qui permet de refaire exactement le même tirage aléatoire. Les images ont 256×256 pixels et sont déjà dans un repère commun ; les secondes sont inventées. Les cas faciles évitent volontairement les étoiles proches ; des cas difficiles sont évalués séparément.

La détection cherche les points, retire ceux qui semblent fixes et essaie des trajectoires rectilignes. Elle construit tous ses candidats **avant de lire les positions de vérité**. Le fichier de réponses n’améliore pas les trajectoires ; il permet ensuite de compter les objets retrouvés, manqués et les faux candidats. Les empreintes des images, du manifeste et de la vérité sont conservées avant/après.

| Situation, sur trois graines | Injectés | Retrouvés | Faux candidats |
|---|---:|---:|---:|
| Deux mobiles brillants isolés par séquence | 6 | 6 | 0 |
| Témoin sans mobile, avec défauts et flashs indépendants | 0 | 0 | 0 |
| Mobile absent sur deux images | 3 | 3 | 0 |
| Mobile faible et mobile très lent | 6 | 1 | 0 |
| Passage près d’une étoile | 3 | 3 | 0 |
| Petit défaut commun de repérage | 3 | 3 | 0 |

![Comptages réellement calculés sur les dix-huit séquences fictives, avec les objets manqués conservés](images/exemple-mobiles-bilan.png)

*Graphique synthétique, pas une capture d’écran. Le témoin 0/0 n’a aucun objet injecté ; son rappel est indéfini, pas égal à 100 %. Les cas difficiles restent visibles. [SVG détaillé par séquence](images/exemple-mobiles-bilan.svg).*

Les critères principaux demandent les six mobiles nominaux et les trois intermittents retrouvés, zéro faux candidat sur les témoins, P95 de position ≤0,75 pixel et erreur vectorielle de vitesse ≤0,03 pixel/s fictive. Ils sont satisfaits sur cette suite : P95 voisin de 0,075 pixel et erreur maximale de vitesse voisine de 0,0012 pixel/s. Au total 16/21 injections sont retrouvées ; les cinq manquées sont dans le scénario faible/lent. Ce bilan ne prouve ni un rappel universel ni un taux réel de faux positifs nul.

Le premier générateur plaçait les flashs distincts du témoin le long d’une ligne. Cette construction a été corrigée pour les rendre spatialement indépendants ; l’essai initial est conservé localement et les résultats illustrés utilisent la suite corrigée, sans changer les seuils.

### Lire les fichiers et créer les images

`moving.json` conserve paramètres, sélections, candidats, erreurs, taux et empreintes. `candidates.csv` donne les trajectoires mesurées en pixels et secondes fictives. `moving.svg` et `report.md` expliquent les résultats et limites par séquence. Code 0 : critères principaux satisfaits sur la suite complète ; code 2 : critères non satisfaits ou suite incomplète ; code 1 : analyse impossible.

Installer les outils graphiques facultatifs dans le même environnement puis fabriquer les figures :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/demo-mobiles-input/manifest.json local/demo-mobiles-report/moving.json local/demo-mobiles-figures
```

![Dernière image fictive avec les positions mesurées des deux candidats](images/exemple-mobiles-image.png)

![Animation de huit images fictives avec les trajectoires mesurées](images/exemple-mobiles-animation.gif)

*Les trois figures sont calculées depuis les pixels synthétiques et le rapport gelé. Le GIF contient huit images ; les traits colorés relient les positions déjà mesurées. Aucune image d’observation personnelle n’est utilisée ou modifiée. La première tentative de tracé utilisait un Python sans le paquet `gar` : le parcours emploie désormais explicitement le Python installé dans `.venv`, avec ses outils graphiques, pour éviter ce mélange d’environnements.*

### Comprendre les limites et vérifier la reconstruction

Le [contrat du prototype](CONTRAT-MOBILES-SYNTHETIQUES.md) détaille les paramètres préenregistrés, la suppression des sources fixes, les rayons et les limites de ressources. Des mobiles trop lents peuvent être retirés avec les étoiles ; des points faibles peuvent rester sous le seuil. Le modèle ne traite pas tous les mélanges, accélérations, traces ou défauts cohérents. Il n’ajoute ni incertitude complète de position/vitesse, ni conversion céleste, ni qualification temporelle réelle.

Les **241 tests passent**, dont 18 nouveaux cas : trajectoire connue, stationnarité, lenteur/vitesse hors domaine, images manquantes, faible effectif, absence de fuite de vérité, association un-à-un, contrôle complet sur pixels, marqueurs/temps/empreintes/chemins invalides, réseau interdit, préservation et sous-ensemble sans verdict complet. L’animation et les graphiques sont inspectés séparément. Les versions, aide, installation, dépendances et reconstruction sont vérifiées avant publication.

La reconstruction dans une copie propre a révélé une instruction manquante : le dossier parent de `--basetemp` n’existait pas encore. Le premier lancement y a donc produit 47 tests réussis et 194 erreurs de préparation, avant l’analyse des cas concernés. Le guide crée désormais `local/parcours` avec `New-Item` avant les tests ; la vérification complète est reprise après cette correction. Cette vérification utilise une nouvelle installation locale des dépendances et uniquement des exemples fictifs, sans accès USB.

Après correction : **241 tests réussis en 32,77 secondes**, dépendances cohérentes (`pip check`), puis **24 commandes de missions réussies** dans cette installation indépendante, y compris les figures et le GIF. Les sorties et traces restent privées dans `local/`. La copie a été reconstruite depuis les seuls fichiers suivis par Git, sans reprendre l’environnement ou les rapports existants ; ce contrôle ne constitue pas un essai sur un système Windows vierge ou avec un enfant.

Le nouveau [guide complet pour débuter](DEMARRER-DE-ZERO.md) reprend depuis l’installation de Python/Git, l’obtention du code, la construction de l’application et l’essai de **chaque module disponible**. Il relie les dossiers aux recettes, explique les nombres de retour, donne les résultats attendus et un tableau de dépannage. Ses images sont des schémas identifiés ou des résultats synthétiques réels, sans fausse capture. Les étapes sont vérifiées sur des dossiers de travail neufs.

## 18. Tester les limites sans changer les règles

Le plan **`6f3e6c5`**, du 17 novembre 2026, a été committé puis publié et vérifié sur GitHub avant le code. Il gèle le moteur et les conditions de l’expérience. La [mission dès 10 ans](DEMARRER-DE-ZERO.md#13-bis-mission--trouver-les-limites-du-chercheur) explique chaque étape avec des mots simples ; le [protocole et les tableaux complets](LIMITES-DETECTEUR.md) conservent les détails et les limites.

### Ce que nous changeons dans les images

Une expérience utile change une condition et regarde ce qui arrive. Ici, les recettes fabriquent **120 séquences, 960 images et 110 mobiles**, avec cinq nouvelles graines. Une graine permet de refaire un tirage ; les mêmes étoiles et bruits par graine servent aux comparaisons entre conditions. Cela ne crée pas une indépendance statistique entre toutes les cases, ni une validation par une autre équipe.

Nous changeons la luminosité, la vitesse, le bruit, puis le mouvement commun du champ. Nous gardons les règles du détecteur. Les cas avec dérive ou rotation sortent volontairement de son hypothèse d’images alignées : aucun recalage n’est effectué dans cet essai. Le programme ne doit pas prétendre réussir une qualification scientifique parce qu’il a terminé son calcul.

### Trois commandes pour reproduire les résultats

Utiliser le Python et les outils graphiques de `.venv`, depuis la racine du projet. Choisir des dossiers nouveaux et prévoir environ 260 Mo pour les images, plus les produits :

```powershell
.\.venv\Scripts\python.exe examples/moving_limits.py make local/limites-entree
.\.venv\Scripts\python.exe examples/moving_limits.py run local/limites-entree/suite.json local/limites-rapport
.\.venv\Scripts\python.exe examples/plot_moving_limits.py local/limites-entree/suite.json local/limites-rapport/limits.json local/limites-figures
```

`make` fabrique, `run` mesure, le dernier programme dessine. Le retour 0 de ces recettes signifie que la tâche demandée a abouti ; il ne promet pas 110 mobiles retrouvés. Une sortie existante est refusée. Les résultats sont dans `report.md`, `limits.json` et `sequences.csv`. Les quatre sous-dossiers conservent les rapports natifs ; leurs verdicts de suite initiale complète restent faux car ce ne sont pas les 18 séquences initiales. `progress.json` indique les lots terminés ; un arrêt garde les produits partiels et ne produit pas de bilan complet. Reprendre dans une nouvelle sortie.

### Lire les images et conserver les échecs

![Carte des nombres réellement retrouvés et des faux candidats sur le jeu fictif](images/limites-detecteur-grille.png)

*Chaque case correspond à cinq répétitions fictives. Pics en ADU au-dessus du fond, vitesses en pixels par seconde inventée ; aucune magnitude ou frontière universelle de détection.*

À 0,03 pixel/s, tous les mobiles sont manqués, même brillants : le filtre stationnaire et la borne de vitesse limitent la recherche. À pic 12 ADU, un seul est retrouvé parmi les 20 injections de la grille ; le petit échantillon ne décrit pas une courbe monotone de sensibilité. À pics 30 et 120, les trois vitesses restantes donnent chacune 5/5. Aucun faux candidat dans la grille.

![Même pic et même vitesse, quatre niveaux de bruit fictif](images/limites-detecteur-bruit.png)

À pic 30 ADU et vitesse 0,5 pixel/s, les bruits sigma 2 et 4 donnent 5/5 ; sigma 8 et 16 donnent 0/5. Le bruit ici est gaussien et ajouté au modèle, sans étalonnage du capteur S50. Le rapport pic/bruit n’est pas un rapport signal/bruit photométrique.

![Bilan descriptif de la géométrie ; les cas non alignés sont hors domaine](images/limites-detecteur-geometrie.png)

Les six conditions géométriques retrouvent chacune 5/5 mobiles, mais la dérive 0,15 produit **200 faux candidats**, et la combinaison avec rotation en produit **194**, sur cinq séquences chacune. Ce sont principalement des étoiles entraînées par le déplacement du champ : les points existent dans les pixels, mais ne sont pas les mobiles injectés recherchés. Les zéros des autres conditions, dont les petites rotations, ne prouvent pas une tolérance générale aux défauts d’alignement.

![Dernière image de la graine 101 : images alignées et champ entraîné, candidats mesurés](images/limites-detecteur-comparaison.png)

![Animation réellement calculée sur huit images fictives du même champ](images/limites-detecteur-animation.gif)

*Comparaison fixée à la graine 101, sans choisir après coup une réalisation favorable. Cercle vert : réponse connue, dessinée après la détection ; croix bleue : candidat apparié ; croix orange : faux candidat de l’exercice. À droite, 40 étoiles entraînées deviennent 40 faux candidats sur cette séquence. Aucun FITS réel et aucune capture d’écran fabriquée.*

Les dix témoins sans mobile donnent zéro faux candidat, y compris avec pixels chauds, flashs indépendants et courte trace sur deux images. Leur rappel est indéfini (0/0). Dix témoins et cinq répétitions par condition ne suffisent pas à démontrer une probabilité universelle de succès ou un taux réel nul de fausses alertes.

### Vérifications, provenance et suite du projet

Les empreintes du texte des deux sources gelées sont vérifiées avant/après ; les FITS, manifestes, vérité, protocole et rapports sont conservés avec leurs empreintes. Les candidats sont construits avant lecture des réponses par le moteur. Les erreurs de position/vitesse ne portent que sur les objets appariés ; les manqués restent comptés, sans erreur numérique inventée. Les taux de faux candidats utilisent la couverture temporelle fictive de 70 secondes, pas une durée de pose instrumentale.

Les 19 nouveaux cas et toute la suite passent : **260 tests en 26,38 secondes** lors de la vérification du lot. Ils contrôlent notamment géométrie connue, génération appariée reproductible, gel du moteur, agrégation, intégrité et interruption conservant les produits partiels. Les premières figures coupaient des légendes ; leur mise en page a été corrigée et les images réexaminées, sans changer les résultats. Les huit images du GIF et la reproduction des commandes sont vérifiées avant publication ; tous les jeux FITS et rapports restent sous `local/`.

La vérification finale a rejoué les **27 commandes du parcours** depuis le code committé `615712e`, sans modification suivie, dans des dossiers fictifs neufs et avec le même environnement Python. Les 960 images ont été régénérées avec des empreintes identiques ; les quatre rapports natifs, les métriques et les cinq figures (quatre PNG et le GIF) sont identiques. Le bilan agrégé consigne la nouvelle provenance ; il n’est pas présenté comme un fichier octet pour octet identique malgré cette provenance différente. Un contrôle supplémentaire associe les 40 faux candidats de dérive de chaque graine aux 40 étoiles distinctes du témoin propre correspondant (écart d’extrapolation maximal inférieur à 0,065 pixel). Les traces restent dans `local/` et les fichiers publics sont revus avant envoi.

L’application reste 0.10.0a1, sans nouvelle dépendance ni changement du moteur. La priorité mise en évidence est de **tester le recalage avant la recherche de mobiles**, dans un prochain lot synthétique avec critères fixés à l’avance et étoiles de contrôle réservées. Ni cette conclusion ni les tests logiciels ne qualifient les horodatages réels, les positions célestes ou les performances sur le Seestar. L’autorisation de lecture USB n’a pas été utilisée : ce lot travaille uniquement sur les fichiers fictifs locaux.

## 19. Relier le recalage à la recherche de mobiles fictifs

Le plan **`286af43`**, du 17 novembre 2026, a été committé, publié et vérifié sur GitHub **avant le code**. Le lot relie les fonctions existantes avec leurs sources gelées et les mêmes dépendances ; l’application reste 0.10.0a1. Les [détails du protocole](RECALAGE-MOBILES-SYNTHETIQUES.md) donnent toutes les conditions, empreintes et critères. La [mission dès 10 ans](DEMARRER-DE-ZERO.md#13-ter-mission--stabiliser-les-positions-avant-de-chercher) explique le même exercice avec des mots simples et des images.

### Fabriquer puis comparer

Les nouvelles graines 607, 701, 809, 907, 1009 donnent 40 séquences de huit images, soit 320 images et 30 mobiles. Quatre conditions principales : alignées, dérive 0,15 pixel/s fictive, rotation totale 2 degrés, combinaison. Une rotation 8 degrés reste descriptive ; deux témoins sans mobile et un cas à seulement 12 étoiles complètent le jeu. Les mêmes champs et bruits par graine rendent les comparaisons appariées, sans indépendance entre toutes les cellules. Les images sont monoplans et simplifiées, pas une simulation calibrée du S50.

Dans des dossiers neufs sous `local/`, prévoir environ 86 Mo pour les FITS, plus les produits :

```powershell
.\.venv\Scripts\python.exe examples/moving_registration.py make local/recalage-mobiles-entree
.\.venv\Scripts\python.exe examples/moving_registration.py run local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport
.\.venv\Scripts\python.exe examples/plot_moving_registration.py local/recalage-mobiles-entree/manifest.json local/recalage-mobiles-entree/truth.json local/recalage-mobiles-rapport/comparison.json local/recalage-mobiles-figures
```

**Résultat attendu : code 2 pour l’analyse, codes 0 pour génération et dessin.** L’analyse termine les 40 séquences mais les critères globaux ne sont pas tous satisfaits. Ce code 2 ne doit être ni ignoré ni présenté comme une panne d’installation. Les résultats et les motifs sont dans `comparison.json`, `comparison.csv` et `report.md`. Les quarante fichiers individuels conservent les modèles et candidats avant évaluation. `progress.json` distingue calcul complet, interruption et séquences achevées ; un arrêt ne fabrique pas de bilan complet.

La branche avant recherche sur les détections natives. La branche après reprend **les mêmes détections**, transformées vers les étoiles mesurées de la première image. Aucun FITS n’est rééchantillonné ou écrit. Les modèles sont estimés sans les mouvements exacts, à partir des détections stellaires du module de recalage. Les contrôles sont séparés avant hypothèses/ajustement dans chaque pose, puis comparés après gel. Ils ne forment pas un catalogue indépendant sur toute la série ; la référence mesurée commune porte des erreurs corrélées. Une seule pose refusée bloque la branche après de sa séquence, sans identité de secours ni retrait discret de cette pose.

### Voir les refus avant de comparer les performances

![Les cinq refus principaux et les cinq négatifs restent visibles](images/recalage-mobiles-disponibilite.png)

Sur les 20 séquences principales, **15 sont exploitables après recalage** et leurs 15 mobiles sont retrouvés, sans faux candidat. Les cinq autres sont bloquées : les contrôles associés ne couvrent que trois quadrants au lieu des quatre requis. Les dix témoins passent le contrôle et donnent zéro candidat après. Les cinq négatifs à 12 étoiles sont tous bloqués : neuf associations d’ajustement et trois de contrôle, sous les minima 20 et 10. Une branche indisponible n’est pas un zéro faux candidat ; les champs correspondants restent `null` ou vides.

![Étoiles d’ajustement et contrôles, avec un quadrant sans contrôle associé](images/recalage-mobiles-refus.png)

*Annotation de pixels synthétiques effectivement générés : premier refus principal dans l’ordre du manifeste, séquence alignée 907, image 3/8. Les résidus sont petits mais la couverture de contrôle reste insuffisante. Aucun assouplissement du critère après mesure.*

### Comparer les mêmes séquences des deux côtés

![Comparaison appariée avant/après, avec nombre de séquences disponibles indiqué](images/recalage-mobiles-comparaison.png)

Pour les conditions dérive et combinaison principales, les **sept séquences comparables** passent de **557 faux candidats à zéro**, et conservent leurs sept mobiles. Il reste trois branches après indisponibles dans ces deux conditions : la réduction globale sur les dix séquences prévues est donc **indéfinie**, pas égale à 100 %. Le total avant des dix est 795 ; annoncer « 795 → 0 » comparerait des ensembles différents. Les tableaux conservent à la fois le bilan de toutes les séquences et les comptages appariés.

Les cinq refus principaux se répartissent ainsi : un aligné, un en dérive, un en rotation et deux en combinaison. Les trois refus de dérive/combinaison sont inclus dans ce total. La rotation 8 degrés, descriptive, donne 5/5 disponibles et mobiles conservés : les listes de contrôle diffèrent entre poses et conditions, ce résultat ne prouve pas qu’une rotation plus grande améliore le recalage.

Sur les quinze mobiles principaux disponibles, P95 des erreurs de position voisin de **0,0761 pixel**, erreur vectorielle maximale de vitesse voisine de **0,000895 pixel/s fictive**. Ces critères numériques sont satisfaits conditionnellement aux appariés. Les exigences portant sur les vingt séquences, leurs vingt mobiles et leur absence globale de faux candidats ne sont pas démontrées. Les contrôles négatifs et témoins remplissent leurs critères. Les huit critères préenregistrés et leur verdict faux sont conservés dans le rapport, sans nouveau réglage des moteurs.

### Une animation de coordonnées, avec pixels inchangés

![Exemple accepté : positions brutes et recalées sur le même fond fixe](images/recalage-mobiles-superposition.png)

![Huit ensembles de positions mesurées superposés au fond de la première image](images/recalage-mobiles-animation.gif)

*Exemple `combined-s607` fixé dans le plan : 79 faux candidats avant, zéro après, mobile conservé. Le fond est la première image et reste fixe ; seuls les symboles des positions mesurées changent. Ce ne sont pas des FITS recalés par interpolation. Gris : détections ; orange : faux candidats ; bleu : candidat apparié ; vert : vérité injectée, ajoutée au dessin seulement après recherche. Le bilan complet conserve les refus des autres graines.*

### Vérifier et conserver les limites

Les moteurs gelés, FITS, manifeste, vérité et rapports individuels sont contrôlés par empreintes. Les coordonnées de vérité ne sont lues qu’après les modèles et candidats des 40 séquences ; leur rôle est le bilan et le dessin. Aucun accès USB ou réseau d’analyse, aucune observation réelle ouverte. Les sorties restent dans `local/`, seules les figures synthétiques choisies sont copiées dans la documentation publique.

Les **277 tests passent en 26,55 secondes**, avec 17 nouveaux cas : géométrie, recouvrement, refus, contrôles réservés, intégrité des pixels, branche native mesurée une seule fois, séparation de vérité, campagnes partielles, critères non satisfaits et comptages comparables. Un premier exemple de test ne changeait que 5 % des erreurs et ne forçait pas le P95 au-dessus de sa limite : le cas synthétique de test a été corrigé, sans changer le seuil ou les données expérimentales. Les légendes gênant la lecture des premières figures ont été déplacées et les figures réexaminées. La reproduction des commandes et des résultats depuis le code committé est vérifiée avant publication.

Vérification finale depuis **`6235af5`**, sans modification suivie, dans des dossiers neufs et avec le même environnement Python : **30 commandes** du parcours aboutissent aux codes attendus, dont le code **2** de la nouvelle analyse. Les 320 images régénérées ont des empreintes identiques ; les 40 rapports individuels gelés, modèles et candidats sont identiques, et les comptages appariés du bilan final sont réconciliés avec les mêmes mesures. Les quatre PNG et le GIF sont identiques aux cinq illustrations publiques. La provenance du rapport change, pas le résultat expérimental : 15 principales disponibles, cinq bloquées, réduction globale indéfinie et critères globaux faux. Aucun test avec un enfant ou Windows vierge n’est revendiqué ; les traces et données restent sous `local/`.

Le résultat invite à étudier **une sélection des étoiles de contrôle mieux répartie**, dans un autre lot avec nouveau plan et jeu d’évaluation, tout en gardant un contrôle réservé et les exigences spatiales. Il ne faut pas lever les refus simplement parce que le modèle semble précis sur les étoiles présentes. Les difficultés faible/lent, la calibration, l’horloge et le budget céleste absolu restent ouverts ; ce lot ne qualifie aucun usage scientifique réel.

## 20. Réserver des contrôles mieux répartis et préparer le pilote Seestar

Le plan **`bbe9776`**, du 17 novembre 2026, a été committé, publié et vérifié sur GitHub avant le code. La [recette détaillée](CONTROLES-SPATIAUX.md) compare les partitions historique et spatiale sur les mêmes nouvelles images, avec mêmes seuils. Elle est dans les exemples expérimentaux : les commandes habituelles et moteurs gelés restent inchangés, l’application reste 0.10.0a1. La [mission dès 10 ans](DEMARRER-DE-ZERO.md#13-quater-mission--répartir-les-étoiles-de-contrôle) explique le principe en images.

### Réserver avant de chercher le modèle

Une réserve de contrôle doit permettre de vérifier plusieurs endroits du champ. La méthode spatiale classe les centres mesurés dans les intersections des quatre quadrants et des cellules 3×3. Elle permute les indices à l’intérieur des compartiments avec graine fixe, puis parcourt les quadrants et cellules à tour de rôle, en sautant les compartiments vides. Le nombre de contrôles reste le quart entier des détections, avec au moins un point ; les autres servent à l’ajustement.

![Partition réellement calculée sur les mêmes étoiles fictives](images/controles-spatiaux-selection.png)

*Bleu : détections utilisées pour ajuster ; orange : contrôles réservés avant appariement, hypothèses et ajustement. Les titres présentent les associations de contrôle mesurées après gel. Aucune réponse connue ou résidu n’a servi à choisir les contrôles.*

Les fonctions historiques de détection, hypothèses, ajustement, association, métriques et recherche des mobiles sont réutilisées. Aucun seuil n’est abaissé, aucune partition n’est réessayée après un refus. Les contrôles restent réservés par pose et partagent une référence mesurée ; cela ne constitue pas une indépendance statistique de toutes les erreurs. Une seule pose refusée continue à bloquer la branche après de sa séquence.

### Reproduire la comparaison

Les graines nouvelles 1103, 1201, 1301, 1409, 1511 donnent **50 séquences, 400 images et 30 mobiles**. Les huit conditions du lot 13 sont complétées par un quadrant réellement vide et une bande étroite, sans mobile. Toutes les images sont fictives, monoplans, sans Bayer ou modèle calibré du S50. Les champs et bruits sont appariés entre conditions pour une même graine.

Depuis la racine et avec les outils graphiques installés, choisir des dossiers neufs et prévoir environ 108 Mo pour les FITS, plus les rapports :

```powershell
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py make local/controles-spatiaux-entree
.\.venv\Scripts\python.exe examples/compare_spatial_controls.py run local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-entree/truth.json local/controles-spatiaux-rapport
.\.venv\Scripts\python.exe examples/plot_spatial_controls.py local/controles-spatiaux-entree/manifest.json local/controles-spatiaux-rapport/spatial.json local/controles-spatiaux-figures
```

**Codes attendus : 0, 0, 0 sur ce jeu.** L’analyse annonce `critères exploratoires : True`. Un code 2 signifierait un rapport produit avec critère non satisfait ; 1 une analyse impossible. L’ancien lot garde son code 2 et ses cinq refus principaux sur son propre jeu. Les données nouvelles ne corrigent pas rétroactivement ce résultat.

`spatial.json` contient les deux méthodes par condition/graine, modèles, indices et métriques de contrôles, candidats, erreurs sur appariés, comptages et transitions. `comparison.csv` et `report.md` donnent le bilan lisible. Les cinquante fichiers individuels gardent les deux méthodes avant évaluation ; ils sont gelés avant la première lecture des coordonnées de vérité. `progress.json` garde l’avancement et les interruptions. Un lot incomplet n’est pas présenté comme terminé, une branche indisponible n’est pas un zéro faux candidat. Les entrées et sorties restent sous `local/`, sans liens, écrasements ou accès réseau d’analyse.

### Compter le gain sans mélanger les jeux

![Disponibilité sur les mêmes images, avec les trois types de négatifs conservés](images/controles-spatiaux-disponibilite.png)

Sur les vingt séquences principales de **ce nouveau jeu**, l’ancienne partition en rend 17 disponibles et la spatiale 20. Les vingt mobiles sont retrouvés par la spatiale, sans faux candidat. Les dix-sept principales acceptées des deux côtés conservent leurs dix-sept mobiles, sans nouveau faux candidat. Les trois autres passent de refusées à disponibles. La rotation descriptive 8 degrés et un témoin gagnent chacun une disponibilité ; aucune séquence acceptée ne devient refusée dans cet essai.

Les vingt mobiles principaux de la méthode spatiale donnent P95 d’erreur de position **≈0,0776 pixel**, erreur vectorielle maximale de vitesse **≈0,00110 pixel/s fictive**. Les dix témoins sont acceptés sans candidat ; les quinze négatifs restent bloqués. Les huit critères fixés avant mesure sont satisfaits. Cela démontre un résultat sur ces images, pas une probabilité universelle de réussite ou une précision réelle du télescope.

La comparaison précédente du lot 13 restait à **15/20 sur ses anciennes graines**. Il ne faut pas annoncer « 15 → 20 » entre jeux différents : ici, la comparaison sur les mêmes nouvelles images est **17 → 20**. Les erreurs sont conditionnelles aux sources appariées et les sous-ensembles acceptés diffèrent ; aucune amélioration universelle de précision n’est déduite du seul gain de disponibilité.

### Les vrais manques restent des refus

![Trois cas d’insuffisance réellement présents dans les images fictives](images/controles-spatiaux-negatifs.png)

*Graine 1103, deuxième image des négatifs : douze étoiles, quadrant vide et bande étroite. Orange : contrôles effectivement sélectionnés. Un meilleur parcours des zones ne crée ni étoiles ni surface couverte. Les quinze séquences négatives restent refusées.*

![Huit images fictives montrant les sélections avant ajustement](images/controles-spatiaux-animation.gif)

*Séquence de combinaison et graine 1103 fixées dans le plan. La première image est la référence commune, sans partition ajustée ; les suivantes montrent les contrôles par pose sur leurs pixels fictifs. Ce sont des images synthétiques réellement calculées, pas des captures d’écran.*

### Contrôles logiciels et correction d’une illustration

Les **297 tests passent en 46,51 secondes**, dont vingt nouveaux cas : déterminisme, indices uniques et complémentaires, couverture et vrais manques, séparation avant ajustement, contrôles perturbés avec partition figée, détection partagée, transitions et comparaison appariée, campagnes partielles, lecture seule et vérité après les deux méthodes de toute la campagne. Les empreintes des moteurs historiques et de la recette antérieure sont vérifiées ; les FITS et rapports gelés sont préservés.

L’inspection visuelle a détecté un mauvais raccord de séquence dans le dessin des négatifs : les cercles provenaient d’un autre cas que le fond affiché. Le programme de dessin a été corrigé avant publication et les figures réexaminées. Les résultats de calcul, critères et pixels n’ont pas été changés. Les premiers dessins restent dans les essais locaux. Reproduction du jeu, des modèles/candidats, des mesures, des figures et des commandes pédagogiques depuis le code committé avant publication.

Cette reproduction a abouti depuis **`74b57b0`**, sans modification suivie, dans des dossiers neufs et le même environnement : **33 commandes** du parcours aux codes attendus, **400 images** identiques par empreinte, cinquante rapports individuels gelés et deux méthodes identiques en modèles/candidats/bilan. Les trois PNG de mesures/sélections, le GIF de huit images et le PNG conceptuel sont identiques aux illustrations publiques. L’ancienne recette garde son code 2 et ses refus ; la nouvelle donne 0 sur le nouveau jeu. La provenance change avec le commit propre, pas les résultats. Les traces restent locales ; aucun test utilisateur avec un enfant ou sur Windows vierge n’est revendiqué.

### Quand passer aux images du Seestar ?

![Préparer la série, faire un essai exploratoire, puis qualifier les mesures scientifiques](images/passage-seestar-pilote.png)

*Schéma conceptuel, pas un résultat instrumental ou une capture d’écran. Il décrit des conditions de passage, sans date promise.*

Les vraies observations servent déjà à l’inventaire et aux contrôles stellaires sur copies locales. Le manifeste local existant confirme seulement le petit échantillon déjà documenté ; aucun FITS réel ou chemin USB n’a été ouvert dans ce lot. Il ne suffit pas à notre chaîne de suivi. Le [document de passage au Seestar](PASSAGE-AUX-IMAGES-SEESTAR.md) propose **le prochain lot pour préparer une série réelle compatible**, en consultant d’abord les manifestes locaux et les copies disponibles. Si cette série convient, planifier et exécuter un pilote exploratoire distinct ; sinon, préciser les fichiers à copier avant d’avancer.

Un essai réel ne doit pas attendre toutes les fonctions du projet, mais il doit établir le traitement des pixels Bayer/mono/RGB, l’ordre des poses, le recalage et ses contrôles. Les heures scientifiques et le budget d’erreur restent à qualifier avant des vitesses physiques ou des soumissions. Les observations réelles ne doivent jamais être réétiquetées comme synthétiques pour contourner les protections. L’autorisation USB reste en lecture seule et n’a pas été utilisée ici ; seules les illustrations fictives/conceptuelles choisies sont publiées.

## 21. Préparer huit poses réelles et publier les exemples autorisés

Le plan **`594c19e`**, du 17 novembre 2026, a été committé, publié et vérifié avant le code et les copies. Le complément **`ae07304`** a ensuite été publié avant le code de diffusion, après l’autorisation explicite du mainteneur de partager les images réelles sous Creative Commons Public Domain, mise en œuvre par **CC0 1.0 Universal**. La [préparation détaillée](PREPARER-SERIE-SEESTAR.md) donne le contrat ; la [mission dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--préparer-huit-poses-seestar) permet de refaire les étapes sur des images fictives sans clé USB.

### Sélectionner sans regarder les pixels

Nous avons utilisé uniquement le manifeste local existant pour regrouper les séances avec le module déjà livré. Les groupes admissibles sont classés par nombre de membres décroissant, puis identifiant ; le premier bloc chronologique de huit primaires 2D distinctes avec écarts déclarés positifs ≤30 s est retenu. Les configurations restent séparées ; les compteurs d’empilement incompatibles et les chemins dangereux sont refusés. Aucun parcours récursif nouveau de la clé et aucune sélection fondée sur la beauté des images ou sur un mobile détecté.

La racine source est fournie explicitement dans le plan privé ; la commande de planification ne la sonde pas et ne rouvre pas automatiquement l’ancien chemin de l’inventaire. Elle produit `plan.json`, `selection.json` et un rapport local, ou un manque de données explicite (code 2). Les dates, chemins, coordonnées et noms d’observation restent dans les répertoires ignorés.

### Copier seulement les huit fichiers de la liste

Après publication du plan, le support et le dossier déclaré ont été vérifiés. `gar workset` a lu uniquement les sources sélectionnées en `rb`, vers des destinations locales neuves en `xb`. Pour les huit poses, les empreintes historiques, source avant, copie et source relue après concordent ; taille et date de modification source sont contrôlées pendant la copie. Les en-têtes complets sont collectés sur les copies. Aucun fichier FITS n’est réécrit, aucun cache/rapport/dossier n’est créé sur le support et aucune source n’est déplacée ou supprimée.

`prepare_seestar_series.py audit` n’ouvre ensuite que ces copies locales. Il vérifie les empreintes, la correspondance au plan, HDU primaire, dimensions, configuration observée, dates et durées déclarées, puis la lecture des pixels et les valeurs finies. Les champs absents restent inconnus ; le comptage ≥65 000 est descriptif, sans saturation étalonnée supposée. Les huit fichiers ont terminé ce contrôle, avec `copies_prepared: true`. Ce statut ne valide ni un champ commun sur étoiles, ni un recalage, ni l’heure, ni un mobile.

### Refaire les six commandes avec des données fictives

Utiliser des dossiers neufs depuis la racine et les outils graphiques déjà installés :

```powershell
.\.venv\Scripts\python.exe examples/make_series_demo.py local/serie-demo-archives
.\.venv\Scripts\gar.exe inventory local/serie-demo-archives --output local/serie-demo-inventaire
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py plan local/serie-demo-inventaire/manifest.json --source-root local/serie-demo-archives --output local/serie-demo-plan
.\.venv\Scripts\gar.exe workset local/serie-demo-plan/selection.json --output local/serie-demo-copies
.\.venv\Scripts\python.exe examples/prepare_seestar_series.py audit local/serie-demo-plan/plan.json local/serie-demo-copies/workset.json --output local/serie-demo-audit
.\.venv\Scripts\python.exe examples/plot_series_preview.py local/serie-demo-audit/series.json local/serie-demo-apercu
```

**Résultat attendu : six codes 0**, douze poses fictives inventoriées, huit sélectionnées/copiées/contrôlées, aperçu fictif produit. Les refus de sélection donnent un code 2 et pas de sélection inventée ; les problèmes de lecture/intégrité peuvent laisser un rapport incomplet, à conserver. Choisir une nouvelle sortie après résolution, sans nettoyage des sources.

![Aperçu réellement calculé sur les copies fictives de l’exercice public](images/exemple-preparation-serie.png)

*Douze images ont été inventées pour cet exercice, huit sont retenues. Les tests n’utilisent pas les observations personnelles, même pour vérifier les branches de code destinées aux entrées réelles.*

### Regarder une vraie série, avec son autorisation de diffusion

![Huit poses réelles Seestar rendues en gris et diffusées sous CC0](images/reels/seestar-serie-cc0.png)

![Première pose réelle de la même série, exemple CC0](images/reels/seestar-pose-01-cc0.png)

*Vraies observations, pas des pixels synthétiques ou des captures d’écran. La [notice CC0](images/reels/LICENCE.md) liste exactement ces deux PNG et décrit leur provenance. Une moyenne 2×2 puis un étirement asinh, fixé depuis la première pose, servent à l’affichage gris commun. Les FITS exacts ne sont pas modifiés ; aucun dématriçage/calibration scientifique ou candidat de mobile n’est validé par ces images.*

Les aperçus réels sont privés par défaut. À la suite de l’autorisation explicite du mainteneur, `--public-cc0` a produit deux rendus avec titres neutres et réencodage RGB sans EXIF, texte ou métadonnées PNG héritées. Les deux PNG uniquement ont été copiés dans le dossier public dédié, avec notice CC0 1.0 et empreintes de ces PNG. Les FITS, en-têtes complets, dates/coordonnées, chemins et rapports restent sous `local/`. Les pixels célestes sont volontairement publics, sans promesse d’anonymisation du champ. Le code et les autres documents conservent leur régime GPL-3.0-or-later.

### Vérifications et limites conservées

Les **316 tests logiciels passent en 56,97 secondes**, dont 19 nouveaux cas : planification sans accès aux sources, sélection déterministe et chronologique, groupes incompatibles, doublons, dates/gaps, manque de huit poses, chemins dangereux, modification de source, audit strictement local, en-têtes divergents, interruption et export CC0 sans métadonnées. Les tests du mode d’entrée réelle emploient eux aussi des images inventées. Ces vérifications logicielles sont distinctes du constat réel de copie et ne qualifient pas les mesures astronomiques.

La reproduction a abouti depuis le commit propre **`2e57d18`** : six nouvelles commandes pédagogiques réussies dans des dossiers neufs, douze images fictives identiques par empreinte, huit copies préparées et aperçu public fictif identique. Les 33 commandes antérieures gardent leur vérification documentée au lot précédent, leurs sources n’étant pas modifiées ; elles ne sont pas présentées comme rejouées pour ce complément. Le plan et l’audit réels sont identiques, les huit copies inchangées et les deux PNG CC0 reproduits à l’identique. Cette vérification bloque l’ouverture et le sondage du volume source : aucun nouvel accès USB. Les anciennes empreintes source sont celles du journal de copie, pas une nouvelle lecture du support. Les deux PNG publics sont RGB et sans métadonnées intégrées ; notice, liens et fichiers destinés à Git sont contrôlés. Les preuves détaillées restent sous `local/`.

**Et les candidats et les GIF ?** Les animations des sections précédentes montrent des simulations. Dans le dernier essai fictif de contrôle spatial, vingt mobiles ajoutés volontairement ont été retrouvés sur vingt séquences principales, sans faux candidat dans ces cas. Sur les huit vraies poses Seestar de ce lot, aucune recherche n’a encore été lancée : `motion_searched` reste faux. Il n’existe donc pas encore de candidat ni de GIF de mouvement réel issu de cette série. Cela ne signifie pas qu’une recherche a conclu à l’absence d’objet.

La série réelle existe maintenant localement pour le prochain lot : adapter le traitement Bayer et les coordonnées, recaler avec contrôles réservés, puis chercher et revoir les candidats avec une chronologie explicitement non qualifiée. La recette fictive ne peut pas recevoir directement les FITS Seestar de plus grande taille et ne doit pas les réétiqueter en synthétiques. Le [document de passage au réel](PASSAGE-AUX-IMAGES-SEESTAR.md) distingue cette préparation terminée du pilote exploratoire encore à réaliser. Aucun résultat scientifique ou export n’est annoncé.

## 22. Premier essai de recherche sur les huit vraies poses

**Nous avons maintenant un premier résultat réel : sept alignements acceptés vers la première pose, recherche achevée avec zéro candidat et GIF réel avant/après produit localement.** L'essai ne démontre pas l'absence de tout mobile. Il concerne ces huit images et les seuils prévus. L'horloge, la sensibilité réelle du détecteur, la photométrie et l'astrométrie absolue restent non qualifiées.

Le plan [**`8f5a64b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/8f5a64b819d301f7c495b5e9903f3c622cf30639) a été committé, publié et vérifié avant le code. La [nouvelle recette](PILOTE-MOBILES-SEESTAR.md) garde les moteurs et anciens protocoles inchangés. Le [parcours dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--aligner-les-étoiles-et-chercher-un-mobile) propose neuf commandes pour refaire un mobile, un témoin sans mobile et un refus utile. Tous les fichiers de ces exercices sont inventés.

### Comprendre ce que l'on fait

Sur huit photos, le télescope peut bouger : toutes les étoiles glissent ensemble. Nous calculons la rotation et le déplacement qui ramènent leurs positions dans la première photo. Environ un quart des étoiles est réservé comme témoin avant le calcul ; elles ne servent ni aux hypothèses ni à l'ajustement. Si les témoins ne permettent pas de vérifier le résultat, la recherche est bloquée.

La moyenne 2×2 donne un plan d'intensité pour la recherche, pas une couleur calibrée. Les blocs contenant un pixel non fini ou ≥65 000 sont masqués. Les positions détectées reviennent en coordonnées natives par `2*x+0,5`. Ici, la virgule indique la partie décimale. Dans une expression Python, écrire 0.5 pour une moitié. Seules ces positions sont transformées pour mesurer les trajectoires ; les FITS exacts ne sont jamais réécrits. L'interpolation du GIF est uniquement un outil d'affichage.

![Exercice fictif de la nouvelle recette : brut à gauche, affichage aligné à droite](images/exemple-pilote-seestar.gif)

*Animation calculée sur des images inventées ; aucune fausse capture d'écran. Le cercle montre le candidat mesuré. Le GIF de la vraie série est un fichier distinct, gardé localement. La cadence de 0,6 seconde par pose est artificielle.*

### Trois commandes pour commencer, puis deux témoins

Depuis la racine du projet, avec les dépendances déjà installées et des dossiers neufs :

```powershell
.\.venv\Scripts\python.exe examples/make_seestar_pilot_demo.py local/pilote-exercice
.\.venv\Scripts\python.exe examples/run_seestar_pilot.py local/pilote-exercice/plan/plan.json local/pilote-exercice/workset/workset.json local/pilote-exercice/audit/series.json --output local/pilote-exercice-analyse
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/pilote-exercice-analyse/pilot.json local/pilote-exercice-figures
```

Les trois codes attendus sont 0. Le générateur crée huit images Bayer fictives 512×512, cent étoiles et un mobile, avec dérive et rotation, prépare des copies puis les audite. La vérité reste dans un fichier séparé, que l'analyse n'ouvre pas. Le résultat attendu est un candidat et sept alignements acceptés ; le dessin donne un GIF, un graphique des contrôles et huit vignettes du candidat.

Refaire les commandes complètes du parcours avec `--case control` donne zéro candidat après une recherche achevée, codes 0/0/0. Avec `--case insufficient`, douze étoiles ne suffisent pas : code d'analyse 2, recherche bloquée, candidat `null`, GIF brut seulement ; les codes sont 0/2/0. Un résultat refusé n'est pas un zéro candidat. Les erreurs de lecture/intégrité peuvent garder un rapport `incomplete`, code 1 ; conserver cet essai avant de choisir une autre sortie. Le premier essai de génération avait passé un chemin au lieu du contenu de sélection à `prepare_workset` ; cet appel a été corrigé sur données fictives et le dossier partiel conservé, sans changement de seuil du moteur.

![Les contrôles réservés dans le nouvel exercice fictif](images/exemple-pilote-seestar-controles.png)

![Huit vignettes fictives pour revoir la trajectoire candidate](images/exemple-pilote-seestar-candidat.png)

*Le graphique ne remplace pas les exigences de couverture et d'effectif ; les vignettes utilisent un même champ et les positions mesurées. Les réponses inventées sont lues seulement par la vérification des résultats, jamais par la recherche ou le dessin.*

### Ce que l'essai réel a réellement vérifié

Le programme a réaudité le plan, le workset et les huit copies déjà locales, puis comparé ce nouvel audit à celui fourni. Les en-têtes, dates, dimensions et empreintes correspondent ; aucun chemin d'archive n'est ouvert. L'exécution réelle a bloqué toute ouverture ou sondage d'un volume externe, toute écriture FITS et toute connexion réseau. Aucun nouvel accès USB n'a été tenté.

Les sept modèles passent les critères prévus, sans abaisser un seuil : 64 à 77 contrôles associés par pose, neuf cellules et quatre quadrants, P95 d'environ 0,69 à 1,09 pixel natif sous la limite 1,5. Le champ commun est restreint par les transformations inverses de toutes les poses, avec marge native de 16 pixels. La recherche de trajectoires est terminée : **zéro candidat**, pas une analyse bloquée. Le GIF réel montre les huit images brutes et leur affichage aligné ; aucun cercle de mobile n'y est ajouté.

Les temps sont seulement les différences entre dates déclarées, pas des heures UTC corrigées ou des milieux de pose. Les champs de trajectoire utilisent des secondes déclarées. Le programme ne calcule aucune vitesse physique ou identification astronomique. Les copies sont hachées avant/après analyse et dessin et restent intactes. Le rapport de préparation précédent est conservé : son statut historique ne remplace pas le nouveau verdict dans `pilot.json`.

### Vérifications et limites

Les 19 nouveaux tests fictifs couvrent récupération du mobile connu, témoin sans candidat, refus d'effectif, retour au repère natif, transformation inverse, vrai domaine commun, masques, en-têtes/audit/empreintes incohérents, absence d'accès archive/vérité/réseau, lecture seule, sorties partielles et refus d'écrasement. Une première exécution des tests n'a pas pu créer ses dossiers temporaires à cause des droits Windows ; une nouvelle sortie locale et les droits de création nécessaires ont permis de les exécuter. Ce problème d'environnement n'est pas présenté comme un échec scientifique.

La vérification finale a abouti depuis le commit propre **`80ada2e`** : **335 tests en 83,31 secondes**, neuf nouvelles commandes aux codes attendus, dont 2 pour le refus. Les huit FITS du nominal, ses modèles/positions/candidat et les trois figures publiques sont identiques. Les trois cas donnent respectivement un candidat, zéro et une recherche bloquée. Le pilote réel reproduit conserve les sept modèles, positions et zéro candidat ; ses trois figures privées, dont le GIF de huit poses à 600 ms, sont identiques. Les huit copies restent intactes et les gardes n'enregistrent aucune tentative d'accès externe ou d'écriture FITS. La provenance du rapport suit le commit propre, sans être annoncée octet pour octet identique au premier rapport de développement.

Les 39 commandes pédagogiques antérieures conservent leurs preuves précédentes ; elles n'ont pas été toutes rejouées pour ce lot. Les contrôles publics portent sur 175 fichiers et 32 ancres Markdown ; les deux PNG CC0 restent identiques et sans métadonnées intégrées. Les GIF et rapports réels restent sous `local/`, avec leur provenance ; seules les trois nouvelles figures fictives sont copiées dans la documentation. L'autorisation CC0 des deux PNG réels existants ne publie pas les nouveaux GIF ou coordonnées. Aucun essai avec un enfant ou sur un ordinateur vierge n'est revendiqué.

Un résultat zéro dans huit images ne mesure ni taux de faux positifs ni probabilité de retrouver un objet. La luminosité, les vitesses accessibles, les masques, le Bayer et les étoiles proches limitent cette exploration. Le prochain protocole pourra évaluer la récupération d'injections sur copies réelles et la dépendance aux seuils, en conservant ce premier essai inchangé. Aucune découverte ni soumission scientifique n'est annoncée.

## 23. Publier les exemples réels autorisés sous CC0

Le mainteneur a réaffirmé le 17 novembre 2026 que ses images peuvent être publiées dans le domaine public et servir d'exemples. Cette autorisation couvre aussi le GIF du pilote et ses illustrations. Le plan **`5c662ae`** a été committé, publié et vérifié avant le code de diffusion. La [notice CC0](images/reels/LICENCE.md) liste maintenant exactement cinq médias : les deux PNG précédents, le GIF réel avant/après, sa première vue et le graphique réel des contrôles. Les anciens PNG et leurs empreintes sont conservés.

### Regarder le vrai ciel, puis comprendre le dessin

![Huit vraies poses Seestar avant et après alignement, publiées sous CC0](images/reels/seestar-pilote-cc0.gif)

*Observation réelle, pas un exercice inventé ou une capture d'écran. À gauche, les poses brutes ; à droite, leur affichage aligné. Huit vues, 0,6 seconde par vue, répétées en boucle. C'est une cadence de lecture choisie pour regarder, pas la cadence du télescope. Les étoiles sont alignées par les modèles déjà contrôlés ; aucun mobile n'a été détecté par cet essai.*

Imagine que tu remets des feuilles transparentes au même endroit pour comparer leurs points. L'affichage de droite fait quelque chose de semblable. Il utilise une interpolation pour dessiner les pixels à leur nouvelle place ; cette image dessinée ne sert pas à mesurer les trajectoires. La recherche du lot précédent utilisait les positions mesurées, sans réécrire les FITS. Publier le GIF ne relance pas la recherche et ne change pas son résultat : **zéro candidat aux seuils prévus**.

![Contrôles sur les vraies étoiles réservées, illustration CC0](images/reels/seestar-pilote-controles-cc0.png)

À gauche, chaque point mesure le P95 des erreurs sur les étoiles témoins d'une pose, en pixels de la photo originale ; il reste sous la limite rouge. À droite, la barre compte les témoins associés, au-dessus du minimum dix. Les règles demandent aussi une bonne répartition dans le champ. Ce graphique vient du vrai rapport du pilote, sans fabriquer de valeurs et sans fournir ses positions ou en-têtes privés.

### Préparer un rendu autorisé

Le mode habituel garde un titre privé pour les observations réelles. Si le propriétaire autorise leur diffusion sous CC0, l'option explicite prépare un rendu public depuis le rapport et les copies déjà locales :

```powershell
.\.venv\Scripts\python.exe examples/plot_seestar_pilot.py local/mon-pilote/pilot.json local/mon-pilote-cc0 --public-cc0
```

Les noms ci-dessus sont des exemples : il faut ses propres résultats réels préparés et une sortie neuve. Ce n'est pas une commande à ajouter à l'exercice fictif ; elle refuse les rapports fictifs et les images marquées comme inventées. Tu peux déjà regarder les médias CC0 fournis dans ce dépôt sans posséder les FITS privés. Les commandes des exercices et leurs réponses restent inchangées.

Le programme vérifie les empreintes, lit les copies en lecture seule et crée des titres « images réelles — CC0 1.0 ». Il enlève les métadonnées héritées des PNG. Le GIF garde les informations nécessaires à ses couleurs, huit vues, durées et boucle, mais ni commentaire, EXIF ou XMP privé. Le journal `figures.json` reste local : il ne faut pas le copier avec les images publiques. La notice donne les noms, empreintes, provenance, transformations et licence des seuls médias diffusés.

### Vérifier avant de publier

Les trois nouveaux tests emploient uniquement des pixels inventés, même pour simuler une entrée réelle sans marqueur : refus d'un rapport fictif, refus d'un rapport mal étiqueté dont les images sont fictives, export sans métadonnées privées et conservation des entrées. Les **338 tests passent en 78,93 secondes**. Les nouveaux PNG réels sont RGB sans métadonnées intégrées ; le GIF a huit vues de 600 ms et une boucle. Les deux PNG initiaux, le rapport du pilote et les huit copies sont inchangés. Les gardes ne relèvent aucune tentative d'accès externe ou d'écriture FITS ; aucune nouvelle analyse n'est exécutée.

La reproduction a abouti depuis le commit propre **`305eeed`** : trois nouveaux médias CC0 identiques par empreinte, deux PNG précédents inchangés, trois rendus privés par défaut identiques au lot 16. Les cinq empreintes de notice et 36 ancres Markdown sont vérifiées ; rapport et huit copies sont intacts, sans nouvelle recherche. Les gardes du rendu CC0 n'enregistrent aucune tentative d'accès externe ou d'écriture FITS. Les 178 fichiers publics sont revus avant publication ; les journaux restent sous `local/`.

Les sources des moteurs, le verdict de recherche et les anciennes preuves restent inchangés. Les tests et les exemples fictifs sont distincts des observations CC0 ; les FITS, dates d'observation, chemins, coordonnées et rapports restent ignorés. Les pixels célestes autorisés sont volontairement publics ; ils ne sont pas présentés comme anonymisés. Cette vérification ne revendique pas un essai de compréhension avec un enfant ou sur un ordinateur vierge.

## 24. Chercher des points ajoutés au fond Seestar

**Ce nouvel essai retrouve 10 mobiles artificiels sur 36 sur le fond réel, avec 26 manques et zéro indisponible.** Il ne découvre aucun objet : le témoin sans ajout reproduit exactement le pilote naturel à zéro candidat. Le plan [**`9344495`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/9344495d49d8051e74663ab41e49de6ce05286eb) a été committé et publié sur `codex/injections-seestar` avant le code. La [méthode détaillée](INJECTIONS-SEESTAR.md) et la [mission dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--retrouver-des-points-ajoutés-exprès) expliquent les cinq nouvelles commandes.

### Pourquoi ajouter un point que l'on connaît ?

Imagine que nous cachons un petit point dans plusieurs photos, en le faisant avancer. Nous savons où nous l'avons mis, mais le chercheur de points ne reçoit pas ces réponses. Il trouve d'abord ses candidats. Ensuite seulement, nous vérifions ce qu'il a retrouvé, ce qui manque et ce qui est sans correspondance. Cette méthode aide à comprendre les limites d'un résultat « zéro candidat » sur une série naturelle.

![Témoin, point faible et point plus brillant sur un fond entièrement fictif](images/exemple-injections-animation.gif)

*Images et ajouts entièrement fictifs pour le parcours public. Vert : réponse d'injection ajoutée au dessin après recherche et score ; cyan : candidat effectivement associé. Aucun cercle vert n'est une détection inventée. La lecture de 0,6 seconde par pose est artificielle ; l'interpolation sert seulement à l'affichage.*

### Garder le recalage, les seuils et les originaux

Nous conservons les huit modèles déjà acceptés du pilote, le détecteur et l'association, vérifiés par empreintes. Cet essai mesure donc la récupération **conditionnellement au recalage gelé**, pas la capacité de toute la chaîne à recalculer un bon alignement en présence d'un mobile. Les positions d'injection sont ramenées dans chaque pose par l'inverse des mêmes modèles : leur erreur astrophysique n'est pas testée par cette construction.

Trois pics (3/6/12 fois le bruit de première pose), quatre vitesses (0,03/0,15/0,5/1,2 pixel natif par seconde déclarée), trois départs/directions fixes donnent 36 séries à un ajout, plus un témoin. Le pic n'est pas un signal/bruit étalonné. Le point gaussien a sigma 2,2 pixels natifs, tronqué à cinq sigma ; il est ajouté aux plans d'intensité 2×2 float32 dans de nouveaux `.npy` locaux. Aucun FITS n'est réécrit, aucun marqueur synthétique ou faux temps n'est ajouté aux observations. Les masques et confusions avec les étoiles sont conservés, sans repositionnement après résultat.

Un voisinage hors du champ commun avec marge native 32 pixels rend le cas indisponible. La recherche conserve ensuite les mêmes seuils, domaine commun et associations du pilote, sans troncature silencieuse. Le modèle d'ajout ne simule ni réponse Bayer, bruit de photons supplémentaire, PSF instrumentale étalonnée ou traînée intra-pose. Les temps restent déclarés et non qualifiés.

### Refaire les cinq étapes sur un fond inventé

Depuis la racine, avec dépendances installées et sorties neuves :

```powershell
.\.venv\Scripts\python.exe examples/make_injection_background.py local/injections-exercice-fond
.\.venv\Scripts\python.exe examples/injection_recovery.py generate local/injections-exercice-fond/pilot/pilot.json local/injections-exercice-suite
.\.venv\Scripts\python.exe examples/injection_recovery.py analyze local/injections-exercice-suite/manifest.json local/injections-exercice-analyse
.\.venv\Scripts\python.exe examples/injection_recovery.py score local/injections-exercice-suite/manifest.json local/injections-exercice-suite/truth.json local/injections-exercice-analyse/analysis.json local/injections-exercice-bilan
.\.venv\Scripts\python.exe examples/plot_injection_recovery.py local/injections-exercice-bilan/score.json local/injections-exercice-figures
```

Les cinq codes attendus sont **0**. Le fond fictif comprend cent étoiles hors des trois couloirs d'injection, bruit et dérive/rotation inventés. La génération écrit 296 plans dérivés, le manifeste et la vérité séparée. L'analyse ne reçoit pas le fichier de vérité et gèle tous ses résultats avant le score. Le score apparie au plus un candidat par injection sur au moins cinq points, RMS ≤1 pixel natif et erreur vectorielle de vitesse ≤0,05 pixel par seconde déclarée. Le dessin révèle ensuite les réponses pour les cas faible/brillant à vitesse 0,5 et position 1, préchoisis avant mesure.

Résultat fictif : **12/36 retrouvées, 24 manquées, zéro indisponible**, témoin sans candidat. Les trois brillantes à vitesse 0,5 sont retrouvées et aucun ajout trop lent à 0,03 n'est récupéré. Les cas faibles manqués restent publiés. Les couloirs dégagés simplifient cet exercice ; il ne représente pas toute la confusion du fond réel.

![Bilan calculé sur le nouveau fond entièrement fictif](images/exemple-injections-carte.png)

*Chaque case utilise les trois positions prévues. Les cas bloqués restent affichés et ne sont pas transformés en recherches à zéro. Trois trajets sur les mêmes images ne sont pas des observations indépendantes, ni une probabilité universelle de détection.*

### Résultat sur le fond réel et fichiers conservés

Les 36 injections sont testables. Pics 3 : aucune retrouvée ; pics 6 : une à vitesse 0,5 et une à 1,2 ; pics 12 : deux à 0,15, trois à 0,5 et trois à 1,2. Aucun ajout à 0,03 n'est récupéré. Total : **10 retrouvées, 26 manquées, zéro indisponible**. Le témoin garde exactement les détections et trajectoires du pilote initial, avec zéro candidat ; aucun candidat non associé n'apparaît dans ce lot. Sur fond réel, un éventuel non-associé resterait d'origine inconnue, pas un faux positif établi.

Les deux fonds, leurs bruits et leurs temps déclarés diffèrent : les 12/36 et 10/36 ne comparent pas statistiquement l'efficacité de deux capteurs. Le tableau complet est dans le document de méthode ; les rapports, positions, dérivés et animations mixtes restent privés sous `local/`, avec titre explicite « fond réel + ajouts artificiels ». Les trois nouvelles figures publiques sont entièrement fictives ; les cinq médias réels CC0 existants restent inchangés. Aucune lecture USB ou connexion réseau d'analyse, aucune écriture FITS ; copies et rapport naturel intacts.

### Vérifications et prochaines décisions

Les 19 nouveaux tests sont entièrement fictifs : récupération nominale et vitesse trop lente, amplitude/masque et transformation inverse, appariement unique, absence d'accès à la vérité/archives/réseau, déterminisme, refus de modèles/chemins/empreintes/pickle, limites et interruptions. Une analyse incomplète ou modifiée ne peut pas être scorée ; tous les cas bloqués gardent des candidats `null`, même dans les comptes globaux inconnus. Le code 2 signale des cas indisponibles ou l'échec des critères de l'exercice fictif ; le code 1 conserve les erreurs/incomplétudes. Choisir une nouvelle sortie après correction, sans effacer les essais.

La suite complète a passé **357 tests en 123,13 secondes depuis le commit propre `7c663f7`**. La revue interne a renforcé la vérification des temps relatifs contre les dates déclarées des copies ; un test refuse leur divergence, et les données du lot restent cohérentes. L'inspection des premières vignettes montrait peu les points faibles ; le contraste d'affichage a été rendu lisible avec des limites fixées au fond de première pose −3 sigma et +15 sigma, communes aux trois vues. Le détecteur, les mesures et les résultats restent inchangés ; le contrôle de dessin et la suite sont rejoués après ces ajustements.

La reproduction depuis ce commit propre a réussi : cinq nouvelles commandes aux codes 0, **296 dérivés et 37 résultats individuels identiques par fond**, mêmes bilans et trois figures identiques pour chaque fond. Les huit FITS de l'exercice, les huit copies réelles, le pilote naturel et les cinq médias CC0 sont intacts. Aucune tentative d'accès externe ou d'écriture FITS ; 186 fichiers publics et 39 ancres Markdown vérifiés. Les 48 commandes précédentes conservent leurs preuves sans être toutes rejouées. La provenance change avec le nouveau commit et les chemins de sortie, pas les résultats ; les rapports agrégés ne sont pas présentés comme tous identiques octet pour octet.

Ce premier bilan indique des manques dans les conditions prévues, sans magnitude limite ou efficacité universelle annoncée. Toute nouvelle PSF, trajectoire ou modification de seuil demandera un protocole préenregistré ; les seuils ne sont pas abaissés pour faire réussir ce lot. L'intégration passe par la [PR nº 1](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/1) de la branche dédiée vers `main`, avec revue interne des 22 fichiers et conservation des commits de protocole. Les tests sont locaux ; aucun contrôle automatique GitHub n'est configuré à cette étape. Aucun essai avec un enfant, sur ordinateur vierge ou revue scientifique indépendante n'est revendiqué ; les mesures restent exploratoires et les données mixtes privées.

## 25. Diagnostiquer les 26 manques avec les positions gelées

**Les 26 manques du fond réel sont réconciliés : neuf ajouts sont hors de la plage de vitesse prévue ; les 17 autres n'ont pas assez de positions proches enregistrées dès la détection.** Aucun seuil n'a changé et aucune recherche n'a été relancée. Le plan [**`b69ca08`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/b69ca0894acb40c404856ecf482eaf014e799332) a été committé, publié et contrôlé sur `codex/diagnostic-manques` avant le code. Le [diagnostic détaillé](DIAGNOSTIC-MANQUES.md) donne les règles ; la [nouvelle mission dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--comprendre-les-points-manqués) explique les deux commandes.

### Suivre trois portes sans refaire le travail

Nous lisons les tableaux déjà gelés : détections ramenées dans la référence par le modèle accepté, points du champ commun, points conservés après le filtre stationnaire. Nous vérifions les empreintes et les sous-ensembles ordonnés, avec une tolérance numérique de 10⁻⁹ pixel qui ne déplace aucune position. Les effectifs retirés doivent correspondre. Les fonctions de détection, filtrage et association ne sont pas appelées.

Pour chaque image, nous comparons les distances à l'ajout connu après la recherche. Le voisinage principal de 1,5 pixel natif reprend le rayon d'association existant ; le contexte de 3 pixels reprend le rayon stellaire existant. Les cinq images et 40 secondes déclarées restent les conditions de support. Une proximité ne prouve pas que le point enregistré est l'ajout. Si les deux rayons indiquent des étapes limitantes différentes, le diagnostic conserve l'ambiguïté.

![Diagnostic calculé sur les tableaux du jeu entièrement fictif](images/exemple-diagnostic-manques.png)

*Le jeu fictif garde 24 manques et douze récupérations. Le fond réel garde 26 manques et dix récupérations ; il n'est pas représenté par cette figure publique. Un constat principal n'est pas une cause physique démontrée et ne cache pas les preuves aux autres étapes.*

### Deux commandes après le score de l'exercice

Depuis la racine, avec l'exercice d'injection précédent terminé et de nouvelles sorties :

```powershell
.\.venv\Scripts\python.exe examples/diagnose_injection_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques
.\.venv\Scripts\python.exe examples/plot_miss_diagnostics.py local/exercice-diagnostic-manques/diagnostic.json local/exercice-diagnostic-figures
```

Les deux codes attendus sont **0**, avec neuf vitesses hors domaine et quinze supports limités dès la détection dans ce jeu fictif. La première commande vérifie le score et tous les candidats gelés avant d'ouvrir les réponses. Elle contrôle l'appariement mathématique existant, puis écrit `diagnostic.json`, `diagnostic.csv` et `report.md`. La seconde charge les pixels uniquement pour dessiner, avec modèle et contraste d'affichage gelés ; elle écrit un diagramme et une planche de huit vues par catégorie. Le premier identifiant lexical est choisi selon la règle publiée avant diagnostic.

![Ajout fictif trop lent, avec retrait stationnaire visible dans les tableaux](images/exemple-diagnostic-vitesse.png)

![Ajout fictif sans support suffisant dès les positions enregistrées](images/exemple-diagnostic-detections.png)

*Rond vert : réponse d'injection, pas une détection ni une taille physique. Cyan : point proche conservé ; orange : point proche retiré ; gris : point proche du témoin. Les marqueurs et la matrice utilisent 1,5 pixel ; le contexte à 3 reste dans le rapport. L'interpolation de pixels sert à regarder, jamais à rechercher. Les figures sont calculées, sans fausse capture d'écran.*

### Constats sur les 17 manques dans le domaine

Dans les deux rayons, neuf ajouts ont zéro image avec un point enregistré proche, quatre en ont deux, trois en ont trois et un en a quatre. Aucun n'atteint cinq images. Les nombres restent identiques au champ commun puis après filtre dans ces 17 cas : il n'y a pas de perte de support supplémentaire observée à ces étapes. Aucun point témoin n'est enregistré à moins de trois pixels de leurs positions. Cela ne démontre pas absence de confusion ou luminosité insuffisante : une source plus éloignée peut influencer les pixels et les critères internes du détecteur ne sont pas rejoués.

Les neuf vitesses trop lentes restent classées hors protocole, avec leurs autres pertes éventuelles visibles. L'exemple fictif brillant lent montre une présence proche dans huit images puis son retrait stationnaire ; la catégorie de protocole ne masque pas ce constat. Le score demeure dix ajouts artificiels retrouvés et 26 manqués, sans nouvelle trajectoire. Le témoin naturel reste exactement à zéro candidat. Les rapports, distances et vues mixtes réels restent locaux ; seuls le bilan agrégé et les trois nouvelles figures entièrement fictives sont publics, avec les cinq médias CC0 existants inchangés.

### Tests, préservation et limites

Les **381 tests** incluent 24 nouveaux cas entièrement fictifs : étapes connues, effectif/durée, voisinages ambigus, vitesse et durée hors domaine, proximité de témoin seulement possible, tableaux filtrés incohérents, scores incomplets/modifiés et refus de chemins externes. Des gardes remplacent les fonctions de recherche, de lecture de pixels et de réseau : elles échoueraient si le diagnostic les appelait. L'exécution réelle relève zéro appel de recherche ou d'analyse de pixels, zéro accès externe/réseau et zéro écriture FITS/NPY. Les rapports, dérivés, copies et candidats restent intacts.

Deux premiers tests partageaient une même liste de coordonnées entre étapes ; des copies indépendantes ont corrigé ces scénarios inventés, sans modification du moteur ou des résultats. Les 24 tests puis la suite complète passent. Une incohérence ou une erreur donne le code 1 et peut conserver `incomplete` avec son progrès ; un diagnostic incomplet ne peut pas être dessiné comme complet. Les sorties existantes ne sont pas écrasées. Le code 0 signifie seulement que le diagnostic est terminé, même si certaines causes restent inconnues.

La reproduction a abouti depuis le commit propre **`234c439`** : **381 tests en 120,42 secondes**, deux nouvelles commandes aux codes 0, mêmes diagnostics des 36 injections de chaque fond, mêmes bilans (24 manques fictifs, 26 sur fond réel) et trois figures identiques pour chaque fond. Les scores, candidats, dérivés, copies et cinq médias CC0 sont intacts ; aucun appel de recherche/analyse de pixels pour le diagnostic, accès externe/réseau ou écriture FITS/NPY n'est enregistré. Les 193 fichiers publics et 43 ancres Markdown sont contrôlés.

Les 53 commandes antérieures conservent leurs preuves sans être toutes rejouées ; aucune nouvelle injection réelle n'est générée. La provenance du nouveau diagnostic change avec le commit, sans présenter tous les rapports comme identiques octet pour octet. L'intégration passe par la [PR nº 2](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/2) vers `main`, avec revue interne des 20 fichiers et fusion conservant le commit de planification. Les tests sont locaux ; aucun contrôle automatique GitHub n'est configuré. Le contrôle distant vérifie ensuite la publication. La version reste 0.10.0a1 ; aucun essai avec un enfant, sur ordinateur vierge ou validation scientifique indépendante n'est annoncé.

## 26. Tracer les portes internes du détecteur inchangé

Le plan [**`08219f0`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/08219f018968d05479248fab4277144f8c93d45a) et le fonctionnement autonome ont été committés, publiés et contrôlés avant le code. Trois agents travaillent sur des fichiers distincts : recettes de diagnostic, tests et nouveau banc fictif, documentation et dessins. Le coordinateur intègre les résultats et contrôle la publication. Leur revue reste interne et ne vaut pas validation scientifique indépendante.

### Pourquoi ouvrir un nouveau carnet ?

Le lot 19 lisait des tableaux gelés sans analyser les pixels. Il constatait que 17 ajouts dans le domaine manquaient déjà de points proches à la sortie du détecteur. Cette sortie avait pourtant passé des critères internes qu'il ne voyait pas. Le lot 20 **rejoue le même détecteur pour tracer ces critères**, sans changer les seuils ni refaire les associations de trajectoires.

![Schéma conceptuel des portes internes, sans observation réelle](images/exemple-trace-portes.svg)

Le carnet garde les maxima bruts proposés par Photutils 3.1.1, leurs centres et mesures de forme, les valeurs non finies, les motifs cumulés de rejet et la marge finale. Il conserve masque, fond/bruit et paramètres du moteur. Le seuil effectif interne est enregistré séparément du seuil d'entrée ; ni l'un ni l'autre n'est un pic de source ou une magnitude limite. L'accès à l'interface interne est isolé et vérifié pour cette version.

La reconstitution des portes doit retrouver la sortie du détecteur. Pour les caches du pilote, cette sortie doit aussi correspondre aux positions déjà enregistrées, à 10⁻⁹ pixel près pour la sérialisation. Une divergence bloque le bilan ; aucune position n'est ajustée pour réussir. Les maxima sont proposés sans fournir les réponses au chercheur, puis les traces sont comparées aux ajouts connus. Les rayons natifs 1,5 et 3 pixels restent ceux du diagnostic ; graine du maximum et centre mesuré restent distincts.

### Trois commandes sur un nouveau banc fictif

Douze images 96 × 96, six situations et graines 2026111701/2026111702, sont indépendantes des positions réelles. Le bruit est apparié entre les situations d'une même graine. Nous conservons les cas faible/brillant, défaut ponctuel, étiré, bord et masqué, sans transformer leurs noms en résultats attendus obligatoires.

```powershell
.\.venv\Scripts\python.exe examples/make_detector_trace_demo.py local/exercice-trace-images
.\.venv\Scripts\python.exe examples/trace_detector_decisions.py local/exercice-trace-images/manifest.json local/exercice-trace-images/truth.json local/exercice-trace-bilan
.\.venv\Scripts\python.exe examples/plot_detector_trace.py local/exercice-trace-bilan/trace.json local/exercice-trace-figures
```

Les trois codes attendus sont 0 sur le banc complet. Le générateur écrit un manifeste, douze NumPy fictifs et les réponses séparées. La trace examine toutes les images avant la lecture des réponses et écrit `trace.json` et `report.md`. Les dessins reprennent seulement les traces complètes et les pixels d'affichage, sans rappeler le détecteur ; `figures.json` conserve les empreintes des figures. Les nouvelles sorties ne doivent pas déjà exister.

![Présences proches à chaque porte, calculées sur les douze images fictives](images/exemple-trace-portes-calcul.png)

![Les six situations fictives de la première graine prévue](images/exemple-trace-situations.png)

*Les images sont calculées, sans fausse capture. Rond vert : position inventée connue, pas une détection ; orange : sommet proposé ; cyan : centre conservé ; rose : centre rejeté. Les deux figures viennent du banc entièrement fictif. Le schéma des portes est conceptuel. Un sommet et son centre peuvent être à des endroits différents ; une présence proche n'établit pas une identité.*

Les trois commandes ont abouti avec les codes 0 sur ce nouveau banc. Les douze listes finales sont identiques au détecteur habituel. Aux deux rayons : deux brillants retenus, deux rejets de netteté sur les défauts, deux rejets de rondeur sur les étirés et deux rejets de marge aux bords. Les deux faibles et les deux masqués n'ont pas de maximum brut proche. Les figures ont été inspectées visuellement ; leurs noms de scénario ne remplacent pas ces constats mesurés et ne prouvent pas une cause générale.

### Reprendre les rapports locaux existants

```powershell
.\.venv\Scripts\python.exe examples/trace_scored_misses.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques
```

Ces chemins sont ceux de l'exercice fictif, pas des observations. La recette valide les rapports liés et les 37 résultats gelés avant de lire les réponses, puis travaille sur les dérivés déjà locaux. Elle ne recalcule ni modèles, association, filtre stationnaire ou injection réelle. Les copies, scores et candidats sont préservés ; les nouveaux rapports détaillés réels restent ignorés sous `local/`. Aucun accès USB ou réseau d'analyse n'est nécessaire.

Le rejeu réel des 17 manques représente 136 situations image-ajout, avec listes finales identiques aux positions gelées. Aux deux rayons, 115 situations n'ont aucun maximum brut proche et 21 ont un centre retenu proche ; aucun rejet de forme ou de marge proche n'est observé dans ce lot. Nous localisons donc une absence amont, sans démontrer la cause de cette absence. Les mêmes huit fonds sont réutilisés ; ces 136 situations ne sont pas des expériences indépendantes. Les neuf exclusions de vitesse et les dix récupérations restent inchangées, de même que le témoin naturel sans candidat.

### Garder les inconnues visibles

L'absence de maximum brut proche reste une absence observée à cette porte. Elle ne démontre pas à elle seule un signal trop faible, un seuil trop élevé, un effet de séparation ou une confusion. Les critères de forme peuvent se cumuler ; ils décrivent des décisions numériques, pas nécessairement une cause physique. Les colonnes d'une même série ne constituent pas des essais indépendants et ce banc ne qualifie pas la sensibilité du Seestar.

Une entrée modifiée ou incompatible, une divergence du rejeu ou une erreur donne un refus et peut laisser une sortie partielle. Conserver cet essai ; corriger la cause puis choisir une nouvelle sortie. Un état incomplet ne peut pas être dessiné comme terminé. La [nouvelle mission dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--ouvrir-le-carnet-du-détecteur) et les [détails de la trace](TRACE-DETECTEUR.md) expliquent les mots, commandes et limites. Aucun essai de compréhension avec un enfant ou sur ordinateur vierge n'est revendiqué.

Les 42 nouveaux cas fictifs passent en 25,32 secondes. La revue interne des trois agents a notamment renforcé les refus de protocoles incomplets, la comparaison en coordonnées natives et la cohérence des dessins. Les refus Windows des premiers dossiers temporaires ont été conservés ; une relance autorisée a réussi, sans changer le moteur. Le premier parcours de trois commandes a les codes 0. Sur le banc, les deux rayons donnent deux points retenus, quatre rejets de forme, deux de marge et quatre absences de maximum proche. Les schémas et figures ont été inspectés ; ce bilan ne constitue pas une qualification instrumentale.

### Vérification finale et publication

Depuis le commit propre **`f6ec207`**, les **423 tests passent en 139,60 secondes**. Les trois nouvelles commandes du parcours ont été extraites du guide et exécutées dans des dossiers neufs : codes 0, douze images et traces identiques, deux figures PNG identiques par empreinte. Le rejeu protégé réel reproduit les 17 cas et leurs 136 traces, toujours 115 absences de maximum brut proche et 21 points retenus aux deux rayons. Les positions, anciens scores/candidats, dérivés, copies et cinq médias CC0 restent intacts ; 360 entrées et notices/médias sont contrôlés.

Les gardes relèvent zéro appel d'association, filtre stationnaire ou injection, zéro accès externe/réseau et zéro écriture FITS/NPY. Le détecteur relit les pixels autorisés pour cette trace ; les dessins ne le rappellent pas. Les 202 fichiers publics, les 44 ancres, les notices et les liens sont revus. Les 55 anciennes commandes gardent leurs preuves sans être toutes rejouées ; aucune nouvelle injection réelle n'est créée. Branche dédiée, PR et revue interne précèdent l'intégration puis le contrôle distant ; les tests sont locaux, aucun contrôle automatique GitHub n'est configuré. Les trois agents n'apportent pas une validation scientifique indépendante et aucun essai avec un enfant ou sur Windows vierge n'est revendiqué.

La [PR nº 3](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/3) permet de relire les 24 fichiers modifiés. La fusion conserve le commit du plan publié avant code, puis le coordinateur vérifie le commit sur GitHub et la copie locale de `main`.

## 27. Suivre les portes avant les maxima proposés

Le plan [**`4a5bd4b`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/4a5bd4b9161056e2ac81d429c130e421801bc0be) et le prolongement du mandat de trois agents ont été committés, publiés et contrôlés avant le code. Diagnostic, vérification et pédagogie travaillent sur des fichiers distincts ; le coordinateur intègre et publie après revue. Les [détails du lot](ABSENCES-MAXIMA.md) et la [nouvelle mission dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--comprendre-pourquoi-aucun-sommet-nest-proposé) expliquent les mots et les commandes.

Le lot 20 avait conservé 115 situations sans maximum brut proche et 21 avec point retenu, sur les huit fonds des 17 cas. Le lot 21 suit les portes en amont sans changer ces cohortes, les paramètres ou les scores. Les 115 situations ne sont pas 115 objets ou expériences indépendantes. Une explication interne peut rester incomplète sans devenir une réussite scientifique.

![Les portes avant la proposition d'un maximum, schéma conceptuel](images/exemple-maxima-portes.svg)

### Rejouer toutes les cartes avant de regarder les réponses

La nouvelle recette conserve masque, fond/bruit, noyau et seuil effectif du détecteur. Elle suit comparaison au maximum circulaire, retrait du masque, bord de bibliothèque, comparaison stricte `valeur > seuil`, regroupement des plateaux et départage des égalités. Les fonctions internes de Photutils 3.1.1 et la source de convolution sont identifiées par version et empreintes. Le remplacement des pixels masqués dans le chercheur est conservé ; aucune source n'est forcée aux réponses.

Les graines proposées doivent retrouver la liste complète et ordonnée de la bibliothèque et de la trace précédente. Les positions finales doivent retrouver celles déjà gelées à 10⁻⁹ pixel natif près. Une divergence bloque le bilan ; aucun déplacement ou assouplissement n'est appliqué pour réussir. Les cartes sont calculées sans les positions injectées, qui ne servent ensuite qu'à lire les échantillons dans les rayons natifs de 1,5 et 3 pixels.

Le rapport conserve effectifs par porte, première porte vide, obstacles simultanés, réponse du meilleur échantillon et voisin plus élevé lorsqu'observable. Un premier effectif nul est un constat d'étape, pas une cause physique exclusive. La réponse convoluée n'est ni un flux calibré, un rapport signal/bruit photométrique ou une magnitude. Mesurer un voisin ne prouve pas son identité ou son rôle causal unique.

### Trois commandes sur un nouveau banc fictif

Douze images de 96 × 96 utilisent les graines 2026111801/2026111802 et six fabrications fixées avant analyse : source brillante isolée, faible, voisin plus brillant, masquée, bord de bibliothèque et plateau/égalité. Les bruits sont appariés par graine. Les noms ne garantissent pas le verdict ; les sorties réellement obtenues sont conservées.

```powershell
.\.venv\Scripts\python.exe examples/make_peak_absence_demo.py local/exercice-maxima-images
.\.venv\Scripts\python.exe examples/trace_peak_creation.py local/exercice-maxima-images/manifest.json local/exercice-maxima-images/truth.json local/exercice-maxima-bilan
.\.venv\Scripts\python.exe examples/plot_peak_absences.py local/exercice-maxima-bilan/trace.json local/exercice-maxima-figures
```

Les trois codes attendus sont 0 pour un lot complet et cohérent. Les réponses sont séparées du manifeste d'images ; elles ne sont lues par l'analyse qu'après le calcul des cartes. `trace.json` contient les preuves et `report.md` leur lecture. Le dessin produit `gates.png`, `examples.png` et un journal d'empreintes, sans rappeler le détecteur ni recalculer la convolution. Le schéma des portes est conceptuel ; les deux PNG viennent des pixels et traces fictifs, sans fausse capture d'écran.

Le premier parcours des trois commandes a les codes 0. Sur ce banc, les premières portes vides sont, à 1,5 pixel natif : huit maxima locaux et deux bords, avec deux maxima proposés ; à 3 pixels : cinq maxima locaux, deux bords et un seuil, avec quatre maxima proposés. Cela conserve les différences entre rayons et ne transforme pas les noms de fabrication en verdicts obligatoires. Les essais directs sur des cartes inventées permettent de vérifier séparément les plateaux et égalités, sans prétendre que le cas nommé plateau les illustre forcément dans ses pixels bruités.

![Comptages calculés à chaque porte sur le banc entièrement fictif](images/exemple-maxima-portes-calcul.png)

![Situations fictives, positions inventées et échantillons calculés](images/exemple-maxima-situations.png)

*Vert : réponse inventée, pas une détection. Carrés bleus : réponse au-dessus du seuil ; orange : sous ou égale. Rose : graine proposée ; jaune : voisin plus élevé enregistré. Le nombre est la meilleure valeur utilisée pour les pics divisée par le seuil effectif, sans unité photométrique. Une valeur supérieure à 1 ne garantit pas la comparaison locale ; une valeur négative ne représente pas une luminosité physique négative. La matrice utilise 1,5 pixel et la vue de contexte 3, clairement distingués.*

### Reprendre les caches existants

```powershell
.\.venv\Scripts\python.exe examples/diagnose_peak_absences.py local/exercice-injections-bilan/score.json local/exercice-diagnostic-manques/diagnostic.json local/exercice-trace-manques/trace.json local/exercice-maxima-manques
```

Ces chemins sont les exemples fictifs de référence. La recette vérifie les rapports liés et les traces individuelles gelées ; les nouveaux détails réels, positions, valeurs et journaux restent ignorés sous `local/`. Aucun accès USB, association, filtrage stationnaire, recalage ou nouvelle injection réelle n'est nécessaire. Les copies, scores, modèles et candidats sont préservés, avec contrôles d'empreintes avant et après.

Une sortie existante n'est pas écrasée. Une incohérence, entrée modifiée ou erreur donne un refus et peut conserver des produits incomplets. Conserver les messages et choisir une sortie neuve après correction ; une trace incomplète ne peut pas être dessinée comme terminée. Les étapes restent descriptives et la revue des trois agents reste interne, sans qualification scientifique indépendante, test avec un enfant ou essai sur ordinateur vierge revendiqué.

### Constats sur la cohorte réelle fixée

Les 115 absences sont réconciliées : premières portes vides à 1,5 pixel natif, **69 sans maximum local et 46 au seuil** ; à 3 pixels, **47 sans maximum local et 68 au seuil**. Vingt-deux situations changent de première porte avec le rayon, sans réglage différent du programme. Aucun blocage par masque ou bord n'est observé dans ces voisinages.

Les conditions indépendantes donnent, pour chacun des deux rayons, **105 situations sans aucun échantillon au-dessus du seuil**, et dix avec une réponse qui le dépasse mais sans maximum local proche. Ces comptes chevauchent les premières portes : ne pas les additionner ni les transformer en causes physiques exclusives. Les 136 situations utilisent les mêmes huit fonds et ne sont pas des essais indépendants.

Un voisin strictement plus haut est enregistré dans les dix situations au-dessus du seuil, aux deux rayons de lecture. La trace le mesure dans le voisinage prévu par le chercheur de maxima ; elle n'en identifie pas l'objet et n'en fait pas une cause physique unique.

Les 21 centres retenus proches restent en contexte : au petit rayon, vingt graines sont proches et une est hors du cercle malgré un centre ajusté proche ; au grand rayon les 21 graines sont proches. Cette différence de position n'est pas une nouvelle absence ou une modification des candidats. Les scores, modèles et fichiers d'origine restent intacts ; les nouvelles preuves individuelles réelles restent locales, sans publication de coordonnées privées.

### Vérifications, reproduction et publication

Les 48 nouveaux tests entièrement fictifs passent en 32,61 s, y compris les cartes fabriquées directement pour le seuil strict, les constantes, masques, bords, plateaux et égalités. La revue interne des trois agents a corrigé un drapeau de vérification des positions et renforcé le contrôle des neuf exclusions de vitesse, sans changer le détecteur. Un contre-exemple conserve l'obstacle du seuil malgré une première porte vide différente selon le rayon. Les nouvelles figures ont été inspectées, sans capture d'écran fabriquée.

Depuis le commit propre **`f1f159f`**, les **471 tests passent en 172,63 secondes**. Les trois commandes du parcours, extraites du guide et exécutées dans de nouveaux dossiers, donnent 0 ; douze images et traces fictives et deux PNG sont identiques. Le rejeu protégé réel reproduit les 17 cas, 136 traces, cohorte 115 et contexte 21. Les 380 entrées, traces et notices/médias surveillés, dont les cinq médias CC0, restent intacts. Zéro association, filtre stationnaire, injection, accès externe/réseau et écriture FITS/NPY ; les pixels locaux sont bien relus pour la trace autorisée, jamais modifiés.

La revue publique porte sur 211 fichiers, 45 ancres, notices et liens. Les 58 anciennes commandes gardent leurs preuves sans être toutes rejouées ; aucune nouvelle injection réelle. Les erreurs donnent le code 1 et peuvent laisser un état incomplet ; le code 0 signifie seulement que le diagnostic ou le dessin est terminé. Version applicative, moteurs, seuils et scores inchangés. Branche dédiée, PR et revue interne avant intégration puis contrôle distant/local ; aucun contrôle automatique GitHub configuré, essai enfant/Windows vierge ou qualification scientifique indépendante annoncé.

La [PR nº 4](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/4) rassemble les 23 fichiers revus. La fusion vers `main` conserve le plan publié avant code ; le coordinateur vérifie ensuite le commit distant et la synchronisation locale.

## 28. Vérifier la détection à des vitesses astronomiques représentatives

Le plan [**`082e162`**](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/082e1623b6881eebb4c6903dd24f9964643c80ff) a été committé, publié et contrôlé avant le code. Trois agents travaillent sur l'expérience, le banc et les tests, puis les dessins et la pédagogie ; le coordinateur intègre et vérifie la publication. La revue reste interne.

### Le domaine est une condition d'aptitude

Nous conservons les moteurs et les bornes 0,1–1,5 pixel natif par seconde déclarée. L'échelle nominale est calculée par `206264,806247 × taille_pixel_mm / focale_mm`, depuis les déclarations cohérentes des copies. À 2,9 µm et 250 mm, elle vaut environ 2,393″/pixel natif ; la borne basse correspond à environ 861″/h. Les scénarios 10/30/60″/h sont hors de ce domaine, et 900″/h est un contraste rapide. Ce ne sont ni des éphémérides d'objets connus ni une calibration céleste ou horaire.

![Schéma conceptuel du domaine et des unités, sans observation réelle](images/exemple-realistes-domaine.svg)

Un test logiciel qui confirme ces exclusions ne rend pas le moteur apte à ces mouvements lents. Le retrait stationnaire peut également supprimer des points peu mobiles. Nous ne changeons pas ces règles après les résultats pour faire réussir l'expérience.

### Fabrication, recherche et score séparés

Chaque contexte comporte huit poses et 19 séries : un témoin sans ajout, seize cas angulaires (quatre vitesses, deux pics, deux trajets fixés) et deux contrôles techniques brillants à 0,5 pixel/s sans traînée. Les pics 6/12 fois le sigma initial réduit ne sont pas des magnitudes ou rapports signal/bruit photométriques. Les masques originaux et les modèles de recalage acceptés restent gelés ; aucune étoile n'est retirée grâce aux réponses connues.

Les seize cas angulaires utilisent une gaussienne sigma natif 2,2, moyennée sur sept positions pendant l'exposition déclarée. Le flux du modèle est conservé ; le pic peut s'étaler. Cette traînée simplifiée ne simule pas une PSF instrumentale exacte, la couleur Bayer ou le bruit de photons ajouté. Elle ne prouve pas que DATE-OBS soit un milieu de pose UTC.

Les nouveaux dérivés float32 sont écrits localement, sans réécrire de FITS. La génération range la vérité séparément ; l'analyse ne la reçoit pas et gèle les 19 résultats avec leurs empreintes. Le score ouvre ensuite les réponses et reprend l'appariement mathématique du protocole : cinq points, RMS de position ≤1 pixel natif et erreur vectorielle de vitesse ≤0,05 pixel/s déclarée. Retrouvé, manqué, indisponible et candidat non associé restent distingués ; un non-associé sur fond réel n'est pas automatiquement un faux candidat.

### Nouveau parcours fictif et nouvelles copies réelles

Le générateur fabrique deux fonds Bayer indépendamment inventés, graines 2026111901/2026111902, avec cadence fictive de 10 s, dérive et rotation. Les paramètres de fabrication et les deux trajets sont fixés avant analyse. Le [parcours dès 10 ans](DEMARRER-DE-ZERO.md#nouvelle-mission--chercher-à-la-bonne-vitesse) donne neuf commandes : fabrication commune, puis génération/analyse/score/dessin pour chacun des deux contextes. Les [instructions détaillées](MOBILES-REALISTES.md) donnent également les chemins de sortie et les limites.

Pour le réel, le coordinateur utilise le pilote local et des blocs déterministes issus des manifestes existants. L'autorisation nouvelle permet seulement la lecture des fichiers sélectionnés et leur copie locale, avec SHA historique/source avant/copie/source après, tailles et dates contrôlées. Aucun parcours récursif nouveau ou rapport/cache/dossier sur le support. Les analyses et reproductions suivantes utilisent les copies, avec refus du contexte si audit ou recalage insuffisant. Des blocs d'un même champ ne constituent pas automatiquement des nuits indépendantes.

Le [complément de plan `e823f6c`](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/e823f6c) a été publié avant la suite de l'expérience : le contexte C, bien que recalé et naturellement sans candidat, couvre 139,4 secondes déclarées, contre au plus 120 admises par la recette d'injection gelée. Les contextes A/B couvrent 88,3/87,6 secondes. Le refus C est conservé avec 18 injections indisponibles, sans raccourcir la série, assouplir le contrat ou choisir un autre bloc pour réussir. Un premier contrôle préparatoire s'est interrompu avant génération et est conservé ; la reprise garde le constat explicite. Seize nouvelles copies ont été préparées et revérifiées, sans écritures sur le support ; la suite ne consulte que les copies.

Les nouvelles figures publiques sont entièrement fictives ; les nouveaux détails, dérivés et médias réels restent locaux. Les cinq médias CC0 existants sont préservés. Aucun catalogue applicable d'objets connus n'est disponible localement pour ce lot : le contrôle positif naturel n'est pas réalisé et aucune identité n'est attribuée aux ajouts. Aucune requête privée n'est envoyée à SkyBoT ou Horizons. Une liste de candidats ou un GIF ne constitue pas une découverte ou qualification scientifique.

### Dessiner les résultats gelés

![Couverture du domaine et récupération calculées sur le premier contexte fictif](images/exemple-realistes-bilan.png)

![Exemples fictifs de déplacement, première vue](images/exemple-realistes-premiere-vue.png)

![Animation de huit vues, entièrement fictive](images/exemple-realistes-animation.gif)

Le dessin choisit avant résultat le témoin, les cas 30/900″/h à pic 12 et premier trajet, puis le premier contrôle technique. Les cercles verts révèlent les réponses après score ; les croix cyan montrent seulement les points des candidats associés. Les pixels sont interpolés pour l'affichage, avec contraste commun fixé au premier témoin, sans modifier les positions mesurées. La lecture du GIF à 600 ms par pose est artificielle.

Les trois sorties calculées et leurs empreintes sont conservées dans `figures.json`. Le dessinateur vérifie les rapports et leurs liens, les candidats gelés avant lecture des réponses, les trajets, le score mathématique et les bilans. Il ne relance aucune détection, suppression stationnaire, association ou injection. Une sortie incomplète n'est pas acceptée comme complète, une sortie existante n'est pas écrasée. Les états indisponibles restent indiqués au lieu d'être transformés en zéros.

### Constats sur les fonds réels

Les contextes A/B retrouvent respectivement **5/18 et 4/18 ajouts**, avec 13/14 manqués et aucun indisponible pour ces contextes admissibles. Chacun retrouve ses deux contrôles techniques mais **aucun des douze ajouts lents à 10/30/60″/h**. À 900″/h, A donne 3/4 (pic 6 : 1/2 ; pic 12 : 2/2) et B 2/4 (pic 6 : 0/2 ; pic 12 : 2/2). Les témoins reproduisent les pilotes naturels sans candidat et aucun candidat non associé n'est relevé. C conserve 18 injections indisponibles, sans mesure de récupération.

Ce résultat confirme l'inadéquation actuelle du domaine aux vitesses lentes choisies. Il ne prouve pas que les images soient dépourvues de mobiles, ni qu'un contrôle technique retrouvé soit un astéroïde identifié. Les blocs réutilisent le même champ et ne sont pas une population indépendante de nuits ; l'aptitude réelle globale n'est pas validée. Les données, nouveaux rapports et figures mixtes restent locaux, avec copies et anciens résultats préservés.

### Vérifications, reproduction et publication

Les 46 tests fictifs nouveaux passent en 37,02 s. Unités/domaine, traînée et flux du modèle avant masque, réponses séparées, intégrité et inconnues sont contrôlés. La revue des trois agents a renforcé les empreintes finales des 19 candidats, les groupes indisponibles et les bilans dessinés. Le refus de durée de C est conservé, sans élargir la limite de 120 s ou choisir un nouveau bloc. Les deux bancs fictifs donnent 3/18 et 2/18, avec 2/2 contrôles et 0/12 lents chacun, témoins sans candidat : fonctionnement logiciel vérifié, aptitude lente négative.

Depuis le commit propre **`61cac96`**, les **517 tests passent en 210,82 secondes**. Les neuf nouvelles commandes sont extraites du guide et aboutissent aux codes 0 dans des dossiers neufs : seize FITS fictifs identiques, 152 dérivés et 19 rapports candidats par fond, mêmes scores et trois figures par fond. Les deux fonds réels reproduisent A5/18 et B4/18, les 0/12 lents et 2/2 contrôles chacun, ainsi que le refus de C avec 18 indisponibles. Les deux PNG et le GIF publics correspondent exactement au premier fond fictif reproduit ; les huit vues et 600 ms de lecture artificielle sont vérifiés.

Les seize copies supplémentaires ont été prises depuis les seules sources sélectionnées dans le manifeste : mode `rb`, empreintes historique/source avant/copie/source après et taille/date inchangées. Aucun dossier, rapport ou cache créé sur le support. Les trois pilotes naturels donnent zéro candidat et les 24 copies réelles restent intactes. Toutes analyses et reproductions suivantes bloquent accès externe/réseau, écritures FITS et écritures d'anciens NPY ; seuls les nouveaux dérivés locaux sont écrits. Les gardes restent à zéro, 379 entrées anciennes et cinq médias CC0 préservés ; le support n'est pas relu pour reproduire.

Revue de 220 fichiers publics et 46 ancres, sans FITS/NPY privés suivis ; 61 commandes précédentes gardant leurs preuves sans être toutes rejouées. Erreur/incomplétude donne 1, indisponible ou critère fictif non satisfait donne 2 aux étapes concernées. Le code 0 peut accompagner une aptitude scientifique négative : il signifie que la procédure s'est achevée, pas que les mouvements lents sont couverts. Branche dédiée, PR et revue interne puis contrôle distant/local ; tests locaux, aucun contrôle automatique GitHub configuré, qualification scientifique indépendante ou essai avec un enfant/Windows vierge annoncé.

## 29. Adopter SemVer sans modifier les expériences gelées

Le mainteneur demande SemVer le 17 novembre 2026. Le plan **`f743e8b`** est committé, publié et contrôlé avant cette adoption. [VERSION](../VERSION) contient la version publique **0.10.0-alpha.1** ; [VERSIONING.md](../VERSIONING.md) définit surface publique, progression, correspondance Python et procédure de livraison. [CHANGELOG.md](../CHANGELOG.md) commence par les changements non publiés, sans inventer d'anciennes releases. Les consignes sont ajoutées à AGENTS et CONTRIBUTING.

![Exemple fictif pour apprendre les trois nombres de SemVer](images/semver-concept.svg)

La notation Python `0.10.0a1` reste dans le paquet et les anciens rapports, équivalente à la notation publique selon PEP 440. Le contrôle compare VERSION à `pyproject.toml`, `gar.__version__` et aux métadonnées installées avec `packaging.version.Version`, en plus de la syntaxe SemVer et des liens/XML. Aucun tag, release ou paquet n'est créé ici, aucun ancien résultat n'est réécrit. Les 517 tests et preuves scientifiques descriptives restent ceux du code propre `61cac96` ; le schéma est conceptuel et n'est pas une capture d'écran.

Contrôle effectué : les quatre sources concordent avec la version SemVer attendue et sa normalisation Python. La revue publique après ajout des documents porte sur 224 fichiers, notices, liens et XML valides. Les sources de l'application, recettes scientifiques et tests sont identiques au commit `61cac96` ; aucune nouvelle validation scientifique n'est déduite du changement de notation.

La [PR nº 5](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/5) rassemble les 27 fichiers modifiés, après revue interne. La fusion conserve les trois plans publiés avant leurs opérations ; le coordinateur vérifie ensuite le commit de `main` sur GitHub et la copie locale, sans créer de tag ou release.

## 30. Donner plus de temps aux déplacements lents

Le plan [0f06368](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/0f063684ec85495f4497348d18cbac566d41a2ea) précède le code du lot 23.
Le nouveau profil garde l'ancien moteur intact. Il demande huit photos réparties sur 1800 à 2700 secondes déclarées.
L'exercice fictif choisit un intervalle de cinq minutes, soit 35 minutes entre le départ et l'arrivée.

![Schéma des cinq étapes du profil lent, avec huit photos espacées de cinq minutes](images/exemple-lents-etapes.svg)

**Lire le schéma sans image.** Préparer et aligner huit photos. Ajouter douze points dans des dérivés distincts.
Chercher les candidats sans lire les réponses. Comparer ensuite les candidats aux réponses, puis expliquer tous les résultats.
Le témoin ne reçoit aucun ajout. Il montre les candidats déjà proposés dans le fond.

Une seconde d'arc mesure un angle très petit. L'échelle nominale vaut environ 2,393 secondes d'arc par pixel natif.
À 30 secondes d'arc par heure, un point avance d'environ 7,31 pixels en 35 minutes.
Cette comparaison plus longue permet d'essayer une recherche lente. Elle ne garantit pas la détection d'un objet réel.

Le profil distinct ne supprime pas d'abord les points proches des étoiles fixes.
Il compare un modèle fixe à un trajet linéaire. Le trajet doit expliquer suffisamment mieux les mesures, avec six photos au minimum.
Les règles et la formule sont dans [Essayer le profil pour les mobiles lents](MOBILES-LENTS.md).
Ce guide contient les neuf commandes du nouvel exercice, dans leur ordre d'exécution.
Chaque étape explique ses fichiers, ses contrôles et ses erreurs possibles.

Les deux fonds fictifs utilisent les graines réservées 2026112301 et 2026112302.
Le bilan distingue douze ajouts, six cas brillants, le témoin et les candidats non associés.
Les paramètres restent fixés avant ces essais. Un échec ou un contexte indisponible conserve son état.
Les réponses ne servent ni au recalage ni à la recherche.

La version publique de cette fonction compatible devient `0.11.0-alpha.1` selon SemVer.
Le paquet Python emploie l'écriture équivalente `0.11.0a1`.
VERSION, `pyproject.toml`, `gar.__version__` et les métadonnées installées concordent.
L'installation modifiable avec isolation aboutit après un premier essai sans isolation bloqué par l'absence de setuptools.
Les dépendances d'analyse restent inchangées. Ce changement ne crée aucun tag ou release.

Pour les données réelles, la sélection utilise le manifeste existant. Les seules sources choisies peuvent être copiées en lecture seule.
Les empreintes historique, avant copie, de la copie et après copie doivent correspondre.
Les analyses suivantes ne lisent que les copies locales. Les nouveaux détails réels restent privés.
Une série refusée ne devient pas un exemple remplacé après résultat.

### Résultats du nouveau profil

Les neuf commandes du guide donnent `0, 0, 0, 2, 0, 0, 0, 2, 0`.
Les deux codes `2` indiquent l'échec du critère prévu sur les ajouts brillants.
Les deux fonds réservés retrouvent chacun **5/12 ajouts**, avec zéro indisponible, témoin à zéro et zéro candidat non associé.
Le premier retrouve 5/6 brillants et 0/6 faibles. Le second retrouve 4/6 brillants et 1/6 faibles.
Aucun réglage ne change après ces résultats. L'aptitude reste partielle.

![Bilan entièrement fictif : cinq ajouts sur douze retrouvés et critère brillant non satisfait](images/exemple-lents-bilan.png)

Le tableau montre les trois vitesses et les deux amplitudes.
Sur le premier fond, les brillants donnent 1/2 à 10″/h, 2/2 à 30″/h et 2/2 à 60″/h.
Les faibles donnent 0/2 à chaque vitesse. Le critère demande six brillants retrouvés ; il reste non satisfait.

![Les huit vues fictives du trajet préchoisi à 30 secondes d'arc par heure](images/exemple-lents-huit-vues.png)

Un cercle indique la position ajoutée connue après recherche. Une croix marque une mesure du candidat associé.
La troisième vue montre un voisinage différent : le modèle de cette photo comporte une ambiguïté de symétrie.
La grille fictive régulière permet un recalage accepté avec un demi-tour d'environ 179,859°, malgré une petite rotation fabriquée.
Les modèles restent conservés. Ce constat limite le banc ; il ne démontre pas la cause unique de chaque manque.

L'[animation facultative](images/exemple-lents-animation.gif) possède huit vues à 600 millisecondes.
Le [guide](MOBILES-LENTS.md) donne aussi une première vue fixe, les huit vues et tous les comptes écrits.
Aucune information indispensable ne demande de regarder l'animation.

Les deux fonds réels donnent **A6/12 et B9/12**, dont 6/6 brillants chacun et 0/6 puis 3/6 faibles.
Dans B, chaque vitesse faible donne 1/2. Les témoins naturels gardent zéro candidat et restent identiques aux départs.
Zéro indisponible et zéro candidat non associé sont relevés dans ces deux expériences.
Les seize sources sélectionnées sont copiées en lecture seule, empreintes et dates préservées.
Les gardes des analyses conservent 838 anciens fichiers, sans accès externe, écriture FITS ou ancien NPY ni réseau d'analyse.
Les nouveaux médias réels restent privés.

Les 77 tests ciblés passent en 23,37 secondes. Le dessinateur fonctionne aussi avec détection et association bloquées.
Les trois PNG publics sont inspectés et le GIF contrôlé. Les textes des tableaux gardent un contraste calculé supérieur à 12:1.
Le profil retrouve certains mobiles ajoutés mais ne passe pas le critère réservé.
Les résultats réels ne transforment pas ce bilan en qualification scientifique, ni en identification d'un objet naturel.

## 31. Écrire pour les personnes qui débutent

Le mainteneur demande de nouvelles références de rédaction pendant le lot 23.
La règle durable figure dans [Écrire une documentation facile à suivre](REDACTION-ACCESSIBLE.md) et dans AGENTS.
Elle concerne les nouveaux documents et les sections révisées.

Les 14 ressources du kit sont téléchargées dans un dossier local ignoré.
Leur inventaire conserve les liens et les empreintes. Le script fourni n'est pas exécuté ; les documents ne sont pas redistribués.
La vérification consulte les sources utiles, sans annoncer une lecture intégrale ou une conformité normative complète.

Les références sont WCAG 2.2 en français, le critère 3.1.5, CAN-ASC-3.1:2025, les ressources scolaires du Québec et Simple French.
Le guide distingue les programmes actuels et les versions obligatoires à partir de la rentrée 2027–2028.
Le critère WCAG 3.1.5 est AAA ; son niveau de référence n'est pas l'âge de 10 ans.
Notre objectif pédagogique dès 10 ans reste plus spécifique et demande encore des essais de compréhension.

Concrètement, le parcours définit les mots, sépare les actions et donne des résultats à vérifier.
Chaque figure utile possède un texte de remplacement et une description écrite.
Les animations ont des équivalents fixes. Les symboles et les nombres complètent les couleurs.
Une revue interne du contenu ne remplace pas un audit de l'affichage final ni un essai avec le public.

### Vérifications du lot 23 avant reproduction

Les 77 nouveaux tests fictifs passent en 23,37 secondes. La suite complète donne 594 tests réussis en 230,44 secondes.
Ces tests vérifient le logiciel. Ils ne transforment pas les critères réservés manqués en validation scientifique.
Les sept sources historiques contrôlées restent identiques. Les cinq médias réels déjà autorisés conservent leurs empreintes.
La revue porte sur 237 fichiers publics, leurs liens, leurs avis de licence et le schéma SVG.
La reproduction depuis le commit propre `6f9950f` confirme les mêmes résultats sur les quatre fonds.
Les neuf commandes gardent leurs codes : `0, 0, 0, 2, 0, 0, 0, 2, 0`.
Les deux codes 2 signalent les critères fictifs manqués. Ils ne sont pas remplacés par des codes de réussite.
Les seize FITS inventés sont identiques. Chaque contexte conserve les mêmes 104 dérivés et treize rapports candidats.
Les scores et quatre figures par fond sont identiques, y compris les illustrations publiques.
Les 571 fichiers du premier essai restent intacts. La reproduction ne relit pas le support et ne répète pas les copies source.
Les gardes confirment encore les 838 anciens fichiers et les cinq médias CC0 préservés.
La [PR nº 6](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/6) publie les 26 fichiers relus du lot.
Les derniers ajouts après reproduction concernent seulement les documents Markdown.
La revue interne vérifie les résultats, les licences et les données à garder privées.
Les tests sont locaux : aucun contrôle automatique GitHub n'est configuré.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.

Cette dernière vérification distingue une publication distante d'un simple commit local.

## 32. Comprendre les trois manques brillants du profil lent

Le plan `13ded75` est publié avant le code. Les moteurs et les seuils des lots précédents restent gelés.
Le [nouveau parcours illustré](DIAGNOSTIC-MOBILES-LENTS.md) décrit les treize commandes de l'exercice.
Il commence par les deux scores fictifs conservés, puis fabrique deux nouveaux fonds sans grille régulière.

Le diagnostic lit les positions brutes et recalées déjà enregistrées. Il vérifie leur transformation et les fichiers liés.
Les treize rapports de candidats et les dérivés sont vérifiés avant l'ouverture des réponses.
Aucun appel de détection, de recalage ou d'association n'est nécessaire pour ce diagnostic ou ses dessins.

Deux manques possèdent cinq photos proches sur 1200 secondes. Le troisième possède six photos sur 1500 secondes.
Le profil demande au moins six photos couvrant 1800 secondes. Les trois supports sont donc insuffisants.
Ils sont identiques avant et après le champ commun, aux rayons de 1,5 et 3 pixels.
Une absence de point proche ne révèle pas à elle seule sa cause physique.

Le premier fond montre aussi une orientation presque retournée pour sa troisième photo.
Le diagnostic compare les modèles à la fabrication connue. Il conserve les modèles acceptés, même erronés.
Le second fond possède deux manques sans ce retournement ; une seule explication ne suffit donc pas.

Le nouveau banc déplace les étoiles dans leurs cases avec les graines réservées 2026112401 et 2026112402.
Il garde la cadence, la rotation, les douze ajouts et les moteurs du lot précédent.
Un contrôle indépendant de la fabrication intervient après le gel des modèles et avant les nouveaux ajouts.
Il peut refuser un contexte, sans choisir une autre graine ou remplacer le modèle.

La version compatible de développement devient `0.12.0-alpha.1`, avec `0.12.0a1` pour Python.
Les nouvelles sources portent les avis GPL requis. Aucun tag ou release n'est créé.

![Support mesuré des six cas brillants du second ancien fond fictif : nombre et durée restent visibles](images/exemple-diagnostic-lents-supports.png)

**Description.** Les deux manques ont des points proches sur les photos 4 à 8, puis 3 à 8.
Cela représente cinq photos sur 1200 secondes, puis six photos sur 1500 secondes.
Les « oui » et « non » rendent la lecture possible sans distinguer les couleurs.
Ces voisinages autour des réponses ne remplacent pas une trace complète des hypothèses du moteur.

![Comparaison des modèles conservés à la rotation inverse connue, avec demi-tour de la troisième photo fictive](images/exemple-diagnostic-lents-orientation.png)

**Description.** Sept écarts d'angle restent proches de zéro ; celui de la troisième photo approche −180°.
La figure est calculée sur le premier ancien fond fictif. Elle n'est pas une capture d'écran ou une observation réelle.

### Nouveau banc sans grille régulière

Les deux contrôles de fabrication passent : écarts de rotation inférieurs à 0,003° et erreurs spatiales maximales inférieures à 0,024 pixel.
Le profil retrouve 5/12 puis 6/12 ajouts, dont 5/6 brillants dans chaque fond.
Les témoins et les candidats non associés restent à zéro. Tous les ajouts sont disponibles.
Les deux scores rendent 2 : les critères brillants sont encore manqués. Aucun réglage ne change après l'essai réservé.

![Bilan du premier nouveau fond fictif, avec cinq cas brillants retrouvés et un manque conservé](images/exemple-diagnostic-lents-asym.png)

**Description.** Aucun ajout faible n'est retrouvé dans ce fond. À forte amplitude, le bilan donne 1/2, 2/2 puis 2/2.
Ces comptes correspondent aux vitesses de 10, 30 et 60 secondes d'arc par heure.
Le manque à 10 possède seulement cinq photos proches sur 1200 secondes, malgré une orientation conforme à la fabrication.
Les nouveaux fonds ont des positions et bruits différents ; ces essais ne mesurent pas l'effet isolé de la symétrie.

### Contrôles et opérations

Les 26 nouveaux tests passent en 20,69 secondes ; la suite complète donne 620 tests réussis en 298,92 secondes.
Les treize commandes du parcours sont exécutées avec les codes `0,0,0,0,0,0,0,2,0,0,0,2,0`.
Quatre diagnostics supplémentaires relisent les nouveaux fonds et les deux anciens bilans réels. Leurs scores restent inchangés.
Les 1892 anciens fichiers surveillés et les médias CC0 restent intacts, sans accès support ou réseau d'analyse.

Une première garde bloque aussi la copie d'un nouveau FITS fictif, avant l'analyse des essais réservés.
Le premier dossier reste incomplet et conservé. La garde est précisée pour les seules copies fictives ; le second essai aboutit.
Les moteurs, les nouvelles sources de méthode et les critères ne changent pas pendant cette reprise.
Les seules écritures FITS de l'exercice créent les nouvelles images et copies entièrement fictives dans le nouveau dossier local.

### Reproduire depuis le code conservé

La reproduction depuis le commit propre `b2c7a97` donne les mêmes treize codes de retour.
Les six diagnostics et leurs six CSV sont identiques. Les seize nouvelles images sources fictives sont identiques.
Chaque nouveau fond conserve les mêmes 104 dérivés, treize rapports candidats, score et quatre médias.
Les quatre PNG du diagnostic ancien et les trois PNG publics sont identiques aux fichiers reproduits.
Les deux anciens scores réels gardent leurs résultats. Aucune nouvelle recherche réelle n'est réalisée.

Dix sources historiques sont identiques à celles de `8c1b9e6`. Les versions publique, Python et installée concordent.
L'audit vérifie 245 fichiers publics, leurs licences et leurs liens. Les treize commandes correspondent aux arguments réellement exécutés.
La revue est effectuée par le coordinateur. Elle ne remplace pas une validation scientifique indépendante.

La [PR nº 7](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/7) publie les 20 fichiers relus du lot.
Après la reproduction, seules les notes Markdown changent. Les moteurs et les sources du nouvel exercice restent identiques.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.
L'absence de contrôle automatique GitHub ne remplace pas les tests locaux et les preuves conservées.

## 33. Suivre le détecteur avant les positions manquantes

Le plan `61fc2b8` est publié avant le code. Ce contrôle utilise seulement les deux fonds fictifs irréguliers déjà conservés.
Le [guide de trace des mobiles lents](TRACE-MOBILES-LENTS.md) contient les quatre commandes et leurs erreurs possibles.
Dans chaque fond, les trois premières photos du cas `r10-a12-p1` sont la cible.
Les dix photos suivantes et les seize témoins servent de comparaison.

Le programme vérifie les anciens fichiers et rejoue le détecteur sans position forcée.
Pour chaque fond, seize traces brutes sont terminées avant l'ouverture des réponses.
Leurs positions finales doivent reproduire toutes les positions enregistrées à 10⁻⁹ pixel natif près.
Une différence donne un refus. Les réponses ne servent qu'aux rapprochements après ce gel.

![Décisions du premier fond fictif, avec trois absences de maximum proche puis cinq centres retenus](images/exemple-trace-lents-etapes.png)

**Description.** Aux deux rayons, les photos ajoutées 1 à 3 n'ont pas de maximum brut proche.
Les photos 4 à 8 ont un centre retenu. Les témoins n'ont aucun maximum proche dans le cercle comparé.
Le second fond donne les mêmes comptes. Les six absences et les dix présences restent conservées.

Le seuil est un niveau minimal de réponse. Un maximum local doit aussi satisfaire une comparaison avec les valeurs voisines.
Les six images initiales ont une meilleure réponse du cercle principal d'environ 1,72 à 2,03 fois le seuil effectif.
Elles n'ont pourtant pas de maximum brut proche. La trace enregistre un échantillon voisin plus haut dans chacune.
Aucun rejet de forme ou de marge proche n'explique ces six absences observées.

![Valeurs filtrées et seuil du premier fond fictif : dépasser le seuil ne suffit pas à proposer un maximum](images/exemple-trace-lents-reponses.png)

**Description.** La ligne du seuil vaut 1. Les réponses ajoutées la dépassent ; celles du témoin restent en dessous.
Des échantillons voisins plus hauts apparaissent dans les trois premières photos.
Ce voisin est une valeur calculée, sans identité astrophysique attribuée. Ces rapports ne sont pas des magnitudes calibrées.

![Comparaison calculée des photos fictives 1 et 4, avec cercle connu et centre retenu marqué par une croix](images/exemple-trace-lents-photos.png)

**Description.** La première ligne montre la photo 1, la seconde la photo 4.
Dans les deux, le cercle indique la position connue après le rejeu. La croix n'apparaît que lorsque le centre est retenu.
Les cartes filtrées complètent les intensités ; aucun nouvel appel du détecteur n'est nécessaire pour dessiner ces vues.
Les pixels et le voisinage changent entre les photos, tandis que les règles restent identiques.

Les traces conservent aussi bruit, seuils, métriques de forme existantes et positions entre les cases.
Ces observations ne prouvent pas une cause physique unique ni une identité de source.
La version de développement devient `0.13.0-alpha.1`, avec `0.13.0a1` pour Python.
Les moteurs et les seuils restent inchangés. Aucun tag ou release n'est créé.

### Vérifications et limites du rejeu

Les 18 nouveaux tests fictifs passent en 31,10 secondes. La suite complète donne **638 tests réussis en 375,49 secondes**.
Les tests utilisent des données de développement distinctes des deux fonds étudiés.
Ils vérifient les divergences, les corruptions, l'ordre de lecture des réponses et les dessins sans appel de détection.
Un premier test mélangeait les seize traces brutes et les huit preuves après rejeu dans son comptage.
Il est corrigé pour séparer ces deux catégories, sans changer le détecteur ou ses critères.

Les quatre commandes des deux contextes rendent 0. Les 32 rejeux reproduisent toutes les positions natives enregistrées.
Les six absences et les dix présences sont conservées. Les seize témoins n'ont pas de maximum proche dans le cercle principal.
Les 2554 anciens fichiers surveillés et les cinq médias CC0 restent intacts.
Les gardes ne relèvent aucun accès externe/réseau, écriture FITS/NPY, recalage, association ou injection.
Seize sources applicatives historiques et quatre sources Photutils épinglées sont inchangées.

Les trois PNG sont inspectés. Ils proviennent du premier fond fictif ; leurs descriptions ne reposent pas seulement sur les couleurs.
La carte filtrée est limitée de 0 à 3 fois le seuil pour l'affichage ; les valeurs complètes restent conservées.
Les croix de la vignette ne marquent que les centres proches du cercle. Les traces conservent toutes les positions.
La reproduction depuis le commit propre `c7230a0` confirme les quatre codes 0.
Les 32 traces brutes, seize preuves après rejeu, deux bilans et deux CSV sont identiques.
Les six PNG sont identiques, dont les trois figures publiques.
Les six absences et dix présences restent conservées. Les anciens scores et les 2554 fichiers surveillés restent intacts.
L'audit porte sur 252 fichiers publics, leurs avis, leurs liens et les quatre commandes rapprochées des arguments exécutés.

La [PR nº 8](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/8) publie les 19 fichiers relus du lot.
Après reproduction, seuls les documents Markdown changent. Aucun contrôle automatique GitHub n'est configuré ; les tests sont locaux.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.

## 34. Comparer un voisinage de trois cases à la référence

Le plan `785b9de` est publié avant le code. Un nouveau profil séparé réduit le voisinage de cinq à trois cases réduites.
Le seuil reste à cinq fois le bruit. Les noyaux, seuils effectifs et plages de forme sont comparés et doivent rester identiques.
Les masques, marges, plafonds, modèles et règles de trajectoire sont conservés.
Le [guide illustré du voisinage réduit](VOISINAGE-REDUIT.md) décrit les neuf commandes et leurs erreurs.

Deux nouveaux fonds fictifs sont réservés, graines 2026112601 et 2026112602.
La recette irrégulière et le générateur d'injections restent inchangés. Les deux détecteurs reçoivent les mêmes pixels.
Les vingt-six rapports candidats d'un contexte sont scellés avant l'ouverture des réponses pour le score.
Aucune position connue n'est fournie au détecteur ou à l'association.

Les fonds réservés passent de 4/12 à 6/12, puis de 3/12 à 8/12 ajouts retrouvés.
La variante retrouve les six brillants dans chacun, sans faux candidat fictif, indisponibilité ou perte d'un cas retrouvé par la référence.
Les deux critères réservés sont satisfaits. Les faibles restent partiels : zéro puis deux retrouvés sur six.

![Comparaison calculée sur le premier fond fictif réservé : tous les cas brillants retrouvés avec le voisinage réduit](images/exemple-voisinage-bilan.png)

**Description.** Dans ce premier fond, aucun profil ne retrouve les faibles.
Pour les brillants, la référence retrouve 1/2, 1/2 puis 2/2 aux trois vitesses. La variante retrouve 2/2 dans chaque groupe.
Les témoins et les candidats non associés restent à zéro. Ces résultats concernent des ajouts artificiels.

![Photos fictives 1 et 4, comparées avec les mêmes pixels et deux tailles de voisinage](images/exemple-voisinage-comparaison.png)

**Description.** Dans la première photo, une croix proche apparaît pour la variante. Dans la quatrième, les deux profils en possèdent une.
Le cercle marque la réponse connue après la recherche. Une croix est une mesure, pas une identité d'objet.
Les croix sont limitées aux mesures proches du cercle pour rendre la vignette lisible.

Le [GIF fictif](images/exemple-voisinage-animation.gif) montre les huit photos à une cadence artificielle de 600 ms.
Les images fixes et les tableaux donnent aussi le résultat sans animation.

Les deux anciens fonds irréguliers donnent 5/12 contre 6/12, puis 6/12 contre 8/12.
Les anciennes références reproduisent leurs rapports ; aucun résultat historique n'est remplacé.
Les deux anciens trajets brillants manqués possèdent huit mesures avec la variante, dont les six absences initiales.
Sur les deux fonds réels locaux, les résultats restent 6/12 et 9/12 pour les deux profils, avec six brillants retrouvés chacun.
Aucun candidat naturel ou non associé supplémentaire n'est relevé. Aucune nouvelle injection réelle ou lecture USB n'est réalisée.

La version compatible devient `0.14.0-alpha.1`, avec `0.14.0a1` pour Python. Aucun tag ou release n'est créé.
Les moteurs historiques restent intacts. Une amélioration sur ces exemples ne qualifie pas la sensibilité scientifique générale.

### Vérifications de la comparaison

Les 30 nouveaux tests fictifs passent en 24,82 secondes. La suite complète donne **668 tests réussis en 298,80 secondes**.
Les données de développement sont distinctes des deux nouveaux fonds réservés.
Les tests vérifient le paramètre changé, les signatures du détecteur, les plafonds et les refus de fichiers modifiés.
Ils vérifient aussi les réponses ouvertes après les rapports, les comptes inconnus et les dessins sans recherche.

Un premier test supposait qu'un exemple simple serait manqué par la référence. Il était déjà visible.
Le test conserve cette visibilité ; un exemple distinct vérifie l'effet du voisinage sur deux sommets rapprochés.
Les paramètres du programme ne changent pas après les essais réservés.

Les neuf commandes publiques et douze commandes de contexte rendent 0, soit 21 commandes.
Les quatre références historiques reproduisent leurs candidats et leurs scores.
Les 2678 anciens fichiers surveillés et les cinq médias CC0 restent intacts.
Les gardes ne relèvent aucun accès externe ou réseau d'analyse, écriture FITS réelle ou modification d'ancien dérivé.
Seules seize nouvelles images sources fictives, leurs seize copies et leurs nouveaux dérivés sont créés.
Les figures publiques proviennent du premier fond réservé, choisi avant résultat.

### Reproduire depuis le code conservé

La reproduction depuis le commit propre `13b8faf` confirme les 21 codes de retour à zéro.
Les seize nouvelles images sources fictives et leurs seize copies sont identiques.
Chaque nouveau fond conserve les mêmes 104 dérivés. Les 156 rapports candidats et six CSV sont identiques.
Les six bilans donnent les mêmes mesures et décisions. Les 24 médias sont identiques, dont les quatre fichiers publics.
Les deux critères réservés restent satisfaits. Les résultats réels restent inchangés et les 2678 anciens fichiers sont préservés.

Les 17 sources applicatives historiques et quatre sources Photutils épinglées restent identiques.
Les versions publique, Python et installée concordent. L'audit vérifie 261 fichiers publics, leurs licences et leurs liens.
Les neuf commandes documentées correspondent aux arguments exécutés. Les trois PNG sont inspectés ; le GIF possède huit vues de 600 ms.
La revue est réalisée par le coordinateur, sans validation indépendante ou essai enfant.
Après reproduction, seuls les documents Markdown changent. Les nouvelles sources du profil restent identiques.

La [PR nº 9](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/9) publie les 21 fichiers relus du lot.
Les tests sont locaux ; aucun contrôle automatique GitHub n'est configuré.
L'intégration conserve les commits du plan et de la reproduction.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.

## 35. Examiner quatre séries Seestar sans changer les seuils

Le plan `29665f3` est publié avant le code. Le complément `4d3f677` publie la commande de copie avant son implémentation.
Le [guide illustré de l'essai élargi](ESSAI-SEESTAR-ELARGI.md) décrit les commandes, les résultats et les erreurs.
Une série contient huit poses. Une fenêtre est une portion de séance choisie avant la recherche.

Deux fenêtres commencent aux repères zéro et 2400 secondes dans chacune des deux séances du manifeste local.
Le programme choisit huit poses proches des repères espacés de 300 secondes, sans pose commune entre fenêtres d'une séance.
Les refus restent conservés. Aucune autre fenêtre n'est choisie pour obtenir un meilleur résultat.

Les quatre séries représentent 32 poses distinctes. Seize copies locales sont réutilisées et seize sources supplémentaires sont copiées depuis l'USB.
Les sources sont ouvertes seulement en lecture, aux chemins sélectionnés par manifeste. Aucun parcours ou écriture sur le support.
Les empreintes historique/source/copie/source concordent, avec taille et date de modification conservées.
Les analyses utilisent ensuite uniquement les copies locales. Les modèles d'alignement sont communs aux deux profils.
Le voisinage reste cinq pour la référence et trois pour la variante ; les seuils, formes, masques, marges et plafonds restent intacts.

Les quatre alignements et les huit recherches sont disponibles. Chaque série donne **zéro candidat dans chaque profil**.
Ce résultat ne prouve pas l'absence de mobiles dans toutes les poses de l'archive.
Les deux séances du même champ ne constituent pas une preuve sur plusieurs champs ou nuits indépendantes.
Aucun mobile naturel connu ne sert de contrôle positif. La sensibilité réelle et le taux de fausses alertes restent inconnus.

### Refaire l'exercice public

Le guide fournit trois commandes pour fabriquer, analyser et dessiner deux séances entièrement fictives.
Un point inventé se déplace à 30 secondes d'arc par heure. Sa position attendue n'est jamais donnée aux recherches.
Les quatre séries donnent chacune un candidat dans chaque profil. Ces occurrences ne comptent pas des objets distincts.

![Bilan fictif de quatre séries : un candidat par ligne dans chacun des deux profils](images/exemple-essai-elargi-bilan.png)

**Description.** Les lignes S01, S02, S03 et S04 donnent chacune 1 et 1.
La valeur zéro signifierait une recherche achevée sans proposition ; « indisponible » garderait un compte inconnu.

![Huit vignettes entièrement fictives avec déplacement d'un point encerclé près d'une étoile fixe](images/exemple-essai-elargi-mobile.png)

**Description.** Le point du haut avance vers la droite et le haut. L'étoile plus forte située dessous reste presque fixe après alignement.
Les cercles repèrent les mesures candidates. Les images sont calculées, sans capture d'écran inventée.
Le [GIF fictif facultatif](images/exemple-essai-elargi-animation.gif) montre les huit poses à 600 ms par vue.
Les images fixes et cette description permettent aussi de comprendre le déplacement sans animation.

Les nouveaux médias réels restent privés. Les cinq médias CC0 déjà autorisés restent intacts.
La version compatible devient `0.15.0-alpha.1`, avec `0.15.0a1` pour Python, sans tag ou release.
Le temps de calcul et le volume d'entrée sont mesurés dans le rapport local.
Le volume correspond à la taille des copies ; il ne mesure pas toutes les lectures répétées.

### Vérifications du parcours

Les 17 tests du pilote passent en 60,04 secondes. Quatre tests supplémentaires de copie passent en 47,00 secondes.
Ils utilisent des séances fictives de développement distinctes des deux graines de l'exercice public.
Ils vérifient sélection sans source, refus, doublons, copie en lecture seule, comptes inconnus et dessins sans recherche.
Un premier test change une empreinte sans changer son identifiant de pose. Le refus est correct ; le test est corrigé.

Une modification de source pendant une vérification provoque aussi un arrêt d'intégrité.
La reprise utilise des sources figées. Le plan privé est relié au code actuel, avec exactement les mêmes poses sélectionnées.
Un auxiliaire conserve d'abord l'ancien lien et refuse la recherche réelle. Son dossier incomplet reste conservé.
Ces reprises ne changent aucun seuil ou règle de sélection après les observations.

Les sept commandes du guide terminent avec le code zéro. Les quatre séries fictives proposent chacune un candidat dans chaque profil.
Les quatre séries réelles donnent chacune zéro candidat dans chaque profil, avec recherches disponibles.
Les gardes préservent 461 anciens fichiers et les cinq médias CC0. Aucun accès USB ou réseau n'intervient pendant les analyses.
Les seules créations FITS sont les images fictives et des copies identiques, dans les nouveaux dossiers locaux.
L'audit vérifie 271 fichiers publics, leurs avis et liens, ainsi que les sept commandes.
Les 102 anciens fichiers Python contrôlés restent identiques, hors métadonnée de version ; quatre sources Photutils restent épinglées.

La suite finale complète donne **689 tests réussis en 367,19 secondes**.
La reproduction depuis le commit propre `86410ab` confirme les sept codes de retour à zéro.
Les 32 sources fictives, leurs 32 copies et 32 nouvelles copies réelles sont identiques.
Les mêmes sélections et modèles donnent les mêmes mesures et propositions dans huit rapports, pour seize recherches.
Les rapports complets et CSV peuvent différer par les chemins et les durées mesurées ; leurs comptes sont identiques.
Les 58 médias sont identiques, dont les quatre fichiers publics. Les 461 anciens fichiers surveillés restent intacts.
Aucune lecture USB n'intervient dans cette reproduction. Seules des copies identiques et de nouvelles images fictives sont créées.
Après reproduction, seuls les documents Markdown changent. La revue reste celle du coordinateur, sans validation indépendante.

La [PR nº 10](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/10) publie les 22 fichiers relus du lot.
Les tests sont locaux ; aucun contrôle automatique GitHub n'est configuré dans le dépôt.
L'intégration conserve les deux plans publiés avant leur code et les preuves de reproduction.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.

## 36. Préparer un contrôle positif avec une comète

Le plan `3799e33` est publié avant le code. Le complément `a3b66df` précise la distinction entre copie intacte et configuration admissible.
Le [guide illustré du contrôle positif](CONTROLE-POSITIF-REEL.md) explique les mots, les commandes et les refus.
Un contrôle positif doit vérifier la récupération d'un objet réellement présent et connu par une référence indépendante.
Ce lot prépare les conditions ; il ne lance aucune détection, aucun alignement ou recherche de trajet.

Le mainteneur signale une comète. L'inventaire exploratoire local contient des séries identifiées par des étiquettes de comètes.
Ces noms d'en-tête ne constituent pas une identification indépendante. Les groupes trop courts restent dans le rapport privé.
La sélection fixe huit poses avant l'examen des images et de la référence.
Elle respecte les espacements 240–360 secondes et la durée 1800–2700 secondes, sans changer les paramètres.
Une recherche déterministe évite les intervalles incorrects qu'un simple arrondi aux repères pourrait produire.

Les huit sources sélectionnées sont lues en mode `rb` pour créer des copies locales.
Leur contenu concorde avant/après copie. Tailles et métadonnées correspondent à l'inventaire ancien.
Cet inventaire exploratoire n'avait pas d'empreinte historique pour tous les pixels ; le rapport le précise.
Le premier contrôle s'arrête après les copies : le contrat historique refuse la configuration du groupe.
La préparation est précisée pour conserver ce refus séparément de l'intégrité des copies.
Les mêmes copies sont ensuite réutilisées, sans nouvelle lecture du support ou modification des en-têtes.

Le mainteneur autorise explicitement une requête JPL limitée au nom fixé et aux huit dates sélectionnées.
Aucune coordonnée du champ ou terrestre, image ou autre en-tête n'est transmis. Le calcul est géocentrique.
Les heures `DATE-OBS` sont interprétées conditionnellement comme UTC, sans correction de fuseau ou de milieu de pose.
La réponse brute est reçue mais son format calendaire est d'abord refusé par le lecteur qui attendait des jours juliens.
Le lecteur est corrigé pour les deux formats documentés. La même réponse est relue hors ligne, sans nouvelle requête.
Les originaux de la réponse et du refus restent conservés ; un nouveau reçu décrit cette reprise.

La référence donne une vitesse nominale hors du domaine 5–120 secondes d'arc/h du profil lent.
Ce motif et le refus de configuration restent visibles. Aucun seuil ou moteur n'est adapté à cette série.
Le contrôle positif naturel demeure non validé. Horloge, géométrie absolue et repère central ne sont pas qualifiés.
Les vues réelles et les détails de la référence restent privés.

![Préparation entièrement fictive : copies et cadence vérifiées, vitesse incompatible et contrôle non validé](images/exemple-controle-positif-conditions.png)

**Description.** Les trois premières conditions sont satisfaites. La vitesse compatible et la validation du contrôle donnent « non ».
L'horloge, l'astrométrie et le repère central restent non qualifiés. Cela ne prouve pas une horloge fausse ou un objet absent.

![Huit vitesses fictives de 250 secondes d'arc/h, au-dessus du domaine de 5 à 120 conservé par le profil](images/exemple-controle-positif-rates.png)

**Description.** Les points sont tous à 250. Les deux lignes pointillées encadrent le domaine actuel.
La présence d'un objet visible ne suffit donc pas à rendre cette préparation admissible.
Le guide montre aussi huit vues fictives et un cas sans référence, dont la vitesse reste inconnue.

Les cinq commandes fictives et les quatre commandes locales réelles rendent les codes `0,2,0,2,0,0,0,2,0`.
Le code 2 est attendu : la préparation est complète mais le contrôle n'est pas validé.
Les 39 nouveaux tests fictifs passent en 5,81 secondes, avec une graine de développement distincte de l'exercice public.
Ils vérifient choix de cadence, chemins, copies modifiées, références, confidentialité des paramètres et absence de recherche.
Les gardes préservent 163 anciens fichiers et les médias CC0 surveillés. Aucun accès support/réseau ne survient pendant l'évaluation.
Les seules nouvelles images produites pendant le parcours sont huit sources et huit copies entièrement fictives.
La version compatible devient `0.16.0-alpha.1`, paquet `0.16.0a1`, sans tag ou release.

La revue pédagogique rend les positions de la référence inventée cohérentes avec sa vitesse annoncée.
Un test indépendant compare son déplacement angulaire à cette vitesse. Cette correction ne change pas la référence réelle ou les paramètres.
Les trois images publiques sont inspectées et correspondent aux figures fictives calculées.
L'audit vérifie 280 fichiers publics, leurs avis et liens, et les neuf commandes hors ligne.
Les 107 anciens fichiers Python restent identiques, hors métadonnée de version ; quatre sources Photutils restent épinglées.

### Reproduire la préparation sans support ou réseau

La reproduction depuis le commit propre `f189c22` confirme les neuf codes `0,2,0,2,0,0,0,2,0`.
Les huit sources fictives et leurs huit copies sont identiques. Les huit copies réelles restent intactes et sont réutilisées.
Les sélections et les décisions des trois préparations sont identiques, ainsi que leurs trois CSV.
Les chemins et métadonnées des JSON varient avec le dossier et le commit ; aucune égalité de ces chemins n'est annoncée.
Les neuf PNG sont identiques, dont les trois images publiques. La réponse JPL brute initiale reste identique.
Les 163 anciens fichiers surveillés restent intacts. Aucun réseau, support, détecteur, alignement ou association n'est appelé.
Après reproduction, seuls les documents Markdown changent. Les sources et paramètres restent inchangés.

Suite globale finale : **728 tests réussis en 341,74 secondes**, dont les 39 nouveaux tests fictifs. Aucun contrôle positif naturel n’est validé.

La [PR nº 11](https://github.com/steveprudhomme/gnu-astrophotography-recycle/pull/11) publie les 22 fichiers relus du lot.
Les tests sont locaux ; aucun contrôle automatique GitHub n'est configuré dans le dépôt.
L'intégration conserve les deux plans préalables et les preuves de reproduction.
Après l'intégration, comparer le commit de `main` sur GitHub, la référence distante et la copie locale.

## 37. Planifier la fouille et le tracking des archives

Le 18 novembre 2026, le mainteneur précise son objectif : retrouver des passages restés inaperçus dans son grand ensemble de FITS.
Le **tracking** consiste à relier les positions d'un objet entre les poses. Un candidat est une proposition à vérifier.
La [partie tracking de la feuille de route](../ROADMAP.md#tracking-des-objets-mobiles) conserve cette orientation, ses 14 tâches et ses quatre jalons.
Les cases non cochées indiquent le travail prévu. Elles ne décrivent pas une recherche déjà réalisée.

![Schéma conceptuel du travail prévu : copies, séances, quatre recherches, revue des candidats, références et bilan](images/schema-tracking-archives.svg)

**Lire sans image.** Nous partons de copies locales regroupées en séances.
Les recherches prévues concernent points mobiles, comètes diffuses, traînées et, plus tard, objets faibles.
Les candidats auront leurs vues originales, mesures et GIF lorsque les données permettent une animation utile.
Ils seront revus puis comparés aux références disponibles. Le bilan conservera les domaines examinés, refusés et incertains.
Ce dessin est un schéma conceptuel créé pour la documentation. Il ne représente aucune donnée réelle ou capture d'écran.

### Comprendre les étapes prévues

Le premier jalon vise une séance complète contenant un objet connu, avec images lisibles et déplacement mesuré en pixels.
Les jalons suivants diversifient les séries, étendent les recherches validées à l'archive, puis évaluent des recherches plus profondes.
Les limites de vitesse du profil actuel sont des choix logiciels ; elles ne décrivent pas une limite physique du télescope.

Une recherche de points, une recherche de formes diffuses et une recherche de traînées ne partagent pas forcément les mêmes critères.
Les futurs profils auront donc leurs propres plans et vérifications. Les moteurs et résultats historiques restent conservés.
Le plan prévoit aussi de distinguer une image utile au repérage d'une image assez qualifiée pour une mesure scientifique.

Un candidat sans correspondance reste non identifié. Une découverte ne sera jamais déduite de cette seule absence de correspondance.
Pour mesurer les objets manqués, le plan prévoit des cas réels connus et des ajouts fictifs distincts.
La **couverture** indiquera quels fichiers, zones et déplacements ont réellement été examinés.
Un résultat sans candidat restera limité à cette couverture et à la sensibilité mesurée.

### Vérifier cette mise à jour documentaire

Lire la section tracking et vérifier les identifiants TR-01 à TR-14 et les jalons T1 à T4.
Vérifier les liens vers les références et le présent tutoriel. Le schéma possède un titre et une description accessibles.
La modification concerne la feuille de route, le schéma, les sources documentaires et le journal des changements.
La version reste `0.16.0-alpha.1`. Aucun fichier scientifique ou moteur n'est modifié ; aucun support externe n'est consulté.
Les traitements, nouvelles requêtes de données et validations seront planifiés lot par lot avant leur implémentation.

**Vérification effectuée.** Les 14 tâches et les quatre jalons sont présents, dans l'ordre attendu.
Les liens locaux, les titres visés et le fichier SVG passent les contrôles documentaires.
Le schéma a aussi été affiché dans un aperçu local pour vérifier son cadrage et sa lisibilité.
La commande `git diff --check` ne signale aucune erreur d'espacement.
Le code, les versions et les cinq médias réels déjà autorisés restent identiques.
Ces vérifications portent sur la documentation. Elles ne valident aucune détection ni compréhension par un enfant.

## 38. Examiner les traces des séries réelles 3 et 4

Le mainteneur demande cet essai limité pendant la pause de la fouille générale. Cette pause reste en vigueur.
Le but est de vérifier si les traces correspondent à des satellites connus, sans leur donner un nom trop vite.
Une **orbite** décrit le trajet d'un satellite. Les **éléments orbitaux** permettent de prévoir ce trajet.

![Schéma conceptuel : examiner les images, comparer aux références et conserver les incertitudes](images/schema-tracking-archives.svg)

**Lire sans image.** Nous examinons les pixels d'origine, les heures et la direction observée.
Nous comparons ensuite les traces aux trajets calculés. Une ressemblance reste une hypothèse sans contrôles suffisants.
Ce schéma présente une méthode ; il ne montre pas un satellite identifié dans ces séries.

### Vérifier les informations disponibles

Les deux séries contiennent 16 poses locales. Leurs empreintes concordent avec les rapports de copies.
Chaque pose dure 10 secondes. Les heures sont distinctes et les informations de site sont constantes.
L'échelle des heures n'est pas explicitement déclarée. Aucun modèle céleste complet n'est enregistré dans ces FITS.
Le lien entre pixels et ciel devra donc être établi et contrôlé avant une comparaison précise.
Les coordonnées du site restent privées et ne sont pas transmises.

### Obtenir les orbites historiques

Le mainteneur autorise SatChecker à recevoir seulement la date d'observation, sans heure précise.
La recette privée appelle `/tools/tles-at-epoch/`, avec le jour julien de minuit et une pagination explicite.
Un **jour julien** est un nombre représentant une date en astronomie. Minuit évite de transmettre l'heure observée.
La première requête demande une page de 100 lignes. Après son expiration, une seconde demande une seule ligne.
Les deux tentatives expirent sans réponse exploitable. Les requêtes et erreurs restent dans un dossier local ignoré par Git.
Même reçue, une page ne constituerait pas un catalogue complet : pagination et dates des éléments devraient être vérifiées.

### Examiner les autres explications

Une trace peut venir d'un satellite, d'un avion, d'un météore ou d'un effet du capteur.
Examiner largeur, interruptions et variations d'intensité, puis comparer aux images voisines et aux pixels bruts.
Aucun de ces indices, pris seul, ne donne une identité certaine.
Une trace présente dans le FITS brut ne peut pas être attribuée uniquement à l'alignement de l'affichage.

**Résultat : aucun satellite identifié.** Le téléchargement indisponible ne prouve pas une absence de satellite dans les photos.
Ces contrôles ne qualifient ni l'horloge ni l'astrométrie. Aucun moteur n'est modifié et aucun calcul orbital n'est exécuté sans référence.
Consulter les [sources de cet essai](SOURCES.md#identification-ciblée-des-traînées) pour les orbites et les ambiguïtés visuelles.

## 39. Essayer une adaptation de la méthode présentée à AMOS

Cet essai concerne seulement les séries 3 et 4. La fouille générale reste en pause.
Le [plan AMOS](../ROADMAP.md#essai-amos-adapté-aux-séries-3-et-4) est publié avant le prototype privé.
L'étude utilise des images rapprochées. Nos poses durent 10 secondes, avec presque cinq minutes entre deux poses choisies.
Nous ne pouvons donc pas supposer qu'un passage continue dans la pose suivante.

![Schéma conceptuel du parcours : images, recherche, examen et références](images/schema-tracking-archives.svg)

**Lire sans image.** Nous alignons les étoiles, puis calculons une image de référence médiane.
La différence avec cette référence fait ressortir les changements. Un accumulateur de **Hough** cherche ensuite des alignements de pixels lumineux.
Ce calcul propose des lignes ; il ne reconnaît pas leur origine. Le dessin est conceptuel, sans résultat d'identification.

### Préparer puis vérifier le prototype

Les modèles de rotation et de translation déjà acceptés sont réutilisés sans nouvel ajustement.
Les blocs de deux pixels par deux donnent une intensité moyenne, avec masque des blocs invalides ou saturés.
Les images interpolées servent aux propositions exploratoires. Les positions finales devraient être remesurées sur les pixels natifs.
La médiane est calculée sur les huit poses alignées ; sa soustraction peut aussi atténuer certains signaux.

Avant l'essai réel, trois contrôles fictifs sont exécutés : trace horizontale, trace diagonale et étoiles fixes avec bruit.
Les deux traces sont retrouvées. Le témoin fixe ne propose aucune ligne. Ce petit contrôle ne mesure pas une performance générale.
Le seuil est fixé à cinq fois le bruit de la différence, avec des angles entiers de 0 à 179 degrés.
Une proposition demande au moins 30 votes et une longueur d'au moins 24 pixels réduits.
Ces paramètres restent identiques après examen des résultats réels. Ils ne sont pas présentés comme ceux des auteurs d'AMOS.

### Lire le résultat réel

La grande trace de la pose 8 de la série 3 est retrouvée. Sept ajustements de lignes sont conservés.
Plusieurs ajustements suivent cette même trace : ils ne représentent pas sept objets distincts.
La trace plus faible de la pose 3 n'est pas retrouvée. Aucune ligne n'est proposée dans la série 4.
Ces résultats montrent des manques. Un zéro ne prouve pas une absence de trace ou de satellite.

Le prototype conserve aussi le maximum de chaque pixel des différences et l'indice de la pose correspondante.
Ces composites, différences et lignes dessinées restent privés avec les résultats numériques. Les empreintes des entrées restent inchangées.
Les lignes dessinées sont des annotations calculées sur de vraies images, pas des objets ajoutés aux FITS.

**La partie identification n'est pas exécutée.** Les téléchargements historiques restent indisponibles et la géométrie céleste doit être contrôlée.
La comparaison future emploierait SGP4 pour prévoir les trajectoires et les confronter aux traces pendant les expositions.
Le prototype reprend une partie des étapes publiées ; il ne reproduit ni tout le système AMOS ni ses performances annoncées.

## 40. Comparer localement une trace aux orbites historiques

Cet essai poursuit les seules séries 3 et 4. La fouille générale reste en pause.
Le plan de comparaison et ses hypothèses sont committés et publiés avant le calcul.

![Schéma conceptuel : examiner une proposition, comparer aux références, puis conserver les limites](images/schema-tracking-archives.svg)

**Lire sans image.** Une ligne mesurée est comparée à des passages calculés au même moment et depuis le même lieu supposé.
Le rapprochement donne des hypothèses classées. Il ne donne pas automatiquement une identité certaine.
Ce dessin est conceptuel ; les images réelles et les noms des hypothèses restent dans les rapports privés.

### Télécharger et compter les références

Un client HTTPS IPv4 réussit là où les premiers téléchargements avaient expiré. Seule la date autorisée est envoyée.
Les 14 pages donnent 27 779 lignes, pour 27 714 identifiants de satellites distincts.
Certains identifiants ont plusieurs éléments ; il existe aussi des répétitions exactes. Ces différences sont conservées dans le bilan.
Les comptes de pages concordent avec le total annoncé. Cela ne prouve pas un catalogue complet de tous les satellites possibles.

### Relier la ligne mesurée au ciel

Les empreintes montrent que la première pose de la série 3 correspond à une pose déjà recalée sur une référence céleste locale.
La transformation de la pose 8 vers cette première pose permet de réutiliser ce lien, sans nouveau téléchargement Gaia.
La mesure de la grande trace utilise les pixels natifs ; 554 pixels lumineux soutiennent l'ajustement après contrôle des résidus.
La trace atteint le bord du champ. Sa longueur visible ne doit donc pas être divisée simplement par dix secondes pour obtenir une vitesse.
Le budget d'erreur absolue et l'horloge restent non qualifiés.

### Calculer les passages sans envoyer le lieu

SGP4 2.27 est installé dans un dossier privé dédié, sans changer les dépendances de l'application en pause.
Un vecteur de référence publié est reproduit. Un contrôle de conversion des directions aller-retour passe aussi.
Ces vérifications techniques ne prouvent pas la justesse des heures, du lieu ou des orbites réelles.
Les transformations suivent le parcours TEME, ITRS puis direction topocentrique décrit par Astropy.
**Topocentrique** signifie ici : vu depuis le lieu d'observation. Les coordonnées du lieu restent sur l'ordinateur.
Les téléchargements automatiques de tables terrestres sont désactivés pendant le calcul ; les tables déjà fournies sont utilisées.

Les éléments à plus de sept jours de l'observation sont écartés : 539 lignes, avec 27 240 jeux restants.
Les erreurs de propagation sont conservées. Les jeux d'éléments ne sont pas comptés comme autant de satellites distincts.
Le premier écran couvre les 16 poses. Pour la grande trace, 25 jeux passent à la grille fine et neuf restent dans le classement géométrique.
Ce premier écran à dix degrés du champ n'est pas une identification des autres traces des séries.

### Conserver le caractère conditionnel du résultat

Une hypothèse se démarque pour la grande trace, mais reste non confirmée.
DATE-OBS est interprété comme UTC pour cet essai. La fenêtre va de dix secondes avant à vingt secondes après, par pas de 0,1 seconde.
L'altitude n'étant pas fournie, deux calculs distincts à 0 et 500 mètres montrent son effet sur le passage prévu.
Ces hauteurs servent de contrôle de sensibilité ; aucune n'est ajustée pour faire coïncider la trajectoire avec la photo.
La figure privée superpose la ligne native mesurée et les deux prévisions. Les trajectoires dessinées ne sont pas ajoutées aux FITS.
Les autres traces faibles restent à mesurer avant une comparaison aussi précise.

Les rapports privés conservent le catalogue, les hypothèses nommées, les erreurs, les transformations et la figure.
Les [sources orbitales](SOURCES.md#calcul-orbital-local) décrivent les outils utilisés. Aucun moteur historique ou résultat antérieur n'est modifié.

## 41. Terminer la revue ciblée avant la grande fouille

Le mainteneur demande de terminer les séries 3 et 4, puis de s'arrêter avant de relancer toute l'archive.
Le plan et le point d'arrêt sont publiés avant le travail. Les moteurs historiques restent intacts.
Le [guide pas à pas](REVUE-TRACES-CIBLEE.md) explique la méthode, les mots nouveaux et la lecture du bilan.

### Résultat de l'examen ciblé

Les 16 poses sont examinées. Quatre traces sont retenues visuellement avant la nouvelle comparaison orbitale.
Trois donnent une correspondance plausible. Une quatrième est trop faible pour être associée de façon convaincante.
Les noms, heures, coordonnées et vues réelles restent dans le dossier privé du mainteneur.
Les douze autres poses n'ont pas de trace additionnelle nette dans cette revue ; leur absence n'est pas prouvée.

Le complément par intégration de lignes retrouve les deux contrôles fictifs, dont une ligne faible.
L'image de bruit seule ne propose aucune ligne. Pourtant, les vrais fonds produisent 935 propositions, souvent liées aux bordures ou aux résidus stellaires.
Le score n'est pas une probabilité. Ce petit contrôle ne valide donc pas une performance sur le Seestar.
Les propositions et les manques restent conservés ; les paramètres ne sont pas réglés après examen pour améliorer artificiellement le résultat.

### Vérifier les mesures et les hypothèses

Les quatre mesures utilisent les pixels natifs. Un cas fictif de mesure retrouve les extrémités à moins d'un pixel natif.
Les étoiles réservées contrôlent le lien géométrique entre les séries. Le budget absolu complet reste ouvert.
La hauteur cartographique est convertie localement avec la grille HT2 documentée ; l'aller-retour est vérifié.
La hauteur exacte du télescope et le repère horizontal précis restent inconnus.
Les prévisions orbitales sont dessinées sans les ajuster à la trace observée.

Les plages d'heures compatibles sont calculées pour les conventions début, milieu et fin.
Deux passages servent au premier calcul, puis un troisième passage distinct vérifie la cohérence.
Ce contrôle a déjà été examiné et partage le catalogue et la géométrie : il n'est pas indépendant ou aveugle.
L'hypothèse UTC et début de pose reste compatible. Cela ne qualifie pas l'horloge et ne justifie aucune modification des FITS.

### Reproduire le raisonnement avec un exemple fictif

![Trois plages entièrement fictives et leur intersection conditionnelle, sans donnée réelle Seestar](images/exemple-intervalles-fictifs.svg)

**Lire sans image.** A accepte de −5 à +3 secondes ; B accepte de −6 à +1.
Leur intersection est de −5 à +1. C accepte de −4 à +2 ; les trois cas laissent de −4 à +1.
Ces nombres sont inventés pour expliquer le calcul. Ils ne sont pas les valeurs des observations du mainteneur.

Depuis PowerShell à la racine du projet :

```powershell
.\.venv\Scripts\python.exe examples/trace_time_intervals.py local/mon-exemple-intervalles-01.svg
```

Le programme crée le SVG et affiche les plages, l'intersection et `clock_qualified: false`.
Un fichier déjà présent provoque une erreur demandant un nouveau nom. Aucune observation ou requête externe n'est utilisée.
L'exemple fonctionne avec la seule bibliothèque standard de Python. Il ne lance aucun moteur de fouille.

### Fermer le travail ciblé

La galerie privée réunit les 16 vues et quatre fiches, avec mesures, hypothèses orbitales, limites et provenance.
Les empreintes des 16 FITS restent identiques. La figure publique est entièrement fictive ; les vues réelles nouvelles ne sont pas publiées.
Les contrôles portent sur le calcul, les fichiers et l'affichage. Aucun essai avec un enfant ou audit complet d'accessibilité n'est annoncé.
La suite applicative générale n'est pas relancée pour cette clôture ; son exécution précédente reste interrompue et ne vaut pas succès.

**Arrêt avant la grande analyse, comme demandé.** Le lot applicatif général reste en pause, sans nouvelle version publiée, tag ou release.

## 42. Reprendre le projet après une pause

**Mise à jour du 28 novembre 2026.** Le mainteneur remet le projet en activité.
L'arrêt décrit dans la section précédente appartient désormais à l'historique.
Nous reprenons d'abord la vérification du travail inachevé. La version publique reste `0.16.0-alpha.1`.

### Comprendre la reprise

Imagine un cahier laissé ouvert. Avant de poursuivre, on retrouve la page et on relit les notes.
Pour le logiciel, on vérifie les fichiers, les règles et les essais déjà conservés.
Une **empreinte** est un code calculé à partir d'un fichier. Elle aide à vérifier qu'il reste intact.
Une **copie Git de travail** contient les fichiers d'une branche. Elle permet d'isoler une modification.

![Schéma de reprise : conserver le travail, publier le plan, vérifier, puis choisir un essai local](images/schema-reprise-projet.svg)

**Lire sans image.** On conserve les fichiers inachevés et leurs empreintes.
On publie le plan. Trois relectures examinent le moteur, l'organisation des lots et la galerie.
Les tests fictifs complètent ces relectures. Leur bilan sert à choisir la correction ou le prochain essai.
Ce dessin explique l'ordre de travail. Ce n'est ni une capture d'écran ni une nouvelle observation.

### Voir l'état de sa copie

Ouvrir PowerShell dans le dossier du projet. Lire les trois commandes avant de les exécuter.
Ces commandes ne lancent aucun traitement d'image.

```powershell
git status --short
git diff --stat
git log -1 --oneline
```

1. `git status --short` liste les fichiers modifiés. Une sortie vide signifie que cette copie n'a pas de changement local.
2. `git diff --stat` résume les différences suivies. Les nouveaux fichiers non suivis n'y figurent pas encore.
3. `git log -1 --oneline` montre le dernier commit de cette branche. Son identifiant sert à retrouver cet état.

**Erreur possible :** « not a git repository » signifie que le terminal n'est pas dans le dépôt.
Ouvrir le bon dossier et recommencer. Ne pas supprimer les fichiers affichés pour faire disparaître une différence.

### Vérifier avant les vraies images

Le [plan R29](../ROADMAP.md#reprise-du-28-novembre-2026) attribue trois relectures : moteur, pipeline et galerie.
Le **pipeline** organise les étapes et conserve l'avancement d'un lot.
Le coordinateur relit aussi l'identification et les commandes de l'application.
Les premiers tests utilisent uniquement des images fictives. Les preuves réelles existantes restent conservées.

Le résultat attendu est un bilan : ce qui fonctionne, ce qui échoue et ce qui reste inconnu.
Si une correction est nécessaire, son plan est publié avant de modifier le programme.
Avant un nouveau lot réel, on vérifie les copies, l'espace disponible et les règles de l'essai.
Les paramètres sont fixés avant ses résultats. Aucun original n'est modifié.

**Petite vérification.** Peux-tu expliquer pourquoi « projet actif » ne signifie pas « toute l'archive déjà analysée » ?
Réponse attendue : la reprise commence par les vérifications ; le bilan indiquera les images réellement traitées.
Les règles de [rédaction accessible](REDACTION-ACCESSIBLE.md) s'appliquent à cette section, sans conformité complète ou essai avec un enfant revendiqué.

### Ce que la première vérification a montré

Les trois agents ont relu des parties distinctes. Le coordinateur a aussi relu l'identification et les commandes.
Les **106 tests fictifs ciblés ont réussi en 6,48 secondes** sur le travail local inachevé.
Le premier lancement avait échoué sur les droits du dossier temporaire. Le rejeu a utilisé un nouveau dossier local.
Ces tests ne prouvent pas que toutes les situations sont couvertes.

Un exemple simple montre pourquoi la provenance compte.
Deux archives peuvent contenir chacune un fichier nommé `champ/pose.fit`.
Le même nom ne prouve pas qu'il s'agit de la même observation.
La revue a repéré un rapprochement trop permissif par fin de chemin.
Le premier correctif devra refuser ce rapprochement lorsqu'un identifiant complet différent est déjà connu.

Un autre exemple concerne la durée couverte.
Le profil actuel cherche une paire de points éloignés d'au moins la moitié de la fenêtre.
Un passage visible seulement au début peut donc être manqué, même sur trois poses.
Cette limite doit rester visible ; le seuil de luminosité ne sera pas modifié pour masquer le manque.

Le [bilan de reprise et ses tâches](../ROADMAP.md#bilan-de-reprise-et-corrections-à-préparer) conserve aussi les points sur la mémoire et la galerie.
Les scénarios non encore reproduits y sont distingués des deux exemples vérifiés en mémoire.
Les tests applicatifs de reprise utilisent six fichiers `tests/test_archive_*.py` encore locaux.
Ils ne sont pas fournis par la seule version publique `0.16.0-alpha.1` ; aucune commande publique manquante n'est présentée comme reproductible.

## 43. Vérifier la provenance avant de choisir une copie

Le [guide R29-C1](PROVENANCE-COPIES.md) explique la règle, les mots nouveaux et chaque résultat attendu.
Un même nom de fichier peut apparaître dans deux archives.
Le programme doit retrouver l'origine déclarée, puis vérifier l'empreinte de la copie.

![Schéma fictif : une copie de l'archive B ne remplace pas l'observation attendue dans A ; les anciens chemins relatifs demandent une déclaration explicite](images/schema-provenance-c1.svg)

**Lire sans image.** L'inventaire attend une pose de A. Le manifeste ne propose que la pose portant le même nom dans B.
La règle conserve l'état indisponible. Elle ne choisit pas B parce que la fin du chemin ressemble à celle de A.
Pour un ancien chemin relatif, une table explicite peut désigner A si la provenance est réellement connue.
Le schéma est entièrement fictif. Il ne montre aucun fichier ou résultat d'observation privé.

Depuis PowerShell à la racine du dépôt :

```powershell
python examples/check_archive_provenance.py
```

Lire les trois décisions : `unavailable`, `refused`, puis `matched`.
Le code `0` signifie que les décisions fictives sont attendues. Aucune photo n'est ouverte.
En cas de fichier d'exemple introuvable, vérifier le dossier courant et la version de la copie du dépôt.
Le guide donne les autres erreurs et leurs actions utiles.

Le composant de provenance est publié séparément. Son branchement au lot local `0.17` est testé et fourni comme patch.
Les fichiers de départ de ce branchement restent locaux : sa reproduction publique complète attend C5.
Les seuils de détection, les données historiques et les originaux restent inchangés.

## 44. Vérifier la place avant de charger les images

Le [guide R29-C2](BUDGET-CHARGEMENT.md) explique le budget de chargement avec des mots définis et un exemple sans photo.
La mémoire vive conserve les données pendant les calculs. Un Mio vaut 1 048 576 octets.
Une fenêtre regroupe les poses traitées ensemble.

![Schéma fictif : contrôler les en-têtes, les capacités et l'estimation avant de charger les pixels ; budget par défaut de 256 Mio](images/schema-budget-c2.svg)

**Lire sans image.** Le programme lit les renseignements des copies locales.
Il vérifie le nombre de poses, leur taille et leur format. Il estime ensuite la place prévue pour le chargement.
Les pixels ne sont demandés qu'après acceptation. Un refus conserve son motif.
Ce schéma explique une méthode ; il ne montre pas une mesure de mémoire ou une observation réelle.

Depuis PowerShell à la racine du dépôt :

```powershell
python examples/check_archive_load_budget.py
```

Le résultat attendu comporte quatre décisions : `accepted`, puis trois fois `refused`.
Le code `0` indique que les décisions fictives sont attendues. Aucun tableau de pixels n'est créé.
Si le fichier est introuvable, vérifier le dossier courant et la version du dépôt.
Le guide fournit les autres erreurs, leurs motifs et des actions utiles.

Le budget par défaut est de 256 Mio. Le modèle prévoit huit octets par pixel décodé, une copie transitoire et une réserve de 16 Mio.
C'est une estimation du chargement, pas une mesure ou une limite de toute la mémoire du processus.
La recherche et le système peuvent demander davantage. La qualification des ressources du traitement complet reste distincte.
Les capacités natives de huit poses et de 20 000 000 pixels par pose restent inchangées.

Le composant et son exercice sont publics. Le branchement à quatre fichiers locaux est fourni comme patch, avec ses empreintes.
Les fichiers complets de départ ne sont pas encore publics : la reproduction publique complète de ce branchement reste C5.
Les originaux, seuils historiques et anciens rapports restent intacts. Aucun accès USB ou catalogue astronomique n'est utilisé pour C2.

## 45. Vérifier la cohérence avant de dessiner la galerie

Le [guide R29-C3](GALERIE-COHERENTE.md) définit les mots nouveaux et explique les résultats attendus.
Deux identifiants visant une même copie ne peuvent pas annoncer des empreintes différentes.
Un lien de fiche utilise le chemin absolu déjà validé, même si l'entrée avait un chemin relatif.

![Schéma fictif : des empreintes cohérentes pour une même copie ; les contradictions sont refusées avant création des médias](images/schema-galerie-c3.svg)

**Lire sans image.** Deux déclarations identiques restent cohérentes. Deux déclarations différentes pour la même copie provoquent un refus.
Une fiche différée ne vérifie pas le contenu réel du fichier.
Ce dessin est un schéma fictif, pas une capture d'écran ou une observation.

Depuis PowerShell à la racine du dépôt :

```powershell
python examples/check_gallery_integrity.py
```

Les valeurs attendues sont `accepted`, `refused` et `not_verified`, avec un code de retour `0`.
Si l'exemple est introuvable, vérifier le dossier courant et la version du dépôt.
Le guide explique les autres erreurs et les actions utiles. Aucun fichier d'observation n'est ouvert par l'exemple.
Le composant est public ; la reproduction complète de son branchement au pilote local reste C5.

## 46. Voir ce que les passages courts peuvent manquer

Le guide existe en [français](PASSAGES-COURTS.md) et en [anglais](en/PASSAGES-COURTS.md), avec le même exemple et les mêmes limites.
Une amorce est une paire de positions utilisée pour proposer un mouvement.
Dans une fenêtre de 100 secondes, le profil figé exige une paire couvrant au moins 50 secondes.

![Schéma fictif bilingue : présence seulement à 0, 10 et 20 secondes, trop courte pour une amorce de 50 secondes](images/schema-passages-courts.svg)

**Lire sans image.** Trois positions sur 20 secondes ne donnent aucune paire assez longue.
Un résultat `search_complete=True` peut donc accompagner ce manque.
Le nouveau diagnostic explique le domaine parcouru ; il ne promet pas la recherche de tous les mobiles.
Le dessin illustre des temps fictifs, sans photographie ou capture reconstituée.

Depuis PowerShell à la racine du dépôt :

```powershell
python examples/check_short_passage_coverage.py
```

Le premier cas affiche `[]` pour les paires autorisées ; le second affiche `[[0, 2]]`, avec code `0`.
Ces indices désignent les première et troisième poses. L'exemple ne cherche pas de positions.
Si le fichier est introuvable, vérifier le dossier courant et la version du dépôt.
Le guide donne les entrées invalides, les actions utiles et les limites de la reproduction.
Les commentaires du composant sont FR/EN ; la généralisation bilingue est un chantier suivi distinctement.

## 47. Réunir les protections et essayer la fouille fictive

Cette étape correspond à R29-C5. Les fichiers applicatifs complets réunissent maintenant C1 à C4.
Les anciens patchs restent les preuves des étapes préparatoires. Il n'est pas nécessaire de les appliquer à cette version.
La livraison C5 initiale est `0.17.0-alpha.1`, écrite `0.17.0a1` par Python.
Cette édition suit aussi `0.17.0-alpha.2` / `0.17.0a2`, qui conserve les calculs et améliore le registre et les explications.
Une préversion permet de vérifier un logiciel encore expérimental.

![Schéma fictif bilingue : copies locales, contrôles avant pixels, recherche avec reprise et galerie ; les refus restent conservés](images/schema-integration-c5.svg)

**Lire sans image.** Les manifestes nomment les copies. Les contrôles vérifient provenance, empreinte, en-têtes et budget.
La recherche enregistre chaque fenêtre. La galerie conserve les fiches, y compris celles dont les images sont différées.
Le budget estime le chargement ; il ne mesure pas toute la mémoire utilisée.
Un candidat reste à examiner. Le schéma n'est ni une observation, ni une capture d'écran.

### Préparer les outils

Terminer d'abord l'[installation](../INSTALL.md). Ouvrir PowerShell dans le dossier du projet.
Une personne débutante peut demander l'aide d'un adulte pour cette préparation.
Ces commandes n'accèdent pas aux observations ni à l'USB :

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
& $python -m gar --version
& $python -m gar archive-survey --help
```

**Résultat attendu dans cette édition.** La version est `0.17.0a2`. L'aide présente notamment `--source-map` et `--maximum-load-mib`.
Si la commande est inconnue, vérifier la version installée et terminer l'installation depuis cette copie du projet.
Si Python est introuvable, vérifier le dossier courant ; ne pas chercher sur le support des observations.

### Créer et analyser des images inventées

Une **recette** fixe les images fictives avant l'essai. Une **graine** permet de les fabriquer de nouveau.
Les réponses sont conservées à part : la recherche ne les reçoit pas.
Choisir un nouveau dossier. Le programme refuse d'écraser une expérience précédente.

```powershell
$demoRoot = Join-Path $projectRoot 'local\atelier-c5-01'
& $python .\examples\make_archive_demo.py $demoRoot --run --gallery-limit 3
$LASTEXITCODE
```

**Résultat attendu.** `development` et `reserved` contiennent chacun vingt poses fictives, des manifestes, une analyse et une galerie.
`demonstration-summary.json` conserve les comptes observés. Le script termine avec le code `0` si l'exécution finit.
Lire aussi l'état des analyses : ce code du script ne garantit pas que chaque pose est exploitable.
Les refus et résultats négatifs font partie du bilan ; ne pas modifier les seuils pour obtenir un nombre désiré.

```powershell
$summary = Get-Content -LiteralPath (Join-Path $demoRoot 'demonstration-summary.json') -Raw | ConvertFrom-Json
$summary.development.summary
Invoke-Item -LiteralPath (Join-Path $demoRoot 'development\gallery\index.html')
```

**Petite vérification.** Trouver le nombre de poses analysées et les médias différés.
Ouvrir une fiche. Comparer ses positions à la planche fixe avant d'ouvrir le GIF.
Le rythme du GIF sert à lire le mouvement ; il ne représente pas la vitesse céleste réelle.

### Reprendre sans refaire les fenêtres

Une **reprise** réutilise des résultats dont les empreintes correspondent.
Elle demande les mêmes copies, paramètres et sources Python :

```powershell
$development = Join-Path $demoRoot 'development'
& $python -m gar archive-survey (Join-Path $development 'inventory.json') --workset (Join-Path $development 'workset.json') --output (Join-Path $development 'analysis') --resume
$LASTEXITCODE
```

**Résultat attendu.** Les fenêtres terminées sont relues et vérifiées ; le code vaut `0` ou `2` selon la couverture conservée.
Si les paramètres ou le code diffèrent, la reprise est refusée. Garder l'ancien dossier et choisir une nouvelle sortie.
Ne jamais modifier une empreinte dans `checkpoint.json` pour contourner ce refus.
Pour comparer un autre profil, choisir une autre sortie et ses options avant l'analyse.

Le [guide complet](FOUILLE-ARCHIVES.md) explique chaque fichier et les médias différés.
Le contrat existe en [français](CONTRAT-FOUILLE-ARCHIVES.md) et en [anglais](en/CONTRAT-FOUILLE-ARCHIVES.md).
Les commentaires FR/EN expliquent aussi les unités, contrôles, étapes et limites dans les nouveaux modules.
Leur comparaison de structure exclut les changements de calcul pour les fichiers relus uniquement à des fins pédagogiques.
La traduction de tout le dépôt reste un chantier distinct ; aucun essai avec un enfant ou audit complet n'est revendiqué.

### English companion: reproduce the fictional exercise

First complete [installation](../INSTALL.md). Open PowerShell in the project folder.
The commands above use local fictional images and never access USB devices.
`--version` should display `0.17.0a2` in this edition; the original C5 delivery was `0.17.0a1`.
Help should list `--source-map` and `--maximum-load-mib`.
If Python or the command cannot be found, check installation and the current folder.

Run the generator with `--run --gallery-limit 3` in a new `local/atelier-c5-01` folder.
Each split contains twenty fictional frames, manifests, analysis and a gallery.
The recipe and random seeds are fixed; the search never receives the separate answer file.
The script's exit code `0` means execution finished; inspect the survey state separately for partial coverage.
Read `demonstration-summary.json`. Find analysed-frame and deferred-media counts, then open a review card and its static sheet.
GIF playback is artificial and does not represent actual celestial speed.

The resume command above reuses verified windows only with identical copies, parameters and Python sources.
Its code is `0` or `2` according to retained coverage. On rejection, preserve the output and choose a new folder.
Never edit checkpoint hashes to bypass a refusal. Choose any different profile before a separate run.
The [English contract](en/CONTRAT-FOUILLE-ARCHIVES.md) defines inputs, budgets, exit codes and scientific limits.
The bilingual diagram shows local copies, checks before pixels, window search with checkpoints and a gallery retaining refusals.
Loading estimates are not process-wide memory guarantees. Candidates remain proposals, not confirmed discoveries.

## 48. Vérifier un petit lot avant de rechercher des objets

Le guide de préparation existe en [français](PREPARER-PILOTE-LOCAL.md) et en [anglais](en/PREPARER-PILOTE-LOCAL.md).
Il donne toutes les commandes pour refaire cette étape avec des images inventées.
Un pilote est un essai limité avant un traitement plus grand.

![Schéma fictif bilingue : les quatre fenêtres couvrent les dix-huit poses, avec un dernier recouvrement de six poses](images/schema-preparation-pilote.svg)

**Lire sans image.** Pour dix-huit poses, les fenêtres couvrent 1–8, 5–12, 9–16 et 11–18.
Le recouvrement courant vaut quatre poses. La dernière fenêtre partage six poses pour couvrir la fin.
La règle reste celle du moteur existant. Ce dessin n'est pas une observation ou une capture d'écran.

Depuis PowerShell dans le dossier principal du projet :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python .\examples\prepare_archive_pilot.py --help
```

**Résultat attendu.** L'aide décrit `selection`, `--output` et `--local-root`. Aucun FITS n'est ouvert.
Si le fichier est introuvable, vérifier le dossier courant et la mise à jour du dépôt.
Suivre ensuite les six étapes du guide : créer l'exercice fictif, figer ses choix, préparer et lire les refus.

La préparation vérifie seulement les entrées, leurs en-têtes et les ressources.
Les empreintes lisent les octets en flux sans décoder un tableau de pixels.
Une entrée de manifeste est choisie par son indice exact ; aucun nom ressemblant ne la remplace.
Une mémoire inconnue ou insuffisante empêche le passage. Les réserves ne garantissent pas le pic mémoire futur.
Le bilan garde les erreurs d'en-tête et les copies devenues illisibles.
Un résultat prêt demande encore un plan distinct avant de lancer la recherche réelle.
Cette étape ne produit aucun candidat et ne qualifie aucune horloge.

### English companion: check a small input set

The [complete English guide](en/PREPARER-PILOTE-LOCAL.md) explains every command using fictional images.
Run the help command above from the main project folder; it lists `selection`, `--output` and `--local-root` without opening FITS files.
If the script cannot be found, check the current folder and repository version.
Follow the six guide sections to create fictional inputs, freeze choices, prepare and inspect refusals.

The diagram shows fictional windows 1–8, 5–12, 9–16 and 11–18.
Usual overlap is four frames; the final six-frame overlap covers the tail under the existing rule.
Preparation verifies exact manifest entries, hashes, headers and available resources without decoding pixel arrays.
Missing or insufficient memory prevents passage; reserves cannot guarantee future peak memory.
Header errors and unreadable copies retain explicit refusals. Readiness requires a separate pilot plan before searching real images.
No candidate or clock qualification is produced here.

## 49. Lire un résultat partiel avec prudence

Le nouveau guide existe en [français](LIRE-BILAN-PILOTE.md) et en [anglais](en/LIRE-BILAN-PILOTE.md).
Il propose un exercice sans FITS : écrire un petit bilan fictif, puis retrouver ses états et ses limites.
Un état est une étiquette qui décrit ce que le programme a fait pour une entrée.

![Schéma fictif bilingue : huit entrées comptées, dont trois analysées, trois partielles, une copie absente et un empilement hors domaine](images/schema-lecture-bilan.svg)

**Lire sans image.** A, B et C forment une séance de trois poses analysées.
D, E et F forment une autre séance de trois poses dont le recalage est refusé ; seules les traînées sont examinées.
G n'a pas de copie. H est un empilement exclu. Les huit entrées sont comptées, mais l'analyse reste incomplète.
Ce dessin est fictif. Aucun candidat n'est fabriqué pour illustrer un succès.

Le guide donne les commandes PowerShell et le résultat attendu : somme des états égale à huit, analyse complète égale à `False`.
Si le fichier n'existe pas, créer d'abord le petit exemple du guide dans un nouveau dossier `local/`.
Ne pas essayer d'importer cet extrait abrégé dans la galerie : il sert uniquement à apprendre à lire les comptes.

Un programme peut terminer son parcours alors qu'un profil n'a pas pu fonctionner.
Le recalage refusé peut empêcher les points mobiles et les formes diffuses sans empêcher la recherche de traînées.
Un profil désactivé reste non évalué, même si une ancienne branche de diagnostic le mentionne comme indisponible.
Zéro candidat ne démontre donc pas l'absence d'objet mobile.

Le premier essai opérationnel conserve ses résultats et nouveaux médias éventuels dans les dossiers privés.
Il ne termine pas le jalon T1 d'une séance complète connue.
Les réserves de ressources sont surveillées, avec méthode et limites ; la mémoire du petit lanceur Python ne mesure pas celle du calcul.
Le prochain diagnostic doit expliquer les refus, sans changer les seuils pour obtenir un résultat souhaité.

### English companion: read partial results carefully

The [English guide](en/LIRE-BILAN-PILOTE.md) provides a PowerShell exercise without FITS files.
Its fictional summary has eight records: three analysed, three partial, one missing copy and one unsupported stack.
Two distinct three-frame sessions respect the minimum required for temporal searches.
The state counts sum to eight, while `archive_fully_analysed` remains `False`.
If the file is missing, create the guide's example in a new `local/` folder first.
The abbreviated excerpt is a reading exercise and cannot be imported into the gallery.

A finished run can contain unavailable profiles. Failed registration can prevent point and diffuse searches while streak searches finish.
A disabled profile remains unevaluated even if an existing refusal diagnostic mentions it as unavailable.
Zero candidates therefore cannot establish no moving object. No candidate or GIF is invented to illustrate success.
The limited operational pilot does not complete T1's full-session milestone.
Real results remain private; monitoring records its method and limitations, including the difference between launcher and computation memory.

## 50. Suivre la traduction et les explications du code

Le guide du chantier existe en [français](BILINGUISME.md) et en [anglais](en/BILINGUISME.md).
Il définit un glossaire commun et explique comment garder les mêmes faits dans les deux langues.
Un inventaire est une liste de supports à relire. Sa présence ne signifie pas que les traductions sont terminées.

![Schéma fictif bilingue : inventorier, relire le contexte, traduire ou commenter, puis vérifier les faits et limites](images/schema-bilinguisme.svg)

**Lire sans image.** Le relevé crée une liste de travail. La relecture précède la traduction ou le commentaire.
La vérification contrôle les mots, commandes, unités, résultats et limites.
Un fichier anglais présent ne prouve pas qu'il correspond encore au français.
Ce schéma est un dessin explicatif, pas une capture d'écran.

Depuis PowerShell dans le dossier du projet :

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\inventaire-tutoriel-01.json'
& $python .\examples\audit_bilingual_inventory.py --root $projectRoot --output $output
```

**Résultat attendu.** Un JSON apparaît et les comptes sont affichés.
Le nombre dépend du commit ; il ne constitue pas un score de qualité.
Si la sortie existe déjà, choisir un nouveau nom. Si Git ou Python manque, terminer l'installation.
Le guide fournit la lecture du JSON et les erreurs possibles.

Le script n'exécute pas les sources recensées. Il ne lit pas les contenus des FITS ou médias binaires.
Un repère `FR:` ou `EN:` aide à trouver une explication ; il ne garantit pas une traduction complète.
Pour les prochains commentaires, comparer les instructions reconnues par Python avant et après.
Garder aussi les anciennes empreintes : même une phrase de commentaire modifie la signature d'une reprise de fouille.
Les anciennes preuves ne sont pas réécrites. Le chantier progresse par lots publiés et vérifiés.

### English companion: track translation and code explanations

The [English guide](en/BILINGUISME.md) defines shared terminology and the bilingual workflow.
Run the command above from the project folder with Python and Git installed.
It writes a new JSON inventory and prints counts tied to a commit, without executing sources or reading FITS/binary media.
If output already exists, choose a new name; if tools are missing, complete installation.

The diagram shows inventory, context review, translation or comments, then verification.
An English file or an `EN:` marker cannot prove translation quality or equivalence.
Future comments-only work compares Python instructions while preserving historical hashes and results.
A comment edit still changes survey resume signatures. Earlier evidence must remain intact.

## 51. Lire le code expliqué et conserver les moteurs gelés

Le guide de révision existe en [français](REVUE-CODE-BILINGUE.md) et en [anglais](en/REVUE-CODE-BILINGUE.md).
Il explique commentaire, docstring, structure Python et empreinte avant de présenter les vérifications.
Une docstring est un texte associé à un module ou une fonction ; certains outils peuvent l'afficher.

![Schéma fictif bilingue : sauvegarder les sources, ajouter les explications et comparer les instructions ; les empreintes peuvent changer](images/schema-revue-code-bilingue.svg)

**Lire sans image.** Les instructions peuvent rester égales après ajout des explications, mais les empreintes changent.
La version et le correctif du registre sont des changements déclarés, vérifiés séparément.
Ce schéma est fictif ; il ne représente pas une mesure astronomique.

Le lot ajoute des explications dans les familles d'inventaire, de temps, de WCS, de recherche et de rapports.
Quatre sources historiques ont aussi des empreintes gelées dans leurs recettes.
Elles restent exactes. Leurs [copies de lecture bilingues](code-bilingue/README.md) se consultent sans être exécutées ou importées.
Les empreintes historiques ne sont pas remplacées pour rendre les tests verts.

Le guide propose aussi un exercice sans observation pour le registre privé.
La version `0.17.0a2` refuse un registre fictif de mauvais type avec un message maîtrisé et le code `1`.
L'exercice crée un nouveau dossier sous `local/` et ne modifie pas le registre réel du projet.
Si la version est plus ancienne, terminer sa mise à jour avant l'exercice.

Les tableaux du guide donnent commandes, résultats attendus et solutions aux erreurs.
Une ancienne reprise peut être refusée avec les nouvelles empreintes : conserver son code et ses preuves, ou choisir une sortie neuve.
Les exemples et tests restent un volet de révision distinct. L'interface complète n'est pas encore traduite.

### English companion: read explanations and preserve frozen engines

The [English review guide](en/REVUE-CODE-BILINGUE.md) defines comments, docstrings, Python structure and hashes.
The fictional diagram shows preserved sources, added explanations and instruction comparison; hashes may still change.
The version and registry fix are intentional changes checked separately from comments.

Four historical runtime modules remain byte-identical because recipes freeze their hashes.
Their [bilingual reading copies](en/code-bilingue/README.md) must be read without execution or import.
Reference hashes are never replaced merely to make tests pass.

The guide's observation-free exercise creates a separate fictional registry under `local/`.
Version `0.17.0a2` rejects its wrong JSON type with a controlled message and exit code `1`.
Update first if an older version appears. The project's real registry remains unchanged.
Preserve exact earlier code and evidence for old checkpoints, or choose a new output folder.
Examples, tests and a fully translated interface remain separate work.

**Vérification du chapitre 51.** Reproduction depuis `67ad1d1` : 1 079 tests réussis. Les trois blocs du guide fonctionnent avec le paquet installé dans un dossier neuf, sans observation. Les quatre avertissements concernent des fichiers fictifs volontairement incomplets.

**Chapter 51 verification.** Clean reproduction at `67ad1d1`: 1,079 tests pass. The three guide blocks work with the installed package in a new folder, without observations. The four warnings concern deliberately incomplete fictional files.

## 52. Choisir la langue des pages d’entrée

**Ce que vous allez apprendre.** Passer du français à l’anglais, puis revenir au même guide.
Un navigateur suffit. Aucune observation ou commande scientifique n’est nécessaire.
Le parcours détaillé existe en [français](LIRE-EN-DEUX-LANGUES.md) et en [anglais](en/LIRE-EN-DEUX-LANGUES.md).

![Schéma explicatif bilingue : deux langues mènent aux mêmes commandes et limites ; les autres pages encore françaises restent signalées](images/schema-choix-langue.svg)

**Lire sans image.** Sélectionner une langue change les explications. Les commandes, fichiers et réserves restent les mêmes.
Le schéma est un dessin explicatif, sans capture d’écran ou photo réelle.

1. Ouvrir [README.md](../README.md), la page d’accueil.
2. Choisir « English version » près du début.
3. Vérifier que la page ouverte s’appelle `README.en.md`.
4. Choisir « Version française » pour revenir.

**Résultat attendu.** Les deux pages décrivent le même projet. Aucun fichier ne doit être renommé.
Si le lien manque, vérifier la version du dépôt. Conserver les anciens dossiers utiles à une reproduction.
Les six pages d’entrée traduites sont l’accueil, l’installation, la contribution, la gouvernance, les versions et les avis de licences.
Le reste du projet est traduit par lots. Les messages du logiciel peuvent encore être français.

Ouvrir les deux installations côte à côte. Repérer une commande et comparer son texte exact.
Ne pas traduire ses options ou ses noms de fichiers. Reformuler avec vos mots l’explication qui l’accompagne.
Le texte de licence officiel reste dans COPYING ; ses explications traduites ne le remplacent pas.
Une correspondance plausible reste une hypothèse dans les deux langues.
Aucun essai avec un enfant, qualification scientifique ou conformité complète n’est annoncé par cette activité.

### English companion: choose a language

The walkthrough is available in [English](en/LIRE-EN-DEUX-LANGUES.md).
Open the French overview, select “English version”, then use “Version française” to return.
Expected result: the page changes between `README.md` and `README.en.md`; no file needs renaming.
The diagram shows two languages leading to the same commands and limits. It is an explanatory drawing without observation data.

Six complete entry pages cover overview, installation, contributing, governance, versioning and licence notices.
Other guides and software messages may still be French. A missing language link can indicate an older repository copy.
Preserve exact earlier code and results when reproducing earlier experiments.
Compare a command in the two installation pages. Copy it exactly, then explain the surrounding instructions in your own words.
Official COPYING remains authoritative; translated explanations do not replace it.
A plausible match stays a hypothesis in both languages. This activity claims no child test, scientific qualification or complete accessibility conformity.

**Vérification du chapitre 52.** Depuis `999225e`, les six paires conservent leurs 21 blocs de code et leurs cibles de liens/ancres. Les revues croisées sont internes. Aucun ancien essai scientifique n’est rejoué pour ce lot documentaire.

**Chapter 52 verification.** At clean commit `999225e`, the six pairs preserve their 21 code blocks and valid local links/anchors. Cross-reviews are internal. Earlier scientific experiments are not replayed for this documentation batch.

## 53. Comprendre un refus de recalage conservé

**Ce que vous allez apprendre.** Lire les contrôles d’un modèle déjà enregistré, sans refaire l’analyse des images.
Un modèle de recalage décrit comment placer une image dans le repère d’une autre.
Le guide existe en [français](DIAGNOSTIC-RECALAGE-ARCHIVES.md) et en [anglais](en/DIAGNOSTIC-RECALAGE-ARCHIVES.md).
Il propose un petit rapport entièrement inventé, sans FITS ni clé USB.

![Schéma explicatif bilingue : six contrôles du modèle déjà conservé ; une porte échouée suffit au refus, une preuve absente reste inconnue](images/schema-portes-recalage.svg)

**Lire sans image.** On compare les nombres déjà enregistrés aux six critères fixés.
Une porte échouée explique un refus numérique. Une information absente empêche de vérifier cette porte.
Ces constats ne donnent pas automatiquement la cause physique du problème.
Le dessin et l’exercice sont fictifs ; ils ne représentent aucune nouvelle observation.

Les étoiles d’ajustement servent à calculer le modèle. Les étoiles de contrôle sont réservées pour le vérifier.
Leur nombre et leur répartition sont distincts : dix étoiles proches peuvent laisser une grande partie du champ sans contrôle.
Le résidu mesure l’écart entre deux positions comparées. Ici, son unité est le pixel natif.
Le modèle de l’image de référence est une identité : elle est déjà dans son propre repère.
Cette identité ne mesure pas une précision absolue dans le ciel.

1. Créer le petit exemple inventé décrit dans le guide.
2. Lancer le diagnostic sur ses rapports JSON, sans ouvrir d’image.
3. Lire chaque porte et le verdict conservé.
4. Comparer le résultat attendu et les inconnues de l’exercice.

**Résultat attendu.** Le nouveau bilan explique les décisions enregistrées. Il ne remplace aucun ancien rapport.
Une divergence entre les nombres et le verdict reste signalée. Elle n’est pas corrigée silencieusement.
Un modèle refusé peut bloquer toute une fenêtre, même si d’autres modèles de cette fenêtre passent leurs contrôles.
Une fenêtre est un groupe de poses examiné ensemble ; elle ne représente pas forcément une séance entière.
Le diagnostic ne crée aucun candidat et ne mesure pas la sensibilité aux mobiles.
Si le dossier de sortie existe, choisir un nouveau nom. Préserver les anciens résultats.

### English companion: understand a stored registration refusal

The [English guide](en/DIAGNOSTIC-RECALAGE-ARCHIVES.md) uses invented JSON reports, without FITS or external devices.
Registration places an image in a reference image’s coordinates.
Training stars fit the model; held-out check stars evaluate it. Their count and spatial coverage are separate checks.
Residuals compare positions in native pixels. Reference identity is not an absolute sky-accuracy measurement.

The diagram shows six checks on stored metrics. A failed check explains a numerical refusal; missing evidence stays unknown.
Create the fictional example, run the report-only diagnostic, then compare gates and the stored verdict.
Expected result: a new report explains earlier decisions without replacing them or recomputing image measurements.
A contradiction remains visible. One refused model can block a whole window even when other models pass.
A window is a group of frames, not necessarily a complete session.
The diagram is explanatory and the exercise is fictional. No new candidate, moving-object sensitivity or physical cause is established.
Choose a new output name when a folder already exists. Keep earlier results.

**Vérification du chapitre 53.** Depuis `13260e5`, 109 tests fictifs passent. Les quatre blocs exacts FR/EN créent l’exemple annoncé et donnent le code0. Les sources exécutées de l’application restent inchangées. Les dépendances étaient déjà préparées localement ; leur téléchargement n’est pas rejoué.

**Chapter 53 verification.** At clean commit `13260e5`, 109 synthetic tests pass. The four exact FR/EN blocks create the stated example and return exit0. Application runtime sources remain unchanged. Dependencies were already prepared locally; their download is not repeated.

## 54. Distinguer une recherche non demandée d’un refus

**Ce que vous allez apprendre.** Lire les états d’une recherche sans leur donner une portée excessive.
Le guide complet existe en [français](PROFILS-NON-DEMANDES.md) et en [anglais](en/PROFILS-NON-DEMANDES.md).
Il crée trois petits tableaux fictifs, sans ouvrir de FITS ou de support d’observations.
La préversion prévue est `0.17.0-alpha.3`, affichée `0.17.0a3` par Python.

![Schéma fictif bilingue : mêmes tableaux sans temps ; le profil désactivé est non demandé, le profil activé reste indisponible](images/schema-profils-demandes.svg)

**Lire sans image.** Deux appels utilisent les mêmes tableaux, sans temps déclarés.
Le premier laisse la recherche collective désactivée. Le second la demande.
Leurs états deviennent respectivement `not_requested` et `unavailable`.
Les profils ponctuel et diffus restent indisponibles ; la recherche de traînées peut terminer.
Ces états ne prouvent ni présence ni absence d’objet réel. Le dessin est un schéma, sans capture ou observation.

Un **profil** est une recherche avec ses règles. `shift_stack` décale et additionne des images suivant une liste fixée de déplacements.
Un **prérequis** est une information ou une étape nécessaire pour poursuivre.
Dans cet exercice, les temps manquent : les recherches entre poses ne peuvent pas poursuivre.
Les traînées sont cherchées dans chaque image et suivent leurs propres conditions.

1. Créer un dossier neuf avec le premier bloc du guide.
2. Copier son petit programme fictif avec le deuxième bloc.
3. Exécuter le troisième bloc et vérifier le code `0`.
4. Lire les deux JSON avec le dernier bloc.

**Résultat attendu.** Les deux fenêtres restent `partial`, avec zéro candidat dans cet exemple.
Le profil `shift_stack` est `not_requested` dans `disabled.json` et `unavailable` dans `enabled.json`.
Le zéro de l’exercice signifie que ses vérifications passent ; il n’accepte pas les recherches indisponibles.
Le programme exécute une petite recherche de traînées sur les tableaux inventés, sans recalage ou recherche profonde.
Cet exercice ne remplace pas les tests distincts des branches de recalage refusé.

La correction change l’état annoncé dans les refus précoces. Les calculs, seuils, modèles et anciens candidats restent conservés.
Les anciennes sorties ne sont pas réécrites. Une reprise ou une comparaison d’empreintes peut demander le code exact de son ancien essai.
Si le dossier existe, choisir un nouveau nom. Si la version diffère, vérifier la version prévue avant de poursuivre.
Aucun nouveau résultat de sensibilité sur un objet réel ou essai avec un enfant n’est revendiqué.

### English companion: unrequested and unavailable profiles

The [English guide](en/PROFILS-NON-DEMANDES.md) uses three computed arrays without FITS or observation devices.
It targets `0.17.0a3`. Two calls use the same fictional arrays without declared times.
The disabled collective profile stays `not_requested`; explicitly requesting it makes it `unavailable` because times are missing.
Point and diffuse profiles remain unavailable. Streak processing can finish under its separate rules.
The diagram is explanatory and contains no observation or screenshot.

Follow the four blocks to create a fresh folder, save the program, run it and read both JSON files.
Expected result: both windows stay `partial` with zero candidates in this example; the exercise returns exit0.
That exit code checks the fictional example, without accepting unavailable searches or measuring sensitivity.
The program does run a small streak search on generated arrays, without registration or deep search.
Separate tests cover registration refusals. Existing calculations, thresholds, models, candidates and historical reports are preserved.
A changed hash or checkpoint can require exact earlier code. Use a new folder if the output exists and check the intended version first.
No new real-object result or child-user test is claimed.

**Vérification du chapitre 54.** Depuis `6e47b4c`, 152 tests ciblés et les quatre blocs exacts du guide passent. La suite complète sur les mêmes sources gelées compte 1 213 tests réussis ; quatre avertissements concernent des FITS fictifs incomplets de tests de refus. Le paquet installé hors ligne reproduit les deux états attendus. Aucun nouvel essai réel.

**Chapter 54 verification.** At clean commit `6e47b4c`, 152 targeted tests and the four exact guide blocks pass. The full suite on the same frozen sources has 1,213 passing tests; four warnings concern incomplete fictional FITS rejection fixtures. The offline installed package reproduces both expected states. No new real-data trial.

## 55. Lire les recettes avec des commentaires français et anglais

**Ce que vous allez apprendre.** Suivre les étapes d’une recette, avec des explications dans les deux langues.
Une recette est un programme qui enchaîne plusieurs actions.
Le [tableau des copies](code-bilingue/README.md) relie huit recettes conservées à leurs copies de lecture.
Le parcours détaillé figure dans le guide [français](REVUE-CODE-BILINGUE.md#8-lire-huit-recettes-sans-les-changer) et [anglais](en/REVUE-CODE-BILINGUE.md#8-read-eight-recipes-without-changing-them).

![Schéma fictif bilingue : l’original reste exact, sa copie explique les étapes et un test compare les instructions sans exécuter la copie](images/schema-recettes-commentees.svg)

**Lire sans image.** L’original conserve son rôle dans l’application ou l’ancienne recette.
La copie contient des explications utiles FR/EN, avec les mêmes instructions.
Un test compare les textes analysés sans importer la copie. Ce dessin est explicatif, sans observation.

Ouvrir original et copie côte à côte. Commencer par le rôle du module, puis lire une fonction.
Une fonction rassemble des instructions sous un nom. Ses commentaires expliquent les unités, contrôles, refus et limites.
Dans `reproduce_series34.py`, retrouver la branche qui appelle `prepare` lorsque la phase vaut `prepare`.
Cette activité se fait par lecture ; aucun FITS ou téléchargement n’est nécessaire.

Ne pas exécuter, importer ou remplacer les originaux par leurs copies expliquées.
Lancer seulement les recettes originales dans leurs consignes et autorisations documentées.
Le guide donne une commande de test : douze paires doivent passer, avec leurs empreintes et instructions conservées.
Une différence doit être expliquée ; conserver le message sans changer l’empreinte de référence.

Le lot conserve les sources de l’application et des recettes. La version reste `0.17.0-alpha.3`.
Les autres exemples et tests restent à relire et commenter par lots.
La comparaison du code ne valide ni une identité de satellite, ni une méthode scientifique, ni la compréhension d’un enfant.

### English companion: read bilingual recipe explanations

The [English reading guide](en/REVUE-CODE-BILINGUE.md#8-read-eight-recipes-without-changing-them) links eight preserved recipes to annotated copies.
A recipe links several steps. Open original and reading copy side by side, then read the module purpose and one function.
Find the branch calling `prepare` when the selected phase is `prepare` in `reproduce_series34.py`.
This is a reading task without FITS or downloads. The diagram shows preserved originals, explained copies and a text-only instruction comparison.

Do not run, import or substitute the reading copies. Use original recipes within their documented instructions and authorisations.
The guide's test should pass twelve pairs by checking hashes and parsed instructions. Keep any failure message without replacing reference hashes.
Runtime sources stay intact and the application remains `0.17.0-alpha.3`.
Other examples and tests remain future review batches. Code comparison does not establish satellite identity, scientific validity or child comprehension.

**Vérification du chapitre 55.** Depuis `3572036`, les douze paires passent. La nouvelle commande exacte du guide fonctionne avec un interpréteur neuf et pytest déjà disponible localement. Les 72 cibles de liens sont présentes ; les 155 sources originales restent intactes et aucune copie n’est exécutée ou importée.

**Chapter 55 verification.** At clean commit `3572036`, all twelve pairs pass. The new exact guide command works with a new interpreter and locally prepared pytest. All 72 link targets exist; the 155 original sources remain intact and no reading copy is executed or imported.

## 56. Voir quels échantillons influencent un calcul

**Ce que vous allez apprendre.** Distinguer les points choisis pour classer une hypothèse des points utilisés dans d’autres calculs.
Le guide existe en [français](ECHANTILLONS-ORBITAUX.md) et en [anglais](en/ECHANTILLONS-ORBITAUX.md).
Il utilise onze tableaux fixés avant leurs résultats, sans image, catalogue ou orbite réelle.

![Schéma fictif bilingue : des points encadrent l’entrée et la sortie, tandis que deux voisins influencent la direction au point central](images/schema-echantillons-orbitaux.svg)

**Lire sans image.** Neuf points inventés portent les indices 0 à 8.
Les points 1 à 7 se trouvent dans le segment. Les points 0 et 8 peuvent encadrer son entrée ou sa sortie.
Au point 4, la direction dépend des voisins 3 et 5 dans cet exemple.
Un point exclu du classement peut donc encore contribuer ailleurs. Le dessin est explicatif, sans observation.

Un **échantillon** rassemble ici un temps et une position inventés.
Un **masque** choisit certains échantillons avec des oui/non.
Le code déclaré, les valeurs finies, l’horizon et l’appartenance au segment restent des conditions différentes.
Être hors du segment n’est pas automatiquement une erreur numérique.

1. Préparer la variable de sortie avec le premier bloc du guide.
2. Lancer le petit diagnostic avec le deuxième bloc.
3. Lire ses cas, comparaisons et contributions avec le troisième bloc.

**Résultat attendu.** Onze cas sont écrits dans un nouveau dossier local.
Un point perturbé peut changer une borne temporelle ; un voisin perturbé peut changer la direction.
Un autre point perturbé ne change aucun de ces résultats. Les trois constats restent conservés.
Des valeurs non finies sont signalées et représentées par `null` dans le JSON, avec leurs emplacements.
Les résultats numériques finis ne prouvent pas que toutes les conditions de calcul sont satisfaites.

Le diagnostic rejoue une fonction d’intervalle isolée, avec les mêmes instructions que l’originale.
Il ne lance ni recette orbitale, ni propagateur SGP4, ni recalage d’image.
Il ne choisit pas de masque corrigé et ne change pas les trois correspondances historiques.
Le guide cite les documentations techniques primaires de NumPy en UQAM-APA.
L’effet sur les vraies données reste inconnu. Aucun objet, horloge ou résultat scientifique réel n’est validé par cet exercice.

Si la sortie existe, choisir un nouveau nom et garder les preuves précédentes.
Les sources historiques et la version `0.17.0-alpha.3` restent conservées.

### English companion: trace sample influence

The [English guide](en/ECHANTILLONS-ORBITAUX.md) uses eleven fixed invented cases without images, catalogues or real orbits.
Nine samples carry indices 0 through 8. Samples outside the segment can bracket entry or exit; neighbours 3 and 5 influence direction at sample 4 in this example.
The diagram shows these separate roles without observation data.

Follow three blocks to select a fresh output, run the mathematical diagnostic and read its report.
Expected result: eleven cases. A perturbed sample changes a time bound, a perturbed neighbour changes direction, and another perturbation changes neither.
All outcomes are retained. Nonfinite values are explicitly recorded and written as JSON null with their locations.
Finite numerical output does not establish that all calculation conditions hold.

Declared error, finite coordinates, horizon and segment membership remain separate conditions. Exclusion from ranking does not mean unusable for every purpose.
The isolated interval function retains the original instructions; no orbital recipe, SGP4 propagation or image registration runs.
No replacement mask, historical match, qualified clock or real scientific result is selected or confirmed.
The guide cites primary NumPy documentation in UQAM-APA style. Real-data impact remains unknown.
Preserve earlier outputs and sources; the application stays at `0.17.0-alpha.3`.

**Vérification du chapitre 56.** Depuis `112cea4`, 51 tests passent, dont 39 nouveaux. Les trois blocs exacts créent 11 cas et deux fichiers identiques à la première exécution. Les 155 sources originales restent intactes ; aucune entrée astronomique ou recette orbitale exécutée.

**Chapter 56 verification.** At clean commit `112cea4`, 51 tests pass, including 39 new tests. The three exact blocks create 11 cases and two files identical to the first run. All 155 original sources stay intact; no astronomical input or orbital recipe is executed.

## 57. Lire les règles et les journaux dans les deux langues

**Ce que vous allez apprendre.** Retrouver les mêmes consignes, changements et hypothèses en français ou en anglais.
Une traduction change les explications, pas les commandes ou les résultats d’un essai.
Les pages d’entrée possèdent déjà leurs liens de langue. Ce groupe ajoute les règles et les journaux ci-dessous.
Le grand tutoriel et la feuille de route possèdent maintenant leurs miroirs anglais complets. Les bilans datés gardent leur portée historique.

![Schéma explicatif bilingue : choisir une page française ou anglaise conduit aux mêmes commandes et aux mêmes limites](images/schema-choix-langue.svg)

**Lire sans image.** Les liens permettent de choisir une langue et de revenir à la source française.
Les noms de fichiers, paramètres, nombres et réserves scientifiques gardent leur sens.
Le dessin est explicatif, sans observation ou capture.

| Votre besoin | Français | English |
|---|---|---|
| Comprendre les règles de travail | [AGENTS.md](../AGENTS.md) | [AGENTS.en.md](../AGENTS.en.md) |
| Lire les changements datés | [CHANGELOG.md](../CHANGELOG.md) | [CHANGELOG.en.md](../CHANGELOG.en.md) |
| Examiner les hypothèses conservées | [JOURNAL-CANDIDATS.md](../JOURNAL-CANDIDATS.md) | [JOURNAL-CANDIDATS.en.md](../JOURNAL-CANDIDATS.en.md) |
| Écrire une explication accessible | [Guide de rédaction](REDACTION-ACCESSIBLE.md) | [Writing guide](en/REDACTION-ACCESSIBLE.md) |

1. Ouvrir un journal en français, puis choisir son lien anglais.
2. Retrouver le même numéro de version ou le même identifiant de candidature.
3. Comparer les résultats et leurs limites, sans exécuter une ancienne commande.
4. Revenir au français par le lien de langue.

**Résultat attendu.** La langue change ; un résultat inconnu ou une correspondance plausible garde ce statut.
Une **version** nomme une livraison du logiciel. Un **commit** identifie un état enregistré du projet.
Les anciens chapitres et journaux décrivent les essais de leurs versions et commits.
Leur traduction ne signifie pas que tous les anciens parcours ont été rejoués avec la version courante.
Pour refaire un essai historique, garder le code exact et les entrées documentées de cet essai.

Le miroir d’AGENTS aide à lire les règles ; il ne crée aucune autorisation supplémentaire.
Les instructions du mainteneur et la source opérationnelle restent applicables.
Les références de rédaction conservent leurs dates de consultation et les versions scolaires distinguées dans la source.
Aucune nouvelle vérification normative ou compréhension avec des enfants n’est annoncée par la traduction.

Si un lien manque dans une ancienne copie, vérifier son commit et consulter le parcours courant publié.
Conserver cette ancienne copie si elle sert à reproduire un essai.
Les textes des commandes et certaines inscriptions dans les figures peuvent rester français ; leurs explications anglaises accompagnent le parcours.

### English companion: read project rules and journals

Four complete mirrors cover [working rules](../AGENTS.en.md), [dated changes](../CHANGELOG.en.md), [candidate records](../JOURNAL-CANDIDATS.en.md) and [accessible writing](en/REDACTION-ACCESSIBLE.md).
The full tutorial and roadmap now have complete English mirrors. Dated reports retain their historical scope.
The explanatory diagram shows language choices leading to the same commands and limits; it contains no observation or screenshot.

Open a French journal, select its English link, then compare the same version or candidate identifier and its limitations.
Expected result: the language changes while unknown results and plausible matches retain their status.
Versions name software deliveries; commits identify recorded project states. Historical chapters retain their original evidence and code requirements.
Translation does not mean every earlier workflow was rerun on the current application.
Preserve exact code and documented inputs when reproducing an older trial.

The English AGENTS mirror adds no authorisation. Maintainer instructions and the operational source continue to apply.
Writing references retain their consultation dates and distinctions between school-programme versions.
No new standards audit or child comprehension test is claimed.
A missing link may indicate an older checkout. Preserve it when needed for earlier experiments and consult the published current path separately.
Commands and text embedded in some figures may remain French; accompanying explanations are translated.

## 58. Choisir un parcours et lire les exemples dans les deux langues

**Ce que vous allez apprendre.** Choisir le bon guide, changer de langue et comparer une recette avec sa copie expliquée.
Une **recette** est un programme qui enchaîne des étapes. Une **copie de lecture** ajoute des explications aux mêmes instructions.
Il faut un navigateur ou un éditeur pour lire. L’installation est expliquée dans chaque parcours.

![Schéma explicatif bilingue : les pages françaises et anglaises conduisent aux mêmes commandes et aux mêmes limites](images/schema-choix-langue.svg)

**Lire sans image.** Deux chemins de langue mènent aux mêmes étapes et résultats attendus.
Le dessin est explicatif ; il ne montre aucune observation ou capture d’écran.
Les mots changent de langue. Les noms des fichiers et les commandes gardent leur écriture.

| Votre but | Français | English |
|---|---|---|
| Reconstruire l’application et essayer ses modules disponibles avec un ciel fictif | [Parcours débutant](DEMARRER-DE-ZERO.md) | [Beginner pathway](en/DEMARRER-DE-ZERO.md) |
| Refaire l’étude des seize photos publiques et des trois associations plausibles | [Reproduction satellitaire](REPRODUIRE-SATELLITES.md) | [Satellite reproduction](en/REPRODUIRE-SATELLITES.md) |
| Comprendre les instructions et les précautions du code | [Copies expliquées](code-bilingue/README.md) | [Reading copies](en/code-bilingue/README.md) |

1. Choisir une ligne du tableau selon votre but.
2. Ouvrir son guide dans la langue voulue.
3. Lire les outils nécessaires et le résultat attendu avant une commande.
4. Garder le numéro de version et les limites du guide.
5. Utiliser le lien de langue pour comparer une explication difficile.

**Résultat attendu.** Vous retrouvez les mêmes étapes, images et limites dans l’autre langue.
Les anciennes preuves restent datées. Leur traduction ne signifie pas que toutes les commandes historiques ont été rejouées aujourd’hui.
Les inscriptions de certaines figures restent françaises ; leurs descriptions anglaises donnent le même sens.

### Lire une recette sans lancer son calcul

Le tableau des copies contient quatre moteurs et seize exemples expliqués, soit vingt paires.
Huit nouveaux exemples expliquent notamment les pixels, les tableaux de résultats et les contrôles de provenance ou de budget.
Les originaux restent les fichiers utilisés pour les calculs autorisés. Les copies sont destinées à la lecture.

1. Ouvrir [le tableau des correspondances](code-bilingue/README.md).
2. Choisir `check_archive_load_budget.py` dans les nouveaux exemples.
3. Ouvrir son original et sa copie expliquée côte à côte.
4. Lire le commentaire français, puis le commentaire anglais du même contrôle.
5. Chercher la différence entre un budget estimé et la mémoire réellement utilisée.

**Petite vérification.** Un budget estimé prouve-t-il le pic de mémoire de l’ordinateur ? Réponse : non.
Le commentaire explique ce que le contrôle mesure et ce qu’il laisse inconnu.
La même prudence s’applique aux trois associations satellitaires : elles restent plausibles, sans identité confirmée.

Après l’installation, le contrôle suivant compare les fichiers. Il ne lance pas les copies ou les recettes astronomiques.
Depuis le dossier principal du projet :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Résultat attendu.** Les vingt paires passent le contrôle des empreintes et des instructions écrites.
Une **empreinte** est un code calculé à partir des octets du fichier.
La comparaison **AST** lit la structure des instructions Python, après retrait des docstrings explicatives.
Elle protège leur fidélité écrite ; elle ne démontre pas leur validité scientifique.
Si un contrôle échoue, conserver le message et vérifier le commit. Ne pas modifier une empreinte pour masquer l’écart.

Les autres guides, l’interface et les inscriptions des figures continuent dans des tâches séparées.
L’objectif dès 10 ans reste un objectif pédagogique ; aucun essai de compréhension avec des enfants n’est annoncé.

**Vérification du chapitre 58.** Depuis le commit propre `090d04b`, les vingt paires passent en 0,31 s par le bloc exact ci-dessus. Les dépendances préparées sont réutilisées ; ce contrôle ne qualifie pas une installation vierge. Les 157 sources existantes restent intactes. Aucun ancien calcul astronomique ou copie de lecture exécuté.

## 59. Observer une mesure sans changer la recette

**Ce que vous allez apprendre.** Distinguer une coordonnée finie, un signal utilisable et le statut d’un calcul.
Une **valeur finie** n’est ni infinie ni `NaN`. Sa présence ne prouve pas que la mesure est juste.
Un **optimiseur** cherche des paramètres pour un critère numérique. Son statut décrit la fin de cette recherche.

![Schéma conceptuel bilingue : une fonction historique isolée reçoit quatre tableaux inventés ; le diagnostic conserve bruit, valeurs, statuts et limites](images/schema-mesure-ligne.svg)

**Lire sans image.** Les instructions historiques restent intactes.
Trois cas utilisent un vrai calcul numérique sur des tableaux fictifs. Un quatrième impose seulement une réponse d’optimiseur.
Les miniatures sont des dessins explicatifs, sans photo réelle ou capture d’écran.

1. Ouvrir [le guide de robustesse](ROBUSTESSE-MESURE-LIGNE.md) et lire ses mots nouveaux.
2. Retrouver les quatre cas fixés et leur formule avant le calcul.
3. Garder les avertissements et résultats négatifs dans le carnet.
4. Comparer les coordonnées, les signaux et le statut séparément.

Dans PowerShell, depuis la copie du projet avec ses outils préparés, choisir une sortie neuve :

```powershell
.\.venv\Scripts\python.exe examples/diagnose_line_measurement.py --output local/mesure-ligne-tutoriel-01
$LASTEXITCODE
```

**Résultat attendu.** Le code 0 signifie que les quatre cas sont consignés dans `diagnostic.json` et `summary.csv`.
Le guide donne les commandes de lecture et les erreurs possibles. Si le dossier existe, garder l’essai et choisir un nouveau nom.

Dans ce relevé fictif, les quatre résultats ont des extrémités finies.
Les cas nul et `NaN` contiennent pourtant des signaux non finis ; l’écriture historique en JSON strict les refuse.
La restitution du diagnostic les décrit avec `null`, leurs chemins et leur type. `null` ne signifie pas zéro.
Le cas contrôlé renvoie des nombres finis avec `success=False`, mais n’appelle pas Powell.
Il montre une réponse simulée, pas un véritable échec de Powell donnant ces nombres.

**Petite vérification.** Une coordonnée finie suffit-elle pour déclarer la mesure valide ? Réponse : non ; lire aussi les signaux et le statut.
Les dix champs non finis de la mesure sont distincts des onze valeurs non finies de la fiche complète, qui inclut `fun`.
Les chiffres du cas nominal restent fictifs et ne mesurent aucune précision instrumentale.

Ces tableaux sont hors du manifeste des seize FITS publics. Aucun défaut de ces photos ou des trois associations n’est établi.
Les sources et calculs historiques restent conservés ; aucune correction de bruit ou de convergence n’est appliquée.
Le guide distingue le manuel SciPy consulté **1.18.0** de la bibliothèque exécutée **1.18.1**, avec références UQAM-APA.

**Vérification du chapitre 59.** Depuis le commit propre `f09865b`, 44 tests ciblés passent. Les trois blocs du guide et celui de ce chapitre donnent deux paires JSON/CSV identiques au premier essai. Les 157 sources et vingt copies précédentes restent exactes. Dépendances préparées réutilisées ; aucune installation vierge ou observation réelle qualifiée.

## 60. Relire le calcul de quatre traces déjà publiées

**Ce que vous allez apprendre.** Relire le bruit, le statut et les nombres d’une mesure guidée sur des copies locales autorisées.
Ce contrôle utilise les quatre traces déjà sélectionnées. Il ne cherche aucun nouvel objet.
Le [guide complet](CONTROLE-MESURES-PUBLIEES.md) donne les outils, les fichiers attendus et les erreurs possibles.

![Illustration réelle historique de S03-08 : extrait seul, puis ancienne mesure et ancienne prévision ; cette figure n’est pas produite par le nouveau contrôle](images/satellites/S03-08-comparison.png)

**Lire sans image.** La figure déjà publiée montre une trace et une ancienne superposition de calculs.
Elle aide à reconnaître la pose. Elle ne renseigne pas le nouveau statut de l’optimiseur.
Les trois associations restent plausibles ; `S04-01` reste douteuse et non identifiée.

1. Retrouver la sélection fixée : `S03-03`, `S03-08`, `S04-01`, `S04-04`.
2. Garder les points initiaux exacts, même lorsqu’ils dépassent le cadre.
3. Vérifier les outils et les ressources décrits dans le guide.
4. Choisir une sortie neuve sous `local/`.

Depuis PowerShell dans la copie du projet, après ces vérifications :

```powershell
.\.venv\Scripts\python.exe examples/audit_published_line_measurements.py --output local/controle-mesures-tutoriel-01
$LASTEXITCODE
```

**Résultat structurel attendu.** Le programme écrit `audit.json`, `summary.csv` et `resources.json` localement.
Le code 0 signifie que le rapport est écrit ; il ne confirme ni convergence ni identité.
Le guide montre comment lire les identifiants et les limites, sans annoncer de nouveau résultat réel dans la documentation publique.

Une **empreinte** est un code calculé à partir d’un fichier. Les empreintes avant et après lecture servent à contrôler son contenu.
Le programme vérifie les quatre sources avant les pixels et garde une seule image en mémoire à la fois.
Le budget de chargement est une estimation, distincte du pic mémoire réel.
La lecture conserve le décodage natif d’Astropy ; aucune image, heure, étoile ou mesure ancienne n’est corrigée.

Dans une fiche, `all_numeric_finite` porte sur les champs de `historical_result`.
Le statut de l’optimiseur se lit avec son message et les autres signaux.
**Petite vérification.** Une fin favorable identifie-t-elle un satellite ? Réponse : non ; elle décrit seulement le calcul numérique.

Les nouveaux rapports et comptes réels restent privés dans `local/`. Ne pas les copier dans GitHub.
Après un arrêt, conserver soi-même le message dans un journal privé ; aucun journal automatique d’arrêt n’est promis.
Les douze autres poses, les archives privées, l’USB et les services astronomiques restent hors du contrôle.
Ce parcours ne qualifie ni l’horloge, ni l’astrométrie, ni la photométrie.

**Vérification du chapitre 60.** Au commit propre `a8f3569`, les 80 tests fictifs ciblés passent en 4,31 s. Les quatre blocs publiés sont exécutés ; les rapports numériques et CSV concordent avec le premier essai, sans publier leurs valeurs. Les 179 fichiers Python antérieurs, la figure et les sources choisies sont préservés. Dépendances préparées réutilisées ; aucune installation vierge, précision instrumentale ou identité qualifiée.

## 61. Comprendre les règles et lire un atelier fictif

**Ce que vous allez apprendre.** Trouver une règle de données, choisir sa langue, puis lire le programme qui fabrique son exemple.
Un **contrat** décrit ce qu’un outil accepte, produit et refuse. Ce mot ne désigne pas ici un contrat à signer.
Une **pose** est une image prise pendant une exposition. Une **donnée fictive** est inventée pour un exercice.

![Schéma bilingue : conserver le programme original, lire sa copie expliquée, puis comparer ses instructions sans l’exécuter](images/schema-recettes-commentees.svg)

**Lire sans image.** Le premier cadre représente le code conservé. Le deuxième donne ses explications dans les deux langues.
Le dernier cadre représente un contrôle de fidélité. Le dessin est un schéma, sans photo ni capture d’écran.

1. Ouvrir le [choix des guides](LIRE-EN-DEUX-LANGUES.md#6-lire-les-règles-des-données).
2. Choisir « Inventaire » et lire les produits attendus. Un inventaire est une liste de fichiers et de leurs informations.
3. Ouvrir le miroir anglais. Retrouver `time_validated` : une liste de dates ne qualifie pas l’horloge.
4. Ouvrir le [tableau de code expliqué](code-bilingue/README.md) et choisir `make_demo.py`.
5. Lire l’explication de `make_demo`, puis repérer `shutil.copyfile`. Cette instruction fabrique un doublon exact pour l’exercice.
6. Lire `make_workset_demo.py` comme du texte : sa sélection référence trois images fictives. Ne pas lancer la copie expliquée.

**Résultat attendu de cette lecture.** Vous distinguez le contrat de l’outil, l’exemple inventé et une observation réelle.
Les huit ateliers expliqués couvrent inventaire, séances, copies de travail, WCS, astrométrie, recalage, comparaison aux références et dates.
Le **WCS** relie des pixels à des coordonnées célestes. L’**astrométrie** mesure des positions dans le ciel.
Le **recalage** cherche comment superposer des images. Une image fabriquée pour apprendre ne prouve pas une précision sur le ciel.

Depuis le dossier principal après préparation des outils, le contrôle suivant lit les fichiers Python sans importer les copies :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Résultat attendu.** Les 28 paires passent. Une **empreinte** est un code calculé à partir des octets d’un fichier.
L’**AST** représente les instructions reconnues par Python. Le contrôle ignore les docstrings explicatives pour comparer ces instructions.
Il vérifie leur fidélité écrite ; il ne prouve ni résultat scientifique ni possibilité d’exécuter une copie de lecture.
Si le contrôle échoue, garder le message et vérifier le commit utilisé. Ne pas changer les empreintes pour cacher un écart.

**Petite vérification.** Dans l’atelier de dates, `TIMESYS='UTC'` est-il une mesure de précision de l’horloge ? Réponse : non, c’est une déclaration fictive.
La qualification demande une preuve indépendante ; les [règles de temps](CONTRAT-PREUVES-TEMPS.md) détaillent cette distinction.
Les anciens ateliers ne sont pas rejoués pour cette traduction. Les archives, l’USB et les catalogues externes ne sont pas consultés.
L’objectif dès 10 ans guide les explications ; aucun essai de compréhension avec un enfant n’est annoncé.

**Vérification du chapitre 61.** Depuis le commit propre `3980a3d`, le bloc exact ci-dessus rend 28 tests réussis en 0,40 s. Les 181 Python antérieurs et 128 médias sont préservés ; 22 paires de documents et 1249 liens/ancres sont contrôlés. Dépendances préparées réutilisées, sans qualification d’installation vierge. Aucun atelier astronomique ou copie expliquée exécuté.

## 62. Lire un essai de détection et vérifier ses limites

**Ce que vous allez apprendre.** Retrouver un guide dans la bonne langue, distinguer un essai fictif d’une observation et lire les commentaires de son atelier.
Une **injection** est un signal ajouté exprès à une image pour vérifier sa récupération.
Un **témoin** sert de comparaison. Un **faux candidat** est ici une détection qui ne correspond pas au mobile inventé recherché.

![Ancienne figure entièrement fictive : chaque condition retrouve cinq mobiles, mais deux conditions donnent aussi de nombreux faux candidats](images/limites-detecteur-geometrie.png)

**Lire sans image.** Ce graphique du lot 12 décrit l’ancien prototype sur des images fabriquées, sans recalage.
Les cinq conditions non alignées sortent volontairement de son hypothèse d’entrée. Ce n’est pas un nouveau test du Seestar.
Le tableau restitue les deux panneaux ; chaque condition contient cinq séquences :

| Ancienne condition fictive | Mobiles retrouvés | Faux candidats |
|---|---:|---:|
| Images alignées | 5/5 | 0 |
| Dérive 0,05 pixel/s | 5/5 | 0 |
| Dérive 0,15 pixel/s | 5/5 | 200 |
| Rotation 0,5 degré | 5/5 | 0 |
| Rotation 2 degrés | 5/5 | 0 |
| Dérive 0,15 pixel/s et rotation 2 degrés | 5/5 | 194 |

Une **dérive** déplace tout le champ ; une **rotation** le fait tourner.
Retrouver les mobiles n’empêche donc pas de proposer aussi des étoiles comme faux mobiles.
Les zéros de ce tableau ne prouvent aucune tolérance générale aux rotations. Le [guide complet](LIMITES-DETECTEUR.md) donne le protocole et ses réserves.

1. Ouvrir le [choix des méthodes et droits](LIRE-EN-DEUX-LANGUES.md#7-lire-les-essais-et-les-droits).
2. Choisir les limites du détecteur. Lire le périmètre avant les résultats et comparer avec son miroir anglais.
3. Repérer les mots « fictif », « refusé » ou « non validé ». Garder la même réserve dans les deux langues.
4. Ouvrir le [tableau du code expliqué](code-bilingue/README.md), puis `make_moving_demo.py`.
5. Lire la construction du témoin `control` et de l’image manquante `missing`. Ce sont des choix inventés, pas des objets observés.
6. Pour une vraie illustration, lire sa notice de licence avant toute réutilisation. L’autorisation de seize FITS précis ne publie pas toutes les archives.

![Schéma bilingue : conserver l’original et lire sa copie expliquée avant de comparer les instructions](images/schema-recettes-commentees.svg)

**Lire sans image.** Les commentaires aident à comprendre les choix. Un contrôle compare ensuite les instructions, sans lancer la copie expliquée.
Une **docstring** est un texte explicatif placé au début d’un module ou d’une fonction Python.
Les copies de lecture gardent leurs liens vers les originaux. Elles ne remplacent ni les programmes ni leurs consignes.

Après préparation des outils, depuis le dossier principal :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Résultat attendu.** Les 36 paires passent la comparaison des empreintes et de la structure des instructions, après retrait des docstrings explicatives.
Ce contrôle ne rejoue ni les figures historiques ni les recherches astronomiques.
S’il échoue, conserver le message et vérifier le commit. Ne pas remplacer une empreinte pour faire disparaître l’erreur.

**Petite vérification.** Retrouver 5/5 objets suffit-il pour ne proposer aucun faux candidat ? Réponse : non ; lire les deux colonnes.
Les guides et commentaires restent un travail en cours. Aucune compréhension enfant ou qualification instrumentale n’est certifiée par leur traduction.

**Vérification du chapitre 62.** Depuis le commit propre `f9a1af2`, le bloc exact rend 36 tests réussis en 0,50 s. Les 35 paires documentaires, 1697 liens/ancres, 189 Python antérieurs et 128 médias sont contrôlés. Dépendances préparées réutilisées ; aucune installation vierge qualifiée. Les 58 blocs des 27 miroirs sont comparés, sans exécuter leurs recettes ou recalculer la figure historique.

## 63. Lire les synthèses et choisir un modèle de contribution

**Ce que vous allez apprendre.** Trouver les derniers miroirs de synthèse et choisir la langue d’un message préparé pour GitHub.
Un **ticket** est un message de suivi pour décrire un problème ou un objectif.
Une **PR** propose des changements à relire avant leur intégration au projet.
Un **modèle** fournit des rubriques à remplir. Sa présence n’approuve aucun résultat scientifique.

![Schéma bilingue de choix : ouvrir la page française ou anglaise, puis suivre les mêmes règles et commandes](images/schema-choix-langue.svg)

**Lire sans image.** Deux chemins mènent aux mêmes informations. Le lien de langue permet de passer de l’un à l’autre.
Ce schéma existant est un dessin explicatif ; il ne montre pas une capture des formulaires GitHub.

| Besoin | Français | English |
|---|---|---|
| Retrouver une source et son statut | [Sources](SOURCES.md) | [Sources](en/SOURCES.md) |
| Lire le cadrage historique | [Dossier de lancement](DOSSIER-LANCEMENT.md) | [Launch dossier](en/DOSSIER-LANCEMENT.md) |
| Comprendre les critères et essais datés | [Validation pilote](VALIDATION-PILOTE.md) | [Pilot validation](en/VALIDATION-PILOTE.md) |
| Préparer un signalement | [Modèle de problème](../.github/ISSUE_TEMPLATE/bug.md) | [Problem template](../.github/ISSUE_TEMPLATE/bug.en.md) |
| Préparer un objectif | [Modèle de proposition](../.github/ISSUE_TEMPLATE/proposition.md) | [Proposal template](../.github/ISSUE_TEMPLATE/proposition.en.md) |
| Préparer une contribution | [Modèle de PR](../.github/pull_request_template.md) | [PR companion](../.github/pull_request_template.en.md) |

1. Ouvrir le dossier de lancement. Lire sa date avant ses versions et futurs jalons anciens.
2. Ouvrir son miroir anglais. Retrouver le même résultat daté et la même limite.
3. Lire les deux modèles de problème comme des fichiers, sans envoyer de ticket pour cet exercice.
4. Repérer les rubriques « résultat attendu » et « résultat observé ». Ce sont deux informations différentes.
5. Pour une contribution future, ouvrir le compagnon anglais de PR et copier ses rubriques si vous voulez écrire en anglais.
6. Compléter les champs avec un exemple fictif et les vérifications réellement faites. Garder toute inconnue explicite.

**Résultat attendu.** Vous savez où lire les trois synthèses et où préparer les trois types de contribution dans chaque langue.
Les noms anglais des deux modèles de ticket les distinguent dans le choix proposé par GitHub après fusion dans la branche par défaut.
Le modèle de PR français reste le modèle par défaut de ce projet ; le compagnon anglais est un texte à copier manuellement.
Ces règles d’emplacement et de sélection sont décrites par les [documents officiels GitHub](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).
Le [guide officiel des modèles de PR](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) décrit aussi d’autres mécanismes de sélection ; cet exercice ne les met pas en place.

Le contrôle suivant conserve les copies de code expliquées sans les importer. Depuis le dossier principal après préparation des outils :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m pytest tests/test_bilingual_annotations.py -q
```

**Résultat attendu.** Les 36 paires passent. Ce contrôle ne crée aucun ticket et n’exécute aucune recette astronomique.
En cas d’échec, garder le message et vérifier le commit utilisé, sans remplacer les empreintes.
Si le lien de langue manque, vérifier la version de votre copie. Les liens des modèles visent leurs versions fusionnées dans la branche publique `main`.
Les cases de revue ne se cochent qu’après la vérification annoncée. Elles ne certifient ni découverte ni précision de l’instrument.

L’ancienne consigne « sorties hors du dépôt » appartient au cadrage historique. Certaines commandes actuelles, comme `gar register`, exigent une sortie sous `local/` dans la copie du projet, exclue des fichiers suivis par Git. Suivre le [contrat de la commande](CONTRAT-RECALAGE.md) ; ne pas déplacer les archives ou modifier les gardes pour satisfaire une ancienne phrase.

**Petite vérification.** Peut-on écrire « testé » pour une commande seulement traduite ? Réponse : non ; il faut l’avoir exécutée et conservé son résultat.
Ne pas joindre de secret ou d’archive personnelle. Les jeux publics autorisés gardent leur périmètre ; leur licence ne publie pas les autres observations.
Le [suivi du bilinguisme](BILINGUISME.md) sépare chemins traduits, interface, scripts, manuscrit et inscriptions graphiques encore à examiner.

Références de fonctionnement consultées le 2 décembre 2026, sans essai d’envoi de ticket :

- GitHub. (s. d.). *About issue and pull request templates*. Consulté le 2 décembre 2026, à l’adresse du [guide officiel des modèles](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).
- GitHub. (s. d.). *Creating a pull request template for your repository*. Consulté le 2 décembre 2026, à l’adresse du [guide officiel de création](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository).

**Vérification du chapitre 63.** Depuis le commit propre `aabe06b`, le bloc exact rend 36 tests réussis en 0,48 s. Les 13 paires documentaires, 1519 liens/ancres, 197 Python et 128 médias sont contrôlés. Les modèles ont quatre noms de choix distincts, avec champs et cases conservés. Le relevé constate 76 sources Markdown avec chemin miroir ; cela ne certifie pas tout le logiciel bilingue. Dépendances préparées réutilisées ; aucune installation vierge qualifiée, recette astronomique ou interface d’envoi de ticket testée.

## 64. Observer toute une séance avant de mesurer un mobile

**Ce que vous allez apprendre.** Vérifier qu’une séance est complète dans sa liste, choisir huit époques avant les images et conserver les vues difficiles.
Une **époque** est ici une pose choisie dans l’ordre des photos. Une **condensation** est une zone plus brillante dans une forme diffuse ; son centre apparent n’est pas nécessairement un noyau solide résolu.

![Schéma bilingue fictif : 24 poses sont réconciliées, huit indices sont fixés, puis les vues et les refus restent visibles dans une planche et un GIF](images/schema-seance-complete.svg)

**Lire sans image.** Le dessin utilise 24 poses inventées. Les poses 1, 4, 8, 11, 14, 17, 21 et 24 sont choisies à l’avance.
La première définit le repère. Les sept autres reçoivent un contrôle strict de recalage ; un refus garde sa place.
La planche fixe contient les mêmes époques que le GIF. Le schéma ne montre aucune observation privée.

1. Lire le [guide d’observation complet](OBSERVER-SEANCE-COMPLETE.md), avec les outils préparés.
2. Distinguer l’inventaire, les copies et l’étiquette source : l’étiquette est un texte, jamais un accès à un disque d’archive.
3. Fabriquer une séance entièrement fictive dans un dossier neuf.
4. Observer ses huit époques et ouvrir la première vue puis la planche.
5. Lire les refus, les empreintes et les contrôles avant de regarder l’animation.

Depuis PowerShell dans le projet :

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --make-demo local/seance-tutoriel-64
$LASTEXITCODE
```

Puis, sur ces seules images inventées :

```powershell
.\.venv\Scripts\python.exe examples/inspect_natural_session.py --inventory local/seance-tutoriel-64/inventory.json --workset local/seance-tutoriel-64/workset.json --source-root-label Z:/fictional-archive --output local/seance-tutoriel-64-observation
$LASTEXITCODE
```

**Résultat attendu.** Les codes sont 0 pour l’exercice décrit. `observation.json` et `epochs.csv` conservent les états et la provenance.
Les médias sont `first.png`, `contact-sheet.png` et `comparison.gif`. Le GIF utilise huit vues de 600 ms, une cadence artificielle, avec palette commune et contraste fixe.
Le guide explique le code 1 (entrée ou sortie refusée) et le code 2 (bilan partiel). Choisir un nouveau nom si la sortie existe déjà ; conserver l’ancien essai.

La copie du code, ses versions et les entrées sont identifiées par des empreintes. Les réserves de ressources sont vérifiées avant les pixels.
La vue alignée est interpolée seulement pour l’affichage. La future mesure utilisera les pixels natifs et des contrôles distincts.
Une référence identité ne vérifie pas un recalage contre elle-même. Un modèle refusé ne devient pas une mesure de mouvement.

**Petite vérification.** Une animation de huit vues suffit-elle à déclarer un contrôle positif naturel validé ? Réponse : non.
Les champs `motion_measured`, `automatic_search_run` et `natural_positive_validated` restent `false` dans cette étape.
La complétude est relative à l’inventaire fourni, pas à toutes les observations physiquement acquises. Les nouveaux comptes et médias réels restent privés.


**Vérifications du lot S1.** Le plan `7450b90`, son complément `af83be7` et le checkpoint `9f95309` sont publiés. Une copie propre du commit `16cf48c` reproduit les exercices avec les dépendances préparées. Les 184 tests ciblés passent, dont 58 nouveaux cas entièrement fictifs. Les deux commandes du guide et les deux du chapitre 64 rendent le code 0 ; la formule textuelle des indices est vérifiée séparément. Les trois médias des deux exercices sont identiques par empreinte. Les 196 anciens Python restent exacts ; seul le numéro de version change dans l’ancien `__init__.py`. Le schéma est relu après rendu. Un refus Windows sur les temporaires pytest est conservé ; la reprise emploie une fixture privée de création de dossier, sans modifier les tests publics. Ces contrôles internes ne qualifient ni installation Windows vierge, accessibilité complète, lecteur débutant, horloge ou récupération de mobile réel. Le dossier privé conserve l’exécution locale et ses limites. La revue et l’intégration GitHub restent à vérifier avant de clore TS1-07 ; T1 n’est pas terminé.


## 65. Examiner une référence sans mesurer encore son mouvement

**Ce que vous allez apprendre.** Lire une seule pose, reconnaître une ouverture refusée et distinguer repères préparés et modèle vérifié.
Une **ouverture** est un disque de pixels. Un **anneau** est une bande circulaire autour du même centre fourni.
Un pixel **saturé selon la règle** atteint ici 65000 ADU ; une ADU est une valeur numérique de l’image décodée.
Ces nombres ne constituent pas une luminosité calibrée.

![Exemple entièrement fictif : huit étoiles, lettres F et C pour de futurs rôles, cercle d’exclusion et triangle sans modèle ajusté](images/exemple-reference-guidee.png)

**Lire sans image.** Les étoiles et la condensation immobile sont inventées.
Le cercle vient du plan. Trois points F et deux points C préparent des rôles distincts ; rien n’a encore été ajusté.
Les lettres complètent les couleurs. Ce rendu calculé n’est ni capture d’écran, observation ou découverte réelle.

1. Lire le [guide de la référence guidée](EXAMINER-REFERENCE-GUIDEE.md) après préparation des outils.
2. Créer un jeu fictif sous un nom neuf.
3. Vérifier que son code vaut `0`.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --make-demo local/reference-tutoriel-65
$LASTEXITCODE
```

1. Examiner cette copie avec son plan.
2. Lire les états avant d’interpréter les images.

```powershell
.\.venv\Scripts\python.exe examples/assess_guided_reference.py --plan local/reference-tutoriel-65/plan.json --output local/reference-tutoriel-65-diagnostic
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` pour cet exercice. Le rapport conserve les empreintes et les refus.
Les produits sont `reference.json`, `stars.csv`, `apertures.csv`, `reference.png` et `apertures.png`.
La première vue annote les repères ; la seconde montre six ouvertures et l’anneau de fond.
Le guide explique chaque champ, les rayons, les réserves de ressources et les erreurs.

Un diagnostic peut être complet malgré des ouvertures saturées ou trop peu de repères.
Un fond accepté par ses règles peut encore contenir une queue ou un gradient.
Une région hors triangle nécessite une extrapolation future ; le programme garde ce signalement.
Les moteurs et seuils historiques restent inchangés. Ce lot ne calcule ni centre de condensation, mouvement ou identité.
Les nouvelles données réelles et leurs comptes restent privés.

**Petite vérification.** Peut-on annoncer un modèle réussi grâce au seul champ `prepared_for_guided_stellar_fit` ? Réponse : non.
Les points sont préparés ; l’ajustement et les contrôles indépendants restent à faire.

**Vérification logicielle.** Les 129 tests S1/S2A passent ensemble depuis le code propre `4ac1f1e`, dont 71 nouveaux cas fictifs.
Les 198 anciens Python restent exacts ; seul le numéro de version change dans l’ancien `__init__.py`.
L’environnement préparé est réutilisé, sans qualification d’installation Windows vierge, de compréhension enfant ou de contrôle positif naturel.

## 66. Construire le même manuel en quatre formats

**But.** Modifier une explication une seule fois, puis la retrouver dans les quatre éditions du manuel.
Les **sources DITA** sont les textes structurés que les outils lisent avant de fabriquer les documents.
Une **map** est leur liste organisée. Le manuel possède une map française et une map anglaise.
Ce chapitre concerne le manuel des douze commandes ; le tutoriel complet reste un document distinct.

### Préparer puis construire

1. Ouvrir le [guide du manuel](MANUEL-CLI.md#3-préparer-les-outils-de-publication-si-nécessaire).
2. Préparer les outils indiqués et leur configuration locale.
3. Ouvrir PowerShell à la racine de la copie du projet.
4. Si la destination suivante n’existe pas, lancer cette commande.

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
$LASTEXITCODE
```

**Résultat attendu.** Le code `0` signifie que les quatre formats ont été générés dans les deux langues.
Le rapport `publication.json` conserve leur état et les empreintes des fichiers.
Une empreinte permet de vérifier que les octets d’un fichier n’ont pas changé.
Si une étape échoue, le code final est non nul. Garder les résultats partiels et lire les journaux.
Si la sortie existe déjà, choisir un autre nom ; ne pas effacer l’essai précédent.

### Trouver les résultats

| Format | Français, sous la destination | Anglais, sous la destination |
|---|---|---|
| PDF imprimable | `fr/pdf/manual.pdf` | `en/pdf/manual.pdf` |
| HTML hors ligne | `fr/html/index.html` | `en/html/index.html` |
| Pages man pour un lecteur compatible | `fr/man/man1/gar.1` et douze pages de commande | `en/man/man1/gar.1` et douze pages de commande |
| GNU Info pour le terminal | `fr/info/gar.info` | `en/info/gar.info` |

Le fichier `.texi` est un intermédiaire généré pour GNU Info. Ce n’est pas une source LaTeX à maintenir.
DITA-OT produit le PDF avec Apache FOP. Aucun outil LaTeX n’est nécessaire pour ce manuel.
L’article scientifique conserve sa chaîne LaTeX séparée.

![Aperçu réel de la page 5 du manuel français généré, avec le schéma entier et sa description](images/apercu-manuel-dita-fr.png)

**Lire sans image.** Les sujets DITA passent par la validation, puis alimentent PDF, HTML, man et Info.
Chaque produit demande ensuite une vérification de lecture. Le tutoriel Markdown complet reste distinct.
Cette image est un rendu de la vraie page PDF, sans observation astronomique.

### Faire une correction

1. Ouvrir le sujet utile sous `docs/dita/fr/`.
2. Réviser son miroir sous `docs/dita/en/` avec les mêmes faits et commandes.
3. Si une figure change, conserver sa légende, son texte de remplacement et sa description.
4. Reconstruire dans une destination neuve.
5. Ouvrir les deux éditions et vérifier la correction dans chaque format.

Ne pas modifier les produits générés à la main. Le guide explique les prérequis, les styles et les erreurs possibles.
Les règles de rédaction restent celles du projet : langage clair, étapes courtes, termes définis et images décrites.

### Comprendre ce qui a été vérifié

La livraison utilise 56 XML validés séparément pour leur syntaxe puis contre les XSD officiels DITA 1.3.
Les 41 tests du générateur passent ; un scénario distinct a réellement exécuté les douze commandes sur des ateliers fictifs.
Les deux PDF comportent 33 pages, une table des matières, 28 signets et des polices intégrées.
Les pages ont été rendues pour inspection ; les commandes et les accents ont aussi été contrôlés.
HTML a été ouvert hors ligne sur un écran simulé de 390 pixels de largeur, avec navigation au clavier.
Les 26 pages man ont été rendues ; 14 gardent des avertissements d’ajustement de ligne pour des liens longs.
GNU Info a permis de suivre un menu puis un renvoi interne dans chaque langue.

Les destinations des liens PDF ont été vérifiées dans leur structure.
Le clic dans le PDF reste à contrôler : l’outil d’interaction avec le lecteur était indisponible.
Les en-têtes PDF peuvent nommer le sujet suivant lorsqu’une page poursuit le sujet précédent ; lire aussi les titres du contenu.
La [matrice détaillée](manual-cli/VERIFICATION.md) sépare les contrôles réalisés et ceux qui restent ouverts.
Aucun essai avec un enfant, audit WCAG complet, revue ISO formelle ou conformité PDF/UA n’est annoncé.

## 67. Mesurer un profil fictif et vérifier ses étoiles

**But.** Suivre une forme lumineuse inventée dans huit poses, avec trois étoiles pour l’ajustement et deux pour son contrôle.
Un **profil** est une forme mathématique décrivant la lumière.
Son centre n’est pas automatiquement le noyau physique d’une comète.
Le [guide complet du profil guidé](MESURER-PROFIL-GUIDE.md) explique les mots, les critères et les erreurs.

### Préparer les outils

Préparer l’environnement selon le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine du projet.
Les noms suivants doivent être neufs sous `local/` ; conserver les essais précédents.
Si le guide a déjà été réalisé, garder ses sorties et choisir de nouveaux noms cohérents pour un nouvel essai.
Les [réserves de disque et de mémoire](MESURER-PROFIL-GUIDE.md#2-préparer-les-outils-et-les-sorties) restent obligatoires.

### Exécuter les quatre étapes

1. Fabriquer huit poses entièrement fictives.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-demo local/profil-guide-demo
$LASTEXITCODE
```

**Résultat attendu.** Code `0`, huit FITS inventés et leurs plans.
Les réponses restent séparées dans `truth.json` ; la mesure ne les lit pas.

2. Préparer les catalogues et les vues.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --prepare local/profil-guide-demo/prepare-plan.json --output local/profil-guide-preparation
$LASTEXITCODE
```

**Résultat observé dans l’exercice.** Code `0`, `preparation.json`, `points.csv` et huit vues.
Les indices `D0`, `D1` et suivants sont des rangs de catalogue, pas des identités d’étoiles.
Un même rang peut désigner des étoiles différentes selon la pose.

3. Sceller les choix fictifs avant l’ajustement.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --make-measurement-plan local/profil-guide-preparation/preparation.json --guidance local/profil-guide-demo/demo-guidance.json --output local/profil-guide-plan.json
$LASTEXITCODE
```

**Résultat observé.** Code `0` et nouveau plan `local/profil-guide-plan.json`.
Chaque époque possède trois étoiles `F`, deux étoiles `C` distinctes et une région guidée.
L’aide n’utilise ni réponse de centre ni résidu d’ajustement pour choisir ces indices.
Elle est réservée aux données fictives et refuse les observations réelles.

4. Mesurer les profils avec le plan scellé.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_profile.py --measure local/profil-guide-plan.json --output local/profil-guide-mesure
$LASTEXITCODE
```

**Résultat observé.** Code `0`, rapport `measurement.json` et CSV des profils, étoiles et déplacements.
Dans cet exercice précis, huit profils et huit contrôles stellaires sont admis.
Le code `0` signale un traitement achevé ; il ne prouve pas un mouvement physique.

### Lire le bilan avant l’animation

5. Afficher les états du rapport.

```powershell
$bilan = Get-Content .\local\profil-guide-mesure\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, measurement_complete, all_inputs_unchanged, all_generated_products_invalidated, relative_profile_displacement_available, physical_nucleus_measured, motion_validated, natural_positive_validated
$bilan.summary.trend | Select-Object epochs, span_declared_seconds, slope_pixels_per_declared_second, conditional_ols_standard_error_pixels_per_declared_second
```

**Résultat attendu.** `status` vaut `complete` ; les entrées sont inchangées et aucun produit n’est invalidé.
La tendance utilise huit époques sur 420 secondes déclarées.
`motion_validated`, `physical_nucleus_measured` et `natural_positive_validated` restent `false`.

![Graphique calculé depuis les images entièrement fictives : huit centres E0 à E7 montent vers la droite dans le repère stellaire](images/profil-guide-exemple-deplacement.png)

**Lire sans image.** Le dernier déplacement relatif vaut environ `(+3,973, −2,027)` pixels natifs.
`x` augmente vers la droite ; `y` augmente vers le bas, donc sa variation négative indique le haut.
Cette image est un rendu du parcours fictif réellement exécuté, pas une capture d’écran ou une découverte astronomique.
Les pentes et leurs erreurs formelles sont détaillées dans le guide ; le budget d’erreur physique reste incomplet.

Si `all_generated_products_invalidated` vaut `true`, garder tous les CSV, PNG et GIF comme preuves, sans interprétation admise.
Le JSON désactive alors les déplacements et la tendance ; les anciens fichiers écrits ne deviennent pas fiables.
Même avec un flag d’invalidation `false`, lire les refus de profil et de contrôle.
Un code `2` sans nouveau rapport peut aussi indiquer une erreur de syntaxe ; lire le message `usage:`.

### Comprendre le code ajouté

| Fichier | Rôle à retrouver dans le code |
|---|---|
| [guided_profile_math.py](../examples/guided_profile_math.py) | Moyenner les blocs, masquer la saturation, ajuster les profils et comparer les positions |
| [measure_guided_profile.py](../examples/measure_guided_profile.py) | Vérifier plans, copies, ressources et empreintes ; préparer les choix et écrire les produits |
| [validate_guided_profile.py](../examples/validate_guided_profile.py) | Construire des cas fictifs distincts et comparer ensuite les estimations aux réponses |

La moyenne de 2×2 pixels ne fabrique pas une image en couleurs.
Le calcul principal et six comparaisons restent présents ; le programme ne garde pas seulement le résultat favorable.
Les étoiles `C` ne servent pas à réajuster le modèle construit avec les étoiles `F`.
Les cinq mêmes étoiles doivent être retrouvées ; cinq points quelconques ne suffisent pas.
Si une correspondance manque, conserver le refus et arrêter ce parcours sans remplacer cette étoile.
Un plan incomplet peut être refusé avant les pixels, sans qu’aucun ajustement de profil ait été tenté.
Les moteurs et seuils historiques restent intacts.

**Petite vérification.** Une tendance disponible suffit-elle à prouver le déplacement d’un noyau physique ? Réponse : non.
La forme lumineuse peut changer et les erreurs communes ne sont pas toutes prises en compte.
Le parcours a été exécuté depuis l’export propre `dc478a0`, avec dépendances préparées réutilisées, le 13 décembre 2026.
Cela ne constitue ni installation Windows vierge, essai enfant, audit WCAG complet ou contrôle positif naturel validé.

## 68. Décrire un repère sans inventer son centre

**But.** Examiner les nombres autour de positions choisies, même si une position manque ou touche un bord.
Le [guide des repères](EXAMINER-REPERES-GUIDES.md) explique les termes, supports, effectifs et erreurs.
Ce chapitre décrit un atelier entièrement fictif, sans observation Seestar ou accès USB.
Préparer les outils avec le [parcours débutant](DEMARRER-DE-ZERO.md).

Imagine un carré de papier quadrillé qui dépasse une table.
Les cases hors table ne deviennent pas des cases contenant zéro.
Le diagnostic garde les cases attendues, les cases présentes et les raisons d’absence séparées.
Il ne recherche pas de nouvelle étoile, ne mesure aucun centre et ne calcule aucun déplacement.

### Construire l’atelier et décrire ses choix

Ouvrir PowerShell dans le dossier du projet.
Si les dossiers de sortie existent, conserver cet essai et choisir des noms neufs dans les commandes.

1. Créer les huit poses fictives et leur plan.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-guides-demo
$LASTEXITCODE
```

**À vérifier.** Le dossier contient `inputs/`, `preparation/` et `plan.json`.
La préparation fictive utilise le détecteur historique ; le diagnostic suivant réutilise seulement son catalogue.
`inputs/truth.json` contient des réponses de mouvement ; le diagnostic ne les lit pas.

2. Décrire les positions fournies sans les modifier.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-guides-demo/plan.json --output local/reperes-guides-diagnostic
$LASTEXITCODE
```

**À vérifier.** La sortie contient `diagnostic.json`, `spots.csv`, huit vues et une planche d’ensemble.
Chaque pose garde sept libellés : `F1`, `F2`, `F3`, `C1`, `C2`, `R1` et `R2`.
À l’époque `3`, `C1` est volontairement non fourni ; le programme n’a pas mesuré une absence d’étoile.
`R1` décrit un bord ; `R2` décrit une condensation saturée fictive, sans identité stellaire.

3. Afficher les états avant de regarder les images.

```powershell
$bilan = Get-Content .\local\reperes-guides-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

### Comprendre ce que les nombres autorisent

**Bilan réellement obtenu.** Les deux commandes terminent avec le code `0` ; `status` vaut `complete` et `diagnostic_complete` vaut `true`.
Sur 56 emplacements, 55 positions sont décrites, 1 choix n’est pas fourni et 0 choix restent indisponibles.
Les données et sources contrôlées restent inchangées ; `all_generated_products_invalidated` vaut `false`.
Les indicateurs de centre, ajustement, recalage et mouvement restent `false`.

![Rendu de la quatrième pose fictive : C1 non fourni, R1 au bord avec cases hors image, R2 saturé ; aucun ajustement](images/reperes-guides-exemple-epoque-3.png)

**Lire sans image.** `C1` garde une place explicative, sans nouvelle coordonnée inventée.
Pour `R1`, 930 cases sont présentes et 1471 sont hors image, sur 2401 cases attendues.
Dans le disque central de `R2`, 123 pixels atteignent au moins 65000 ADU.
Le rendu agrandit les pixels ; le magenta indique les cases hors image.
Chaque vignette règle son contraste séparément : le blanc ne signifie pas automatiquement saturation.
Cette figure provient du parcours fictif réellement exécuté ; ce n’est pas une capture d’écran.

Une vignette couvre 49×49 pixels natifs autour de l’entier le plus proche du choix fourni.
Le disque central possède un rayon de 8 pixels ; l’anneau du fond va de 16 à 24 pixels inclus.
Le seuil de saturation reste 65000 ADU, sans suppression de ces valeurs dans les statistiques centrales finies.
Le fond utilise les valeurs finies non saturées ; sa MAD reste brute, sans facteur `1.4826`.
La MAD est la médiane des distances absolues des valeurs à leur médiane.
Le contraste central moins fond n’est ni flux calibré ni rapport signal sur bruit.
Les quatre parités natives du motif Bayer restent séparées, sans fabrication d’une image en couleurs.

Une valeur `null` reste indisponible ; lire les effectifs et la raison, sans la remplacer par zéro.
Une petite distance au catalogue conservé ne prouve ni identité ni correspondance entre deux poses.
Le code `0` signifie un diagnostic descriptif achevé, même avec une position non fournie.
Un code `2` accompagné d’un rapport partiel peut signaler une erreur de lecture, ressource, écriture ou intégrité.
Sans nouveau rapport, il peut aussi signaler une erreur de syntaxe ; lire `usage:`.
Si `all_generated_products_invalidated` vaut `true`, conserver tous les CSV et médias comme preuves invalidées.
Même avec `false`, aucun centre, recalage ou mouvement n’est validé.

**Petite vérification.** Un choix non fourni empêche-t-il toujours de terminer ce diagnostic ? Réponse : non.
Le programme peut décrire cette absence de choix sans prétendre retrouver une étoile.
Cela ne franchit pas la porte S2B, qui exige les cinq mêmes correspondances stellaires avant tout ajustement.
Un nouvel estimateur demande un prochain plan ; moteurs et seuils historiques restent intacts.
Le parcours vient d’un export propre `32a3edf`, avec dépendances préparées réutilisées, le 13 décembre 2026.
Aucune installation Windows vierge, qualification scientifique, expérience enfant ou conformité WCAG globale n’est établie par cet exercice.

## 69. Ajouter un repère dans une copie du plan

**But.** Garder un ancien plan intact et décrire une piste supplémentaire dans un nouveau plan fictif.
Le [guide des repères communs](PREPARER-REPERES-COMMUNS.md) explique chaque partie du bloc PowerShell et les termes nouveaux.
Ce parcours ne modifie aucune commande Python ; l’application reste à `0.17.0-alpha.7`.

Imagine une liste de sept endroits à regarder sur huit cartes.
Nous conservons cette liste, puis ajoutons `U3` à une copie pour garder la trace des choix précédents.
Le nouveau nom ne confirme pas une identité stellaire et ne répare aucune ancienne correspondance.

### Refaire la copie et le diagnostic

Ouvrir PowerShell dans le dossier du projet, avec les outils du [parcours débutant](DEMARRER-DE-ZERO.md).
Garder la même session pour les quatre étapes et choisir des destinations inexistantes.

1. Créer un nouvel atelier fictif.

```powershell
$ErrorActionPreference = 'Stop'
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-communs-demo
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Preparation failed. / Preparation refusee.' }
```

**À vérifier.** `local/reperes-communs-demo` contient `inputs/`, `preparation/` et `plan.json`.
Toutes les images sont inventées ; aucun FITS réel ou accès USB n’est nécessaire.

2. Copier le plan en ajoutant seulement `U3`.

```powershell
$sourcePlan = '.\local\reperes-communs-demo\plan.json'
$nouveauPlan = Join-Path (Get-Location).Path 'local/reperes-communs-plan.json'
if (Test-Path -LiteralPath $nouveauPlan) { throw 'Plan exists. / Plan existant.' }
$empreinteInitiale = (Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash
$plan = Get-Content -LiteralPath $sourcePlan -Raw -Encoding UTF8 | ConvertFrom-Json
if ($plan.input_kind -ne 'synthetic') { throw 'Synthetic input required. / Donnees fictives requises.' }
if (@($plan.labels).Count -ne 7 -or @($plan.epochs).Count -ne 8 -or @($plan.labels) -contains 'U3') {
    throw 'Unexpected plan. / Plan inattendu.'
}
$plan.labels = @($plan.labels) + @('U3')
foreach ($epoque in $plan.epochs) {
    $ajout = [PSCustomObject]@{
        label = 'U3'
        position = [PSCustomObject]@{ x = 255; y = 50 }
        reason = 'Approximate synthetic guide chosen before diagnostics; not a fitted centre.'
    }
    $epoque.choices = @($epoque.choices) + @($ajout)
}
$texte = $plan | ConvertTo-Json -Depth 100
$utf8 = New-Object System.Text.UTF8Encoding($false)
$octets = $utf8.GetBytes($texte + [Environment]::NewLine)
$flux = [IO.File]::Open($nouveauPlan, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
try { $flux.Write($octets, 0, $octets.Length) } finally { $flux.Dispose() }
if ((Get-FileHash -LiteralPath $sourcePlan -Algorithm SHA256).Hash -ne $empreinteInitiale) {
    throw 'Original plan changed. / Ancien plan modifie.'
}
Get-FileHash -LiteralPath $sourcePlan, $nouveauPlan -Algorithm SHA256
```

**À vérifier.** Deux empreintes s’affichent ; le nouveau fichier est `local/reperes-communs-plan.json`.
Les sept choix précédents et l’ancien plan restent conservés.
`U3` possède le choix approximatif fixe `(255, 50)` aux huit époques, sans lecture de `truth.json`.
Le générateur dessine une étoile près de `(256, 50)` ; ce choix ne mesure pas son centre.
À l’époque `3`, `C1` reste volontairement non fourni.
`CreateNew` refuse l’écrasement et l’écriture utilise UTF-8 sans marque BOM initiale.
Si le bloc refuse une destination existante, conserver le fichier et choisir un nom neuf.

3. Décrire les choix avec le diagnostic S2C inchangé.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-communs-plan.json --output local/reperes-communs-diagnostic
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Diagnostic failed. / Diagnostic refuse.' }
```

**À vérifier.** La sortie contient `diagnostic.json`, `spots.csv`, huit vues et une planche d’ensemble.
Les supports restent 49×49 pixels, disque de rayon 8, anneau de 16 à 24 inclus et saturation à 65000 ADU.

4. Afficher les états du traitement.

```powershell
$bilan = Get-Content .\local\reperes-communs-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

### Lire le résultat sans confondre choix et mesure

**Résultat observé.** Le parcours termine avec le code `0` et `diagnostic_complete` vaut `true`.
Sur 64 emplacements, 63 positions sont décrites, 1 choix reste non fourni et 0 choix sont indisponibles.
Les entrées et sources restent inchangées ; aucun produit n’est invalidé.
Les indicateurs de centre, profil, recalage et mouvement restent `false`.

![Planche fictive avec huit libellés : U3 s’ajoute aux sept anciens choix ; C1 reste non fourni à l’époque 3](images/reperes-communs-exemple-epoque-3.png)

**Lire sans image.** `U3` occupe une nouvelle vignette après `R2` ; les sept emplacements précédents restent présents.
Dans les huit poses, sa fenêtre possède 2401 cases présentes sur 2401 attendues.
Son disque central conserve 197 valeurs finies et 0 pixel signalé saturé.
Le contraste médian central moins fond varie de 61 à 69 ADU, sans devenir un rapport signal sur bruit.
Une petite distance au catalogue conservé ne confirme ni centre ni identité.
Cette figure est un rendu fictif réellement exécuté, pas une capture d’écran.
Le blanc dépend du contraste de chaque vignette ; lire les comptes pour connaître la saturation.

Le bloc de copie rejoué sur la même destination refuse l’écriture avec un code `1` dans l’essai séparé.
Les deux plans gardent alors leurs empreintes ; aucun choix n’est écrasé.
Le parcours vient de sources propres `c7595f9`, avec dépendances préparées réutilisées, le 13 décembre 2026.
Le parcours canonique est vérifié sous PowerShell 7.6.9.
Windows PowerShell 5.1.22621.6133 réussit aussi après préparation du chemin de modules dans son seul processus, sans changement système.
Sa première tentative ne trouvait pas `Get-FileHash` ; si cet outil manque, utiliser le parcours PowerShell 7 vérifié.
Seul le chemin de l’interpréteur Python a été adapté à cet environnement préparé.
Il ne s’agit pas d’une installation Windows vierge ni d’un essai enfant ou audit WCAG complet.

**Petite vérification.** Un diagnostic complet de `U3` autorise-t-il déjà un ajustement sur cinq étoiles communes ? Réponse : non.
Les rôles, identités et règles d’un futur estimateur demandent un plan distinct.
Si une empreinte change, conserver les produits comme preuves invalidées sans interprétation admise.
Les moteurs, seuils et plans historiques restent intacts.

## 70. Vérifier la lumière calculée sur la surface d’un pixel

**But.** Comparer un modèle de lumière intégré au pixel avec une méthode numérique indépendante.
Le [guide de qualification PRF](QUALIFIER-PRF.md) définit les termes, les cas, les critères et les limites.
Cet exercice utilise seulement des tableaux fictifs ouverts, sans FITS, observation Seestar ou accès USB.

### Comprendre avant de lancer

Imagine de la pluie qui tombe sur un quadrillage.
Une case reçoit la pluie sur toute sa surface ; une lecture au milieu décrit une autre quantité.
La PRF décrit ici la lumière intégrée sur toute la surface d’un pixel.
Le modèle gaussien ressemble à une tache ronde ou ovale dont l’intensité diminue vers l’extérieur.
Son flux total vaut `1` dans cet exercice, sans unité physique calibrée.

La covariance décrit l’étalement et l’inclinaison de cette forme mathématique.
Elle ne représente pas l’incertitude d’une position mesurée.
Le programme reçoit un centre fixé ; aucun ajustement ne cherche le centre d’une étoile.
Il utilise la primitive officielle `GaussianPRF` de Photutils `3.1.1`.

La référence indépendante additionne directement les contributions avec une quadrature Gauss–Legendre `32×32`, puis `64×64`, dans chaque pixel.
Une quadrature approche une intégrale avec des points et des poids choisis.
Les deux précisions de la référence doivent d’abord converger avant que la comparaison puisse réussir.
Cette indépendance concerne le calcul ; la revue reste interne au projet.

### Refaire la qualification ouverte

Préparer les outils avec le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet et choisir une sortie inexistante.
Conserver les réserves de ressources expliquées dans le guide.

1. Exécuter la recette sur les tableaux fictifs.

```powershell
.\.venv\Scripts\python.exe examples/qualify_pixel_integrated_prf.py --output local/prf-qualification
$LASTEXITCODE
```

**À vérifier.** La sortie contient `qualification.json`, `cases.csv`, `derivatives.csv`, `benchmark.csv` et `qualification.png`.
Les tableaux conservent 32 cas, 320 comparaisons de dérivées et trois répétitions chronométrées.
Ce banc contient 32 cas publics, connus pendant le développement.
Il ne s’agit pas d’un banc réservé, aveugle ou de récupération d’un mobile.
Huit formes sont croisées avec quatre phases, c’est-à-dire quatre positions fractionnaires dans le quadrillage.
La comparaison utilise une grille 15×15 ; somme et positivité sont contrôlées séparément sur 81×81.
Une somme limitée à une fenêtre finie n’est pas automatiquement le flux total du modèle entier.

2. Afficher les états du rapport.

```powershell
$bilan = Get-Content .\local\prf-qualification\qualification.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, execution_complete, numerical_passed, timing_passed, qualification_passed, all_sources_unchanged, all_generated_products_invalidated, fits_files_opened, stellar_fit_run, measured_centroid_available, physical_model_validated, reserved_benchmark, exit_code
$bilan.benchmark | Select-Object evaluation_count, durations_seconds, total_duration_seconds, masked_grid_max_abs_error, fitted_centres
```

`execution_complete` indique un traitement terminé ; `qualification_passed` exige aussi critères, temps et intégrité satisfaits.
Le code `2` peut conserver un critère échoué ou un résultat partiel ; lire chaque contrôle séparément.
Sans rapport nouveau, ce code peut aussi signaler une erreur de syntaxe ; lire `usage:`.

### Regarder le résultat réellement obtenu

Les 32 cas et 320 comparaisons de dérivées satisfont les critères ; le lancement termine avec le code `0`.
Les contrôles d’exécution, numérique, durée, qualification et intégrité des sources valent `true`.
Aucun produit n’est invalidé ; le nombre de FITS ouverts et de centres ajustés vaut `0`.
Les indicateurs de modèle physique validé et de banc réservé restent `false`.

![Graphique calculé sur 32 cas ouverts entièrement fictifs : les cercles admis restent sous la ligne de limite 5e-10](images/prf-qualification-ouverte.png)

**Lire sans image.** L’erreur maximale des valeurs intégrées vaut environ `5.551e-16`, sous le critère `5e-10`.
Un cercle indique tous les critères du cas admis ; une croix indiquerait un refus.
L’axe vertical compare des puissances de dix, de `1e-16` à `1e-6`.
Les erreurs inférieures sont regroupées en bas ; lire le JSON et les CSV pour les nombres exacts.
La forme et le texte portent le statut, avec la couleur en complément.
La figure provient du parcours fictif exécuté, sans modification ; ce n’est pas une capture d’écran.

### Lire une erreur numérique et une durée

Une erreur absolue est la distance entre deux valeurs calculées.
Les limites restent `5e-11` pour la convergence de référence, `5e-10` pour les valeurs intégrées et `5e-7` pour les dérivées.
Une dérivée décrit la variation d’un résultat après un petit changement de paramètre.
Les deux pas `1e-4` et `5e-5` concernent les positions, les logarithmes des largeurs et `rho`.
La variation logarithmique change les largeurs par multiplication ; les dérivées de position sont par pixel natif.
Une réussite exige de garder aussi les contrôles de somme, positivité et coordonnées masquées.

Le chronométrage parcourt 40 positions, neuf masques, deux modes d’évaluation et trois répétitions.
Cela donne `40×9×2×3 = 2160` évaluations, avec un budget fixé à 120 secondes.
Ces évaluations ne sont ni 40 ajustements convergés ni une analyse d’archives.
Le dépassement du temps reste un résultat distinct des erreurs numériques.
Une source modifiée pendant le calcul invalide les produits ; conserver les preuves et les refus.

Dans cet essai, les 2160 évaluations prennent environ `1.176` seconde, avec 720 évaluations par répétition.
Le lanceur complet prend `11.917` secondes, avec une initialisation du module de `0.986` seconde mesurée séparément.
Ces durées sont arrondies et dépendent de la machine ; elles ne prédisent pas le temps d’un ajustement futur.
Le parcours vient de l’export propre `908b0be`, après 72 tests réussis, le 13 décembre 2026.
Un premier lancement technique local a précédé cet export ; aucun critère n’a changé et les preuves sont conservées.
Les dépendances préparées ont été réutilisées ; aucune installation Windows vierge, expérience enfant ou conformité WCAG globale n’est établie.

**Petite vérification.** Une primitive numériquement précise suffit-elle à mesurer un centre dans une vraie photo ? Réponse : non.
Il faut un futur estimateur, un modèle de bruit, des rôles fixés et un contrat séparé avant de tels essais.
Moteurs, seuils et résultats historiques restent intacts.

## 71. Mesurer cinq étoiles guidées et garder deux contrôles

**But.** Ajuster cinq profils stellaires, puis vérifier un recalage sans utiliser les contrôles pour le corriger.
Le [guide des étoiles PRF](MESURER-ETOILES-PRF.md) explique les termes, modèles, variantes, refus et limites.
Ce parcours public utilise seulement des images fictives ; aucun FITS réel ou accès USB n’est nécessaire.

**État final : qualification réservée refusée.** Le total atteint `118/120` récupérations et `14/21` recalages requis.
Aucune image réelle ne sera mesurée avec ce profil ; les résultats ouverts suivants ne lèvent pas ce blocage.

### Comprendre les cinq points avant de calculer

Imagine deux feuilles transparentes avec cinq points correspondants.
Trois points servent à placer la seconde feuille ; deux autres vérifient ensuite cette position.
Les contrôles ne déplacent pas la feuille pour améliorer leur propre résultat.
La première feuille sert de référence ; sa comparaison avec elle-même donne une identité par définition.
Ses résidus nuls ne sont donc pas des contrôles indépendants réussis.

Un guide est une position approximative fixée avant le calcul.
La PRF intègre la lumière sur la surface du pixel ; le modèle cherche maintenant un centre autour du guide.
Il distingue les quatre parités Bayer, sans fabriquer une image en couleurs.
Chaque parité possède une réponse et un fond ; le modèle principal ajoute deux pentes communes.
Ces réponses ne constituent pas une calibration photométrique.

Le proxy de fond est `max(1 ADU, 1.4826×MAD)` par parité, calculé une seule fois.
La MAD est la médiane des distances absolues des valeurs à leur médiane.
Les poids restent fixes pour les neuf variantes du même profil.
Le rapport `RSS pondéré / degrés de liberté ≤ 5` est un garde propre au nouveau profil.
RSS désigne la somme des carrés des résidus pondérés ; ce garde n’est pas un χ² calibré.

### Refaire l’exercice fictif

Préparer les outils avec le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet et choisir des destinations inexistantes.
Conserver les gardes de ressources et les essais précédents.

1. Créer les images et guides fictifs.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --make-demo local/etoiles-prf-demo
$LASTEXITCODE
```

**À vérifier.** L’atelier contient `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` et `plan.json`.
Le fichier de réponses ne sert pas à choisir leurs positions.
Les rôles fictifs sont `F={F1,F2,F3}` et `C={C1,C2}` ; tous ces guides sont fournis aux huit époques.
Ce nouvel atelier conserve les anciens plans sans les modifier.

2. Mesurer les profils du plan fourni.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars.py --plan local/etoiles-prf-demo/plan.json --output local/etoiles-prf-mesures
$LASTEXITCODE
```

**À vérifier.** La sortie contient `measurement.json`, `stars.csv`, `registrations.csv`, huit vues et `registration.png`.
Les fichiers `progress-00.json` à `progress-07.json` conservent la progression ; le bilan final contrôle ensuite l’intégrité.
Leurs états `interpretation_authorized=false` ne constituent pas encore des résultats admis.
Une exécution complète peut conserver des profils refusés ; leurs états doivent rester visibles.

3. Afficher les comptes séparés du bilan.

```powershell
$bilan = Get-Content .\local\etoiles-prf-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
```

Le code `0` signifie une exécution complète, même avec des profils refusés ; il ne garantit pas 40 centres admis.
La référence comparée à elle-même reste séparée des contrôles des autres époques.
Si `all_generated_products_invalidated` vaut `true`, conserver aussi CSV, images et fichiers de progression comme preuves invalidées.
Un code `2` sans nouveau rapport peut signaler une erreur de syntaxe ; lire `usage:`.

### Lire le résultat de cet exercice ouvert

L’export propre `a78c181` termine les deux commandes avec deux codes `0`, le 13 décembre 2026.
Le rapport admet 40 profils sur 40 et leurs 360 variantes, puis sept recalages hors référence.
L’identité `E0` est admise séparément ; ses résidus nuls ne sont pas des contrôles indépendants.
Les données et sources restent intactes ; aucun produit n’est invalidé.
`qualification_admitted` vaut `false` pour ce plan ouvert ; il ne présente pas de reçu réservé.
Les indicateurs de comète, mouvement, identité, horloge et astrométrie restent `false`.

![Cinq étoiles entièrement fictives à E0 : guides en croix et centres conditionnels admis en cercle pour F1, F2, F3, C1 et C2](images/etoiles-prf-exemple-epoque-0.png)

**Lire sans image.** Les cinq vignettes portent chacune un cercle d’admission autour du centre conditionnel et une croix de guide.
Un centre refusé serait marqué par une autre croix ; le texte complète les formes et couleurs.
Les pixels sont agrandis par voisin proche ; chaque vignette règle son contraste séparément.
Le blanc ne démontre pas automatiquement une saturation.
Cette image est un rendu du parcours fictif exécuté, sans modification ; ce n’est pas une capture d’écran.

### Lire les neuf variantes et leurs incertitudes

La vignette couvre 49×49 pixels ; le masque exclut les valeurs non finies et celles atteignant 65000 ADU.
L’anneau de fond va de 16 à 24 pixels et exige au moins 100 valeurs utilisables par parité.
Le départ unique est le guide, avec largeur 2 et `rho = 0`.
Les décalages restent dans ±6 pixels, les largeurs de 0.5 à 4 et `rho` de -0.8 à +0.8.

Le primaire utilise un rayon 12.
Les sensibilités gardent rayons 10 et 14, masque dilaté, fonds constants, puis les quatre parités séparées.
Les modèles complets possèdent respectivement 15 paramètres, 13 avec fonds constants et 6 par parité séparée.
Les variantes de parité fixent la forme primaire ; elles ne constituent pas quatre validations indépendantes.
Si le primaire est refusé, les huit autres états sont `not_run_primary_refused`.
Toutes les variantes lancées doivent réussir et rester au plus à 0.5 pixel du centre primaire.

La covariance utilise le Jacobien complet, qui décrit les variations des résidus avec chaque paramètre.
Elle garde le centre et les paramètres de fond dans le même calcul d’incertitude.
La plus grande dispersion de centre doit rester au plus 0.5 pixel.
Cette incertitude reste conditionnelle au modèle et aux poids ; elle ne couvre pas automatiquement les défauts physiques.
Un centre admis peut donc encore être biaisé dans une vraie image.

### Séparer la comparaison stellaire de la recherche de mobile

Les cinq profils courants et les cinq profils de référence doivent être admis.
Le recalage utilise seulement trois étoiles ; les deux contrôles restent à part.
La hauteur du triangle doit atteindre 20 pixels ; RMS et chaque résidu de contrôle restent au plus à 1.5 pixel.
Le RMS est la moyenne quadratique des distances ; le guide explique les limites d’extrapolation.
La covariance individuelle d’un centre ne fournit pas ici une covariance complète du recalage.

![Graphique des deux contrôles de huit poses fictives : E0 en carrés d’identité et E1 à E7 en cercles admis](images/etoiles-prf-exemple-controles.png)

**Lire sans image.** Les sept comparaisons hors référence restent sous la limite de `1.5` pixel.
Le résidu maximal vaut environ `0.004238` pixel ; le RMS maximal des trois étoiles vaut `0.001543` pixel.
Le graphique plafonne les résidus au-delà de 4 pixels ; le JSON conserve les valeurs exactes.
Les carrés `E0` désignent l’identité par définition, les cercles une admission et les croix un refus.
Les deux contrôles sont extérieurs au triangle dans cet exercice ; cette extrapolation reste déclarée.
Une référence refusée rend les comparaisons dépendantes indisponibles.
Aucun échange de rôle après résultat ne corrige un mauvais contrôle.

Le banc réservé est distinct de cet exercice ouvert.
Ses prédictions doivent être enregistrées et hachées avant ouverture des réponses.
Ses critères exigent 120 récupérations nominales sur 120, zéro centre accepté sur 64 témoins et 21 recalages non référentiels réussis.
Un reçu admis est nécessaire avant les mesures réelles autorisées ; le verdict de ce banc est présenté ci-dessous.
Ces critères ne sont pas un taux général de récupération des archives.

### Retrouver les commandes génériques du banc

Cette référence décrit les étapes réellement utilisées, avec des chemins d’exemple sous `local/`.
Le bloc complet est vérifié syntaxiquement sous PowerShell 7.6.9 ; il n’a pas été rejoué après lecture des réponses.
Les commandes historiques ont été exécutées sous moniteurs privés, avec des chemins locaux conservés hors Git.
Ce bloc direct ne reproduit pas ces moniteurs de durée, mémoire résidente et engagement Windows.

Avant tout rendu, prévoir au moins `3.5` Gio disponibles, soit 3 Gio plus 512 Mio, et la réserve mémoire exigée.
Utiliser une destination neuve, les sources gelées et une installation préparée ; conserver la même session PowerShell.
Les prérequis Windows et chemins de configuration doivent fonctionner avant lancement ; aucune installation Windows vierge n’est démontrée.
Les essais intégrés signalent un avertissement Astropy : `XDG_CONFIG_HOME` n’est pas pris en charge sous Windows.
L’environnement préparé reste réutilisé ; ces blocs ne remplacent pas une vérification de configuration.
Conserver les dossiers interrompus ; une sortie partielle ne doit pas être écrasée.
Les étapes ci-dessous sont une trace de reproductibilité ; aucun rejeu de validation n’est autorisé ici sur les réponses déjà révélées.

1. Sceller la spécification avant de produire les tableaux.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**À vérifier.** `specification.json` et `specification-seal.json` sont écrits dans le sous-dossier `spec/`.

2. Rendre les tableaux depuis la spécification scellée.

```powershell
& $python examples/validate_stellar_prf.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**À vérifier.** `rendered/manifest.json`, les tableaux et le fichier de réponses sont créés ; ne pas ouvrir les réponses.

3. Prédire les neuf lots séquentiellement, sans consulter leurs réponses.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**À vérifier.** Chaque dossier possède `predictions.json` et `predictions-seal.json`.
La boucle attend chaque processus avant le suivant ; elle ne lance aucun calcul en parallèle.
Pendant les prédictions, ne pas ouvrir `answers.json` ou `specification.json` pour choisir ou corriger un centre.

4. Comparer après avoir conservé les neuf fichiers de prédictions.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**À vérifier.** Le dossier `comparison/` conserve `qualification-receipt.json` et `verdicts.json`.
La comparaison scelle aussi l’ensemble des prédictions avant de lire les réponses.
Le code `0` signifie l’étape terminée avec ses critères requis ; une prédiction complète peut conserver des profils refusés.
Le code `2` conserve une qualification refusée ou un état incomplet ; le code `1` indique un refus ou une erreur globale.
Tout code non nul arrête ces blocs ; garder les preuves et lire le bilan avant toute autre action.
Dans le verdict présent, la comparaison rend `2` ; l’arrêt volontaire du bloc conserve le reçu d’échec.
Une erreur de syntaxe peut aussi rendre `2` avant tout rapport ; lire `usage:`.

Une première génération réservée est interrompue après sept tableaux `A1`, sur une allocation de 2 Mio refusée.
Sa cause reste à établir ; aucune prédiction n’a été produite et aucune réponse n’a été ouverte dans cet essai.
Ce lancement interrompu ne produit aucun reçu de qualification.
Une relance séquentielle avec la même spécification et le même générateur termine ensuite le rendu avec le code `0`.
Les 128 tableaux fictifs sont produits en environ `288.788` secondes, avec sources et données intactes.
Les neuf lots de prédictions sont scellés avant ouverture des réponses pour comparaison.

**Verdict réservé : échec de qualification.** `A1` récupère `40/40` centres, `A2` `38/40` et `A3` `40/40`.
Le total est `118/120`, sous les 120 récupérations requises ; un refus compte comme non-récupération.
La référence `A2` refusée bloque sept comparaisons ; le bilan admet `14/21` recalages non référentiels.
Les 118 centres nominaux admis ont une erreur maximale d’environ `0.045114` pixel et un biais médian vectoriel d’environ `0.000151` pixel.
Les 64 témoins donnent zéro centre accepté ; ces chiffres ne compensent pas les critères manqués.
Dans `S5`, deux profils admis visent une mauvaise étoile, à environ 20 pixels de la réponse attendue.
Les comparaisons correspondantes sont refusées ; un centre précis dans son modèle ne confirme pas une identité.
Le reçu conserve `qualification_passed=false`, avec données, sources et prédictions complètes intactes.
**Aucune image réelle ne sera mesurée avec ce profil ; aucun réglage ou rejeu ne sera fait sur ces mêmes réponses.**
Les figures précédentes restent celles de l’exercice ouvert ; elles ne représentent pas une qualification du réservé.
La création ouverte prend environ `2.964` secondes, puis la mesure `17.511` secondes dans l’environnement préparé.
Ces durées dépendent de la machine et ne prédisent pas une fouille d’archives.
Les dépendances sont réutilisées ; aucun Windows neuf, essai enfant ou audit WCAG complet n’est établi.

**Petite vérification.** Un centre stellaire admis et un recalage réussi prouvent-ils un mouvement de comète ? Réponse : non.
Cette étape ne mesure aucun mobile ; les identités, horaires UTC et positions célestes restent non confirmés.
Les moteurs, seuils, résultats et plans historiques restent conservés.

## 72. Essayer une largeur de départ plus grande

**But.** Tester une seule hypothèse dans un nouveau profil, en conservant les anciens calculs et résultats.
Le [guide du départ stellaire large](ESSAYER-DEPART-STELLAIRE-LARGE.md) donne les termes, commandes et critères.
Le parcours ouvert est exécuté et le nouveau reçu réservé satisfait les critères du protocole.
Cette qualification interne n’établit ni modèle physique du Seestar ni identité stellaire.
**Passe réelle différée :** un import OpenBLAS échoue avant tout FITS réel ; la capacité machine doit être rétablie séparément.

### Comprendre ce qui change

Imagine un gabarit souple posé sur une tache lumineuse.
Cette fois, il commence plus étalé avant que les mêmes règles l’ajustent.
Le profil commence une seule fois ; il ne choisit pas après coup entre un départ étroit et un départ large.
La position initiale reste le guide, c’est-à-dire l’endroit approximatif choisi avant le calcul.

La nouvelle initialisation fixe `sigma_x=sigma_y=3.5` pixels natifs, au lieu de `2`.
Sigma est un paramètre d’étalement de la forme gaussienne ; il ne désigne pas le rayon de recherche.
La valeur finale reste libre dans les mêmes bornes `0.5` à `4` pixels.
Les décalages du guide restent limités à `±6` pixels par coordonnée et `rho` commence encore à `0`.
Les variantes de parité gardent la forme primaire et partent de son centre.
Elles ne recommencent pas avec un autre profil de largeur `3.5`.

Le profil précédent S2D-3 conserve son échec de `118/120` récupérations requises.
Ses fichiers et son chapitre 71 restent intacts.
Le nouveau profil utilise ses propres fichiers et un autre réservé ; il ne peut pas requalifier les anciennes réponses connues.

### Refaire l’exercice ouvert

Préparer les outils avec le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet et choisir des sorties inexistantes.
Prévoir `3.5` Gio libres et la réserve mémoire du guide ; conserver les essais précédents.

1. Créer l’atelier fictif du nouveau profil.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --make-demo local/etoiles-prf-large-demo
$LASTEXITCODE
```

**À vérifier.** L’atelier contient `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` et `plan.json`.
Les cinq guides fictifs sont fournis ; aucun fichier de réponses ne sert à choisir leurs positions.

2. Mesurer dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --plan local/etoiles-prf-large-demo/plan.json --output local/etoiles-prf-large-mesures
$LASTEXITCODE
```

**À vérifier.** Les noms des produits restent ceux du profil précédent, dont `measurement.json`, deux CSV et les figures.
Les fichiers de progression restent non admis avant les contrôles finaux d’intégrité.

3. Lire le profil et les états avant les comptes.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object profile_id, record_kind, execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
$bilan.parameters | Select-Object initial_sigma_pixels, initial_rho, sigma_bounds_pixels, centre_offset_bounds_pixels, rho_bounds
```

**À vérifier.** L’identité du profil est `guided_stellar_prf_wide_start_v1` et sa largeur initiale vaut `3.5`.
Le code `0` décrit une exécution complète, sans garantir 40 centres admis.
Les comparaisons hors référence restent séparées de `E0`, identité par définition.
Un profil ou un contrôle refusé reste visible ; une intégrité rompue invalide tous les produits.

### Lire le parcours ouvert effectivement exécuté

L’export propre `9845646` termine les deux commandes avec deux codes `0`.
Les contrôles intégrés donnent 402 réussites, dont 123 nouveaux tests, et deux sauts Windows, sans avertissement.
Le rapport admet 40 profils, leurs 360 variantes et sept recalages hors référence.
L’identité `E0` reste séparée ; les données et sources sont intactes, sans produit invalidé.
`qualification_admitted` vaut `false` dans ce plan ouvert sans reçu ; le nouveau verdict réservé est présenté séparément ci-dessous.

![Cinq étoiles entièrement fictives du profil à départ large : guides en croix et centres conditionnels admis en cercle](images/etoiles-prf-large-exemple-epoque-0.png)

**Lire sans image.** Les cinq vignettes portent un cercle d’admission et une croix pour leur guide.
Une autre croix indiquerait un refus ; le texte complète formes et couleurs.
Les pixels sont agrandis par voisin proche ; le contraste individuel ne permet pas d’interpréter le blanc comme une saturation certaine.
Cette image copie une sortie du parcours fictif, sans modification ; ce n’est pas une capture d’écran.

![Deux contrôles pour huit poses fictives : carrés d’identité E0 et cercles admis E1 à E7 sous la limite 1.5 pixel](images/etoiles-prf-large-exemple-controles.png)

**Lire sans image.** Le résidu maximal hors référence vaut environ `0.004238` pixel ; le RMS maximal vaut `0.001543` pixel.
Les carrés `E0` représentent l’identité par définition, les cercles une admission et les croix un refus.
Le graphique plafonne les valeurs au-delà de 4 pixels ; les nombres exacts restent dans le JSON.
Ces figures ne constituent pas une mesure de précision physique ou une preuve d’amélioration sur le nouveau réservé.

La création prend environ `2.598` secondes, puis la mesure `15.266` secondes dans l’environnement préparé.
Les dépendances sont réutilisées ; configuration et cache Astropy sont redirigés par une API contextuelle.
Cette interface règle temporairement leurs emplacements ; elle ne suppose pas que `XDG_CONFIG_HOME` fonctionne sous Windows.
Le premier export incomplet reste conservé ; le calcul retenu vient des 745 fichiers vérifiés contre leurs octets Git publiés.
Aucune installation Windows vierge, expérience enfant ou conformité WCAG globale n’est démontrée.
Le parcours utilise seulement les FITS fictifs générés.

### Garder les mêmes règles et un autre réservé

Les neuf variantes, fenêtres 49×49, masques, fonds et solveurs restent ceux de S2D-3.
Les covariances conditionnelles gardent les modèles complets de 15, 13 et 6 paramètres.
Conditionnelle signifie que les poids, pixels et autres hypothèses restent fixés dans le calcul d’incertitude.
Le garde `RSS pondéré/degrés de liberté ≤5` reste un proxy, sans χ² calibré.
Les écarts de sensibilité restent limités à `0.5` pixel et les contrôles stellaires à `1.5` pixel.

Les nouveaux jeux ouverts par intégrales `erf` utilisent la graine `2026121311`.
Le nouvel ensemble réservé utilise `2026121310`, une autre constellation et de nouvelles données.
Un écart entre deux réservés ne mesure donc pas à lui seul l’effet causal du nouveau départ.
La graine fixe les choix du générateur ; elle ne représente pas une réponse observée.
Le réservé exige encore `120/120` récupérations, zéro centre admis sur 64 témoins et `21/21` recalages nominaux hors référence.
Les prédictions doivent être enregistrées et hachées avant ouverture des réponses.
Un reçu refusé interdit les mesures réelles ; aucun réglage après réponses ne qualifie ce même réservé.

### Lire le nouveau verdict réservé

Les neuf prédictions et leur agrégat sont scellés avant comparaison aux réponses, avec données et sources intactes.
Le reçu garde `qualification_passed=true` : `A1`, `A2` et `A3` récupèrent chacun `40/40` centres et `7/7` recalages hors référence.
Le total atteint `120/120` centres, `21/21` recalages et zéro centre accepté sur 64 témoins.
L’erreur nominale maximale est environ `0.041392` pixel ; la norme du biais médian vectoriel est `0.000285320` pixel.
Les blocages prévus des références refusées et mauvaises associations sont vérifiés.
Le rendu prend environ `281.302` secondes ; ce n’est pas un temps de fouille d’archives.

Dans le stress `S3`, un centre admis reste biaisé d’environ `0.551683` pixel ; l’admission n’annule pas ce biais.
Dans `S5`, deux centres admis visent une autre étoile, à environ 20 pixels ; les comparaisons concernées sont refusées.
Un centre bien ajusté ne confirme donc pas une identité stellaire.
L’ancien `118/120` reste vrai ; les nouveaux tableaux différents ne prouvent pas un effet causal de l’initialisation seule.
La passe réelle exige le reçu courant revu et épinglé au plan ; son état reste consigné séparément.
Aucun FITS réel n’a été ouvert ou mesuré.

Un contrôle léger recompte le reçu et ses empreintes ; le moteur admet son garde exact avant pixels.
Un autre import numérique échoue dans OpenBLAS avec `Memory allocation still failed after 10 retries`.
OpenBLAS est une bibliothèque de calcul ; la cause exacte de son allocation refusée n’est pas établie.
Le reçu mathématique reste admis, mais la porte opérationnelle des ressources bloque encore la mesure réelle.
Après stabilisation, vérifier l’environnement, les imports, les empreintes et le plan sous les mêmes gardes.
Reprendre seulement la passe autorisée sur huit copies ; ne pas rejouer les réponses ni modifier sources ou seuils.
Jusque-là, conserver le statut réel différé et les preuves de l’incident.

### Retracer le nouveau banc réservé

Ces commandes génériques décrivent la procédure ; leur bloc complet n’a pas encore été exécuté dans cette forme documentaire.
La syntaxe est vérifiée sous PowerShell 7.6.9, sans génération, prédiction ou comparaison.
Les essais du coordinateur utilisent des moniteurs privés ; ces commandes directes n’en reproduisent pas les protections complètes.

Prévoir `3.5` Gio de disque libre et la réserve mémoire, avec les prérequis Windows et chemins de configuration déjà vérifiés.
Conserver la même session PowerShell et choisir un dossier inexistant.
Les calculs restent séquentiels : aucun test lourd, rendu ou autre prédiction en parallèle.
Le coordinateur doit publier et vérifier le gel des sources avant les prédictions.
Ne pas ouvrir les réponses avant leur comparaison autorisée ; pendant les prédictions, ne lire ni réponses ni spécification pour choisir un centre.

1. Sceller tous les paramètres avant de rendre les tableaux.

```powershell
$ErrorActionPreference = 'Stop'
$python = '.\.venv\Scripts\python.exe'
$base = 'local/etoiles-prf-large-reserve'
if (Test-Path -LiteralPath $base) { throw 'Output exists. / Sortie existante.' }
New-Item -ItemType Directory -Path $base -ErrorAction Stop | Out-Null
& $python examples/validate_stellar_prf_wide_start.py --prepare-reserved --seal-only --output "$base/spec"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Seal failed. / Arret apres echec du sceau.' }
```

**À vérifier.** Le dossier `spec/` contient `specification.json` et `specification-seal.json`.

2. Rendre les tableaux depuis cette spécification scellée.

```powershell
& $python examples/validate_stellar_prf_wide_start.py --render-reserved "$base/spec/specification.json" --output "$base/rendered"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Render failed. / Arret apres echec du rendu.' }
```

**À vérifier.** `rendered/manifest.json` décrit les tableaux produits ; le fichier `answers.json` reste fermé pour la prédiction.

3. Prédire les neuf lots, un processus après l’autre.

```powershell
$scenes = @('A1','A2','A3','S1','S2','S3','S4','S5','negatives')
foreach ($scene in $scenes) {
    & $python examples/validate_stellar_prf_wide_start.py --predict "$base/rendered/manifest.json" --scene $scene --output "$base/predictions-$scene"
    $LASTEXITCODE
    if ($LASTEXITCODE -ne 0) { throw "Prediction failed: $scene / Prediction interrompue." }
}
```

**À vérifier.** Chaque dossier conserve `predictions.json` et `predictions-seal.json` avant toute ouverture des réponses.

4. Comparer les neuf prédictions conservées.

```powershell
$predictions = @($scenes | ForEach-Object { "$base/predictions-$_/predictions.json" })
& $python examples/validate_stellar_prf_wide_start.py --compare "$base/rendered/manifest.json" --predictions $predictions --output "$base/comparison"
$LASTEXITCODE
if ($LASTEXITCODE -ne 0) { throw 'Stop: read comparison receipt. / Arret : lire le recu de comparaison.' }
```

**À vérifier.** `comparison/qualification-receipt.json` et `comparison/verdicts.json` conservent critères, verdict et intégrité.
La comparaison hache aussi l’agrégat des prédictions avant la lecture des réponses.
Le code `0` décrit une étape terminée avec ses critères ; une prédiction complète peut conserver des profils refusés.
Le code `2` signale une qualification refusée ou un résultat partiel ; le code `1` signale un refus ou une erreur globale.
Tout code non nul arrête ces blocs ; conserver les preuves et lire le bilan.
Une erreur de syntaxe peut aussi rendre `2` avant tout rapport ; lire `usage:`.
Un code de rendu réussi ne constitue pas un reçu de qualification.
Conserver tout dossier interrompu, sans l’écraser ni attribuer une cause mémoire non démontrée.

Les commandes publiques directes n’intègrent pas les moniteurs privés de durée, mémoire résidente et engagement Windows.
Les conditions et contrôles réellement exécutés seront consignés avec les résultats.
Un environnement préparé réutilisé ne constitue pas une installation Windows vierge.

**Petite vérification.** Le nouveau départ prouve-t-il déjà une amélioration et corrige-t-il l’ancien échec ? Réponse : non.
L’hypothèse doit être évaluée sur ses nouvelles données, en gardant l’ancien échec intact.
Un centre conditionnel ne confirme ni identité, horloge UTC, astrométrie absolue ou mouvement de comète.


## 73. Reprendre la mesure stellaire sans changer les règles

**But.** Comprendre la reprise du 14 décembre 2026 et distinguer une exécution terminée d’un profil admis.
Un profil admis réussit tous les contrôles requis.
Un bilan complet peut pourtant conserver des refus.
Le chapitre 72 conserve son état du 13 décembre ; ce chapitre décrit la suite.
Le [guide du départ plus large](ESSAYER-DEPART-STELLAIRE-LARGE.md) explique le modèle et ses limites.

Imagine une activité avec deux vérifications : la règle du jeu est prête, puis le matériel doit fonctionner.
Le reçu vérifie les critères du protocole fictif ; les ressources permettent au programme de l’exécuter.
Un import réussi charge les bibliothèques de calcul ; il ne mesure encore aucune étoile.
Une bibliothèque est un ensemble de fonctions utilisé par le programme.

Le plan publié conserve huit copies locales et 40 guides choisis avant le calcul.
Un guide est une position approximative ; une empreinte est un code qui permet de comparer les octets d’un fichier.
La reprise conserve les sources, les masques, les neuf variantes et les critères du profil qualifié.
La version reste `0.17.0-alpha.10`, écrite `0.17.0a10` pour Python.
Les nouveaux commits identifient les étapes documentaires ; aucun ancien résultat n’est remplacé.
Aucun USB, catalogue ou nouveau réglage n’intervient dans cette reprise.

### Préparer un atelier de lecture entièrement fictif

Cet atelier utilise le bilan créé au [chapitre 72](#72-essayer-une-largeur-de-départ-plus-grande).
Si ce bilan manque, suivre d’abord son exercice ouvert dans une sortie neuve.
Les commandes ci-dessous lisent des fichiers ; elles ne lancent aucun nouvel ajustement.
Ouvrir PowerShell à la racine du projet.

1. Lire la version publique dans son fichier.

```powershell
Get-Content .\VERSION
```

**À vérifier.** Le fichier indique `0.17.0-alpha.10` pour cette reprise.
Le coordinateur vérifie aussi la version du module et les métadonnées du paquet installé.
Une métadonnée est un renseignement décrivant le paquet ou une image.

2. Afficher l’espace disponible sur les deux disques.

```powershell
Get-PSDrive C,D | Select-Object Name,@{Name='Free_GiB';Expression={[math]::Round($_.Free/1GB,2)}}
```

**À vérifier.** La colonne `Free_GiB` donne l’espace libre en Gio, arrondi à deux décimales.
Dans cette expression PowerShell, `1GB` représente `1` Gio.
L’espace disque conserve les fichiers ; la mémoire disponible sert aux calculs en cours.
Une valeur de disque libre ne suffit donc pas à vérifier une allocation de mémoire.

3. Lire les états du bilan fictif avant ses images.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, qualification_admitted, comet_fit_run, motion_validated
```

Un recalage rapproche les positions stellaires de deux images par déplacement et rotation, sans redimensionnement.
Un contrôle d’intégrité compare les empreintes avant et après le traitement.

| Champ | Valeur de l’exercice fictif conservé | Sens |
|---|---|---|
| `execution_complete` | `true` | Traitements et contrôles requis terminés |
| `accepted_star_count` | `40` | Profils admis dans cet exercice ouvert |
| `accepted_nonreference_registration_count` | `7` | Recalages admis hors référence |
| `reference_identity_accepted` | `true` | Référence comparée à elle-même, sans contrôle indépendant |
| `all_inputs_unchanged` | `true` | Entrées et sources contrôlées intactes |
| `qualification_admitted` | `false` | Cet exercice ouvert ne fournit pas de reçu réservé |
| `comet_fit_run`, `motion_validated` | `false` | Ni ajustement de comète ni mouvement validé |

Ces valeurs appartiennent aux images inventées du chapitre 72.
Elles ne sont pas les comptes de la passe Seestar du 14 décembre.
Le code `0` décrit une exécution complète ; les états d’admission restent à lire séparément.
Un profil refusé conserve sa cause ; le programme ne choisit pas une variante favorable pour le remplacer.

![Exemple entièrement fictif conservé : carrés E0 d’identité et cercles des deux contrôles pour les autres époques](images/etoiles-prf-large-exemple-controles.png)

**Lire sans image.** Deux contrôles sont représentés pour chaque époque fictive.
`E0` porte des carrés : cette référence est comparée à elle-même.
Les cercles des autres époques indiquent les contrôles admis dans cet exemple.
La ligne fixe la limite de `1.5` pixel ; le texte et les formes complètent la couleur.
Cette figure déjà vérifiée illustre l’exercice ouvert ; le bilan réel reste distinct et privé.

### Lire le constat public de la reprise

Les ressources disque sont restaurées et les cinq copies actives du dépôt sont synchronisées.
Le contrôle sans image importe les bibliothèques et admet le reçu exact avant pixels.
L’incident OpenBLAS du 13 décembre reste conservé ; sa cause exacte n’est pas établie.

La passe locale sur les huit copies s’achève avec le code `0` et une intégrité finale vérifiée.
Ses critères stellaires ne sont toutefois pas satisfaits ; les comparaisons dépendantes restent indisponibles.
Un refus décrit les critères du modèle ; il ne prouve pas qu’une étoile est absente.
Un optimiseur cherche des paramètres qui décrivent les pixels.
Il peut annoncer une convergence et échouer encore aux contrôles requis du profil.
Les parités groupent les pixels selon les indices pairs ou impairs des lignes et colonnes.
Un résidu est la différence entre une valeur des données et celle du modèle.
Cohérence entre parités et critères de résidu restent requis après la convergence numérique.
Un profil de référence refusé rend les comparaisons dépendantes indisponibles.
Une comparaison indisponible ne possède aucun résidu de recalage mesuré.
Un diagnostic distinct doit expliquer les refus avant une autre expérience, en gardant les critères fixés.
Les comptes détaillés, les positions, les mesures et les nouvelles vues réelles restent dans les rapports privés.

Le jalon `T1` reste ouvert.
Cette reprise ne qualifie ni comète, mouvement, identité, horloge UTC ou astrométrie absolue.
UTC est une référence de temps ; l’astrométrie relie les positions de l’image à celles du ciel.
Les sources et seuils restent inchangés ; le réservé connu n’est pas rejoué.
Un essai interrompu reste conservé avant toute reprise dans une sortie neuve.

**Petite vérification.** Le code `0` suffit-il pour conclure que tous les profils sont admis ? Réponse : non.
Lire l’intégrité, chaque état et ses causes avant d’interpréter un résultat.
L’objectif accompagné dès 10 ans ne constitue pas un essai enfant, un audit d’accessibilité ou une certification scientifique.


## 74. Examiner les groupes pairs et impairs sans décoder les pixels

**But.** Lire les déclarations géométriques sans modifier une image ou refaire un profil stellaire.
Le diagnostic `T1-S2D-5` conserve les sources, les critères et la version `0.17.0-alpha.10`.
Le [guide détaillé des parités](EXAMINER-GEOMETRIE-PARITES.md) donne le vocabulaire, le dépannage et la référence Siril.
Cet atelier utilise uniquement les huit fichiers fictifs préparés au [chapitre 72](#72-essayer-une-largeur-de-départ-plus-grande).
Les en-têtes, mesures et chemins réels restent privés.
L’objectif accompagné dès 10 ans ne constitue pas un essai enfant ou un niveau scolaire vérifié.

### Comprendre les cases avant les couleurs

Imagine un cahier quadrillé.
Un indice est le numéro d’une ligne ou d’une colonne ; ici, il commence à zéro.
Les indices pairs sont `0`, `2`, `4` ; les indices impairs sont `1`, `3`, `5`.
Une parité regroupe les cases selon le caractère pair ou impair de ces deux indices.
Modulo `2` est le reste de la division par deux.
La paire `(ligne modulo 2, colonne modulo 2)` donne donc quatre groupes.
L’origine est la case choisie pour commencer les indices ; un décalage situe le début du motif par rapport à cette origine.

![Schéma fictif de seize cases : quatre paires de parité répétées, avec indices de ligne et de colonne](images/parites-geometrie.svg)

**Lire sans image.** Le dessin choisit une origine en haut à gauche, des colonnes vers la droite et des lignes vers le bas.
La ligne `0` alterne `(0,0)` et `(0,1)` ; la ligne `1` alterne `(1,0)` et `(1,1)`.
Les lignes `2` et `3` répètent les mêmes groupes.
Chaque case porte ses indices et sa paire ; les couleurs complètent ces textes.
Ce dessin ne déduit aucune orientation du capteur, du ciel ou d’un fichier réel.

Un motif Bayer déclare l’agencement des filtres d’une mosaïque de couleur.
Ses lettres ne mesurent pas la réponse physique du dispositif à la lumière.
L’origine, le sens de lecture et les décalages restent nécessaires pour interpréter cette déclaration.
Une inconnue ne doit pas être remplacée par zéro.

### Préparer la lecture du manifeste fictif

**Prérequis.** Utiliser l’environnement de [l’installation](../INSTALL.md) et les fichiers fictifs du chapitre 72.
Ouvrir PowerShell à la racine du projet.
Un manifeste est un fichier décrivant les entrées et les états du traitement.
Une HDU est une unité FITS possédant son propre en-tête et ses données.
Une carte est une entrée d’en-tête avec un mot-clé et une valeur éventuelle.
Une empreinte est un code calculé sur les octets pour contrôler la conservation du fichier.

Si la sortie existe déjà, la conserver et passer à sa lecture.
Sinon, choisir une sortie inexistante hors du dossier des entrées fictives.
Ne pas substituer une archive personnelle à cet exercice.

1. Inventorier le dossier fictif préparé.

```powershell
.\.venv\Scripts\gar.exe inventory local/etoiles-prf-large-demo/inputs/copies --output local/parites-geometrie-inventaire
$LASTEXITCODE
```

**À vérifier.** L’essai exécuté rend `0` et produit `local/parites-geometrie-inventaire/manifest.json`.
Il réutilise les dépendances préparées et une copie de travail modifiée, marquée `working_tree_dirty=true`.
Les sources du lecteur et du contrat restent figées.
Ce résultat ne démontre ni une installation neuve ni une reproduction depuis un export propre.

2. Lire les états de ce manifeste.

```powershell
$inventaire = Get-Content .\local\parites-geometrie-inventaire\manifest.json -Raw | ConvertFrom-Json
$inventaire | Select-Object program_version, read_mode, pixels_loaded | ConvertTo-Json
$inventaire.summary | Select-Object files, hdus, duplicates | ConvertTo-Json
```

**À vérifier.** L’exemple indique `0.17.0a10`, `readonly`, `pixels_loaded=false`, `files=8`, `hdus=8` et `duplicates=0`.
Ces comptes décrivent exclusivement les fichiers fictifs.
`pixels_loaded=false` est une déclaration de la commande.
Un contrôle dynamique distinct de `inspect_file` vérifie l’absence d’appel au décodeur ; il ne couvre pas toute la CLI.
Le calcul de l’empreinte lit tous les octets, y compris la zone des pixels, sans les décoder en tableau d’image.

3. Lire le résumé de la première HDU fictive.

```powershell
$hdu = $inventaire.files[0].hdus[0]
$hdu.dimensions_fits_order
$hdu.metadata | Select-Object BAYERPAT, XBAYROFF, YBAYROFF | ConvertTo-Json
```

| Champ de cet exemple fictif | Résultat observé | Interprétation limitée |
|---|---|---|
| `dimensions_fits_order` | `512`, `512` | Dimensions dans l’ordre FITS |
| `BAYERPAT` | `RGGB` | Motif déclaré |
| `XBAYROFF`, `YBAYROFF` | `null`, `null` | Aucune valeur fournie dans ce résumé |

`null` signifie ici qu’aucune valeur n’est fournie ; il ne signifie pas un décalage mesuré de zéro.
Les tableaux `metadata` et `raw_cards` sont filtrés ; aucun n’est l’en-tête complet.
Pour chaque HDU, utiliser ses propres cartes.

4. Vérifier si le résumé expose le sens des lignes.

```powershell
$hdu.metadata.PSObject.Properties.Name -contains 'ROWORDER'
```

**À vérifier.** L’exemple rend `False` : le lecteur ne reprend pas `ROWORDER` dans sa liste actuelle.
Ce résultat ne démontre pas l’absence de cette carte dans l’en-tête complet.

### Garder les conclusions à la portée de la preuve

| Symptôme | Réponse à conserver |
|---|---|
| Décalage absent ou `null` | Inconnu ; ne pas écrire zéro |
| Clé non exposée | Portée du résumé ; absence complète non établie |
| Origine ou sens inconnu | Correspondance de couleur conditionnelle |
| Empreinte différente | Incident à conserver avant toute interprétation |

Cette lecture n’exécute aucun retournement, dématriçage ou nouvel ajustement.
Le dématriçage reconstruit une image couleur depuis la mosaïque.
Une déclaration géométrique n’établit aucune cause atmosphérique, anomalie du capteur ou erreur logicielle.
Elle ne qualifie ni mouvement, heure UTC ou astrométrie.
Le jalon `T1` reste ouvert ; une autre hypothèse demande un plan distinct avant son essai.

**Petite vérification.** Une lettre `G` prouve-t-elle une sensibilité mesurée au vert ? Réponse : non.
Elle appartient à une déclaration ; la réponse physique demande une autre preuve.
Le schéma complète le texte ; aucune conformité d’accessibilité ou vérification par un débutant n’est annoncée.


## 75. Tester un centre commun avec des images inventées

**But.** Comprendre ce que le modèle suppose lorsque plusieurs groupes de pixels partagent un seul centre.
Le [guide du diagnostic de centre](DIAGNOSTIQUER-CENTRE-PARITES.md) fournit la recette complète, les commandes et le dépannage.
La version de cette livraison est `0.17.0-alpha.11` / `0.17.0a11`.
Les 32 images de ce chapitre sont entièrement fictives.
Aucune photo réelle, archive USB ou requête astronomique n’intervient.
Le modèle historique, ses seuils et ses résultats restent inchangés.
L’atelier est ouvert : les facteurs sont connus ; ce n’est pas un nouveau réservé.
Un réservé est un jeu d’évaluation distinct, avec réponses cachées jusqu’au gel des prédictions.
Le but accompagné dès 10 ans ne constitue pas un essai enfant ou un niveau scolaire vérifié.

### Poser une question que l’on peut vérifier

Une parité regroupe les cases selon les indices pairs ou impairs des lignes et colonnes.
Les indices commencent à zéro.
Les groupes `p00`, `p01`, `p10`, `p11` utilisent `(ligne modulo 2, colonne modulo 2)`.
Modulo `2` désigne le reste de la division par deux : `0` pour pair, `1` pour impair.
Ces groupes ne portent aucun nom de couleur physique démontrée.

Un profil décrit comment la lumière se répartit autour d’un centre.
La largeur `sigma` décrit son étalement, en pixels.
Un facteur est une propriété dont on compare plusieurs états connus.
Un plan factoriel croise tous ces états selon une recette fixée.

| Facteur | État `0` | État `1` |
|---|---|---|
| Centre `C` | Centres tous égaux à `c0` | `p00/p11` à `−1` pixel horizontal, `p01/p10` à `+1` |
| Forme `F` | Sigmas tous égaux à `2` | Sigmas `1,2,3,2` pour `p00,p01,p10,p11` |
| Position `P` | `c0=(40,40)` | `c0=(41,41)` |

Les coordonnées sont écrites `(x,y)` : colonne, puis ligne.
Le guide reste `c0` avant chaque ajustement.
Dans `C1`, les quatre centres déclarés occupent deux positions distinctes.
`c0` est alors seulement une moyenne conventionnelle, sans vrai centre commun à mesurer.
Une distance à `c0` ne devient donc pas une erreur physique envers un centre commun.

![Schéma entièrement fictif du centre partagé C0, des centres séparés C1 et des largeurs F0/F1](images/diagnostic-centre-parites.svg)

**Lire sans image.** Les quatre groupes de `C0` restent sur la verticale du guide.
Dans `C1`, `p00/p11` sont un pixel à gauche ; `p01/p10` sont un pixel à droite.
Le trait central désigne uniquement la moyenne conventionnelle dans `C1`.
Les lignes sont séparées pour la lecture ; leur hauteur ne représente pas la coordonnée `y`.
Les largeurs sont toutes `2` dans `F0` et `1,2,3,2` dans `F1`.
Les libellés complètent les formes ; aucune couleur physique n’est attribuée.
Ce schéma décrit la recette ; il n’est pas une capture d’application ou une image observée.

### Comprendre ce qui reste identique

Chaque tableau mesure `81 × 81` pixels et contient une source isolée.
Le fond vaut `8000` ADU ; ADU est l’unité numérique de l’image.
Le coefficient de flux intégré vaut `200000` ADU par groupe, sans être la somme des seuls pixels échantillonnés.
Toutes les formes sont circulaires, sans corrélation.
Aucune pente, saturation, valeur manquante ou coupure n’est ajoutée.

`N0` est sans bruit ajouté.
`N1`, `N2`, `N3` emploient un bruit gaussien d’écart type `250` ADU.
Le bruit est une variation ajoutée ; son écart type décrit l’étalement de ces variations.
Une réalisation est un tirage particulier de ce bruit.
Le même tableau de bruit sert aux quatre combinaisons `C/F` de chaque couple `P/N`.
Ce bruit apparié facilite la comparaison, sans constituer quatre tirages indépendants.
La graine `2026121406 + 10 × P + N` permet de reproduire chaque tirage bruité.
Les facteurs `2 × 2 × 2 × 4` donnent `32` cas : huit sans bruit et 24 bruités.

### Refaire les trois opérations séparément

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et la version livrée avec ce diagnostic.
Ouvrir PowerShell à la racine du projet.
Vérifier les ressources disponibles avant les calculs ; le temps nécessaire dépend de l’ordinateur.
La passe surveillée garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Les commandes seules ne remplacent pas cette surveillance extérieure.
Choisir une arborescence neuve sous `local/` ; conserver tout essai antérieur.
Ne pas changer les sources ou dépendances entre les trois opérations.
Si une étape rend `2`, arrêter l’atelier et conserver son message avant la suite.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable ne vaut que pour la session PowerShell et ses processus enfants.
Les sorties suivantes restent dans le sous-dossier `local/` de cette racine.

2. Préparer les tableaux fictifs dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py prepare local/parites-centre-demo/inputs
$LASTEXITCODE
```

**À vérifier.** La préparation réussie produit `manifest.json`, `truth.json` et les tableaux dans `arrays/`.
Les réponses restent séparées du manifeste lu pour prédire.

3. Produire les prédictions sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py predict local/parites-centre-demo/inputs/manifest.json --output local/parites-centre-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète produit `predictions.json` et `prediction-seal.json`.
Le sceau doit exister avant la comparaison.

4. Comparer les prédictions scellées aux réponses.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_parity_model.py compare local/parites-centre-demo/inputs/manifest.json --predictions local/parites-centre-demo/predictions/predictions.json --output local/parites-centre-demo/comparison
$LASTEXITCODE
```

**À vérifier.** La comparaison réussie produit `comparison.json` et rend `0`.
Un refus scientifique peut appartenir à une exécution complète de code `0`.
Un lot incomplet ou une intégrité refusée rend `2` ; conserver son message et ses fichiers.

5. Lire les états du bilan fictif.

```powershell
$comparaison = Get-Content .\local\parites-centre-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, case_count, accepted, reserved_validation, real_physical_cause_demonstrated | ConvertTo-Json
$comparaison.aligned_noiseless_controls | Select-Object case_id, accepted, common_centre_error_pixels | ConvertTo-Json -Depth 4
```

**À vérifier.** Lire les admissions séparément de l’état d’exécution complète.
Les deux témoins correspondent à `C0/F0/N0`, aux deux positions.
Leur admission ne qualifie aucune image réelle.


### Résultat fictif reproduit le 15 décembre 2026

L’export propre reprend les sources figées au commit `7e9ad2f`.
Ses `754` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `166` contrôles ciblés réussissent : `43` pour le nouvel outil et `123` pour le profil conservé.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées se terminent avec le code `0` ; sources et entrées restent intactes.
La surveillance du benchmark suit le processus réel de calcul, pas seulement son lanceur.
Les commandes ci-dessus montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Cas fictifs | Admis sans bruit, sur 2 | Admis avec bruit, sur 6 | Refusés, sur 8 |
|---|---:|---:|---:|
| `C0/F0` | 2 | 6 | 0 |
| `C1/F0` | 0 | 0 | 8 |
| `C0/F1` | 0 | 0 | 8 |
| `C1/F1` | 0 | 0 | 8 |

Les deux témoins `C0/F0/N0` sont admis.
Le bruit seul n’empêche pas l’admission des six cas `C0/F0` bruités de ce lot.
Les cas à centres séparés ou largeurs différentes sont refusés dans cette recette.
L’erreur maximale envers le centre commun vaut `0.065499` pixel parmi les huit cas `C0/F0` admis.
Cette valeur est conditionnelle à leur admission ; elle ne décrit pas les cas refusés ou `C1`.
Dans `C1`, `common_centre_error_pixels` reste `null` : aucun vrai centre commun n’est défini.

Les `288` états comprennent `120` états admis, `48` refusés et `120` états `not_run_primary_refused`.
Un état de variante admis ne signifie pas que le profil complet est admis.
Le lot conserve `56` contrastes appariés descriptifs, sans indépendance statistique supposée.
Un contraste est ici la différence entre deux cas reliés par un facteur prévu.
Il ne fournit pas une nouvelle preuve physique.
`reserved_validation=false` et `real_physical_cause_demonstrated=false` restent explicites.
Aucun taux de refus n’était imposé ; ces résultats ne relâchent aucun critère.



### Lire les limites avant de conclure

Un optimiseur cherche des paramètres pour décrire une image.
Sa convergence signifie que la recherche s’arrête selon ses règles ; elle ne garantit pas l’admission du profil.
Un résidu est la différence entre une valeur de l’image et sa prédiction.
Une variante est un ajustement de vérification prévu à l’avance.
Les neuf variantes, les refus et les états non exécutés restent dans les résultats.
Un état non exécuté ne vaut pas une mesure nulle.

Comparer d’abord les deux témoins `C0/F0/N0`, puis le bruit, les centres, les formes et leur combinaison.
Si les deux témoins échouent, examiner génération et conventions sans relâcher les seuils.
Les statistiques des cas admis restent conditionnelles à leur admission.
Dans `C1`, décrire un écart à la moyenne conventionnelle, sans inventer une erreur physique commune.
Tout résultat inattendu reste conservé.

Cette expérience n’est ni une calibration, un taux de faux positifs ou une recherche de mobiles.
Une sensibilité sur du fictif ne démontre aucune cause réelle.
Le jalon `T1` reste ouvert ; un autre profil demande un plan et une qualification distincts.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables en français et en anglais.

**Petite vérification.** Dans `C1`, le guide prouve-t-il un vrai centre commun ? Réponse : non.
Il représente seulement une moyenne conventionnelle de centres déclarés séparés.
Aucun audit d’accessibilité, essai débutant ou conformité globale n’est annoncé.


## 76. Mesurer quatre centres sans fabriquer un point global

Version de cette livraison : `0.17.0-alpha.12`, écrite `0.17.0a12` pour Python.

**But.** Décrire séparément chaque groupe de pixels dans un exercice entièrement fictif.
Le [guide des parités indépendantes](MESURER-PARITES-INDEPENDANTES.md) donne le contrat complet, les valeurs et le dépannage.
Le modèle est nouveau et séparé ; les anciens calculs, critères et résultats restent conservés.
Il ne transforme pas l’ancien profil à neuf variantes en un profil déclaré corrigé.
L’objectif accompagné dès 10 ans ne constitue pas un essai enfant ou un niveau scolaire vérifié.

### Imaginer quatre taches lumineuses

Une parité regroupe les pixels selon les indices pairs ou impairs des lignes et colonnes.
Les indices commencent à zéro.
Les noms `p00`, `p01`, `p10`, `p11` utilisent `(ligne modulo 2, colonne modulo 2)`.
Modulo `2` donne le reste après division par deux : `0` pour pair, `1` pour impair.
Ces groupes ne démontrent aucune couleur physique ou identité stellaire.

Un profil décrit comment la lumière se répartit autour d’un centre.
Sa forme décrit son étalement ; `sigma` est une largeur exprimée en pixels.
Une variante est un ajustement de vérification prévu à l’avance.
L’admission signifie que tous les critères requis sont satisfaits.

![Schéma fictif : chaque groupe possède son centre, sa forme et cinq variantes, sans position globale](images/parites-independantes.svg)

**Lire sans image.** Les quatre cadres représentent les groupes, séparés pour la lecture.
Chacun montre sa propre forme et son propre centre.
Les positions du dessin ne sont pas des positions observées.
Les cinq emplacements sont : primaire, rayon `10`, rayon `14`, masque dilaté et fond constant.
Ils ne portent aucune admission présumée.
Quatre groupes multipliés par cinq variantes donnent vingt états ; aucun point ne les rassemble.
Il s’agit d’un schéma, pas d’une capture d’application ou d’une photo.

Chaque variante laisse son centre et sa forme libres.
Les cinq variantes d’un groupe doivent passer pour l’admettre.
Les quatre groupes doivent passer pour admettre le profil complet.
Un primaire refusé bloque seulement les quatre autres variantes de son propre groupe.
Les autres groupes restent examinés.
Un état non exécuté ne devient pas une mesure nulle.
Le résultat ne contient ni moyenne des centres, covariance entre groupes ou transformation de recalage.
Un recalage rapproche les positions de plusieurs images ; ce chapitre n’en calcule aucun.

### Connaître la recette avant le calcul

L’exercice ouvert génère `32` tableaux neufs de `81 × 81` pixels, avec une source isolée chacun.
Ouvert signifie ici que les facteurs et la fabrication des réponses sont connus.
Les tableaux du chapitre 75 ne sont pas réutilisés.
Le lot croise deux états de centre, deux formes, deux guides et quatre réalisations de bruit.

| Facteur | Premier état | Second état |
|---|---|---|
| Centre `C` | `C0` : centres tous au guide `c0` | `C1` : x−1 pour `p00/p11`, x+1 pour `p01/p10` |
| Forme `F` | `F0` : sigmas circulaires `2` partout | `F1` : sigmas `1,2,3,2` pour `p00,p01,p10,p11` |
| Position `P` | `P0` : guide `(40.25,40.75)` | `P1` : guide `(41.60,41.10)` |

Les coordonnées sont écrites `(x,y)` : colonne, puis ligne ; le point est le séparateur décimal.
Le guide donne le départ de l’ajustement, sans devenir une position globale du résultat.
Le fond constant vaut `8000` ADU ; ADU est l’unité numérique de l’image.
Le coefficient de flux intégré vaut `200000` ADU par groupe, distinct de la somme des seuls pixels échantillonnés.
Les formes générées sont circulaires, sans corrélation.
`N0` est sans bruit ajouté ; `N1`, `N2`, `N3` ont un bruit gaussien d’écart type `250` ADU.
Gaussien décrit une répartition en cloche ; son écart type décrit l’étalement des variations.
Une réalisation est un tirage de ce bruit.
La graine `2026121507 + 10 × P + N` permet de reproduire chaque tirage bruité.
Le même tableau de bruit sert aux quatre combinaisons `C/F` de chaque couple `P/N`.
Ce bruit apparié ne constitue pas quatre tirages indépendants.
Le produit `2 × 2 × 2 × 4` donne `32` cas : huit sans bruit et 24 bruités.

Le générateur additionne la lumière sur la surface de chaque pixel par une méthode indépendante.
Il compare les ordres `32/64` de Gauss–Legendre, avec écart maximal `<=0.0001` ADU par pixel après flux.
L’ordre `64` est conservé.
Les réponses sont séparées du manifeste lu pour prédire.
Un manifeste décrit les entrées ; un sceau conserve les empreintes liant les prédictions à leurs fichiers.
Une empreinte est un code calculé sur les octets pour contrôler leur conservation.

### Refaire les trois phases séparément

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et les sources de cette livraison.
Ouvrir PowerShell à la racine du projet.
Choisir une arborescence neuve sous `local/` ; conserver tout essai antérieur.
Ne pas changer les sources ou dépendances entre les phases.
Si `prepare` ou `predict` rend `2`, arrêter l’atelier.
Conserver le message et les fichiers de cet incident.
Si `compare` rend `2`, lire ses champs et son message pour distinguer un objectif échoué d’un incident technique.

La passe surveillée garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Elle conserve aussi plus de `3` Gio d’espace disque.
Les commandes seules ne remplacent pas cette surveillance extérieure du processus réel de calcul.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable concerne la session PowerShell et ses processus enfants.
Les sorties suivantes restent dans le sous-dossier `local/` de cette racine.

2. Préparer les tableaux fictifs dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py prepare local/parites-independantes-demo/inputs
$LASTEXITCODE
```

**À vérifier.** La préparation réussie rend `0` et crée `specification.json`, `manifest.json`, `truth.json` et les tableaux dans `arrays/`.

3. Produire les prédictions sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py predict local/parites-independantes-demo/inputs/manifest.json --output local/parites-independantes-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète rend `0` et conserve `predictions.json`, `prediction-seal.json` et ses fichiers de progression.
Les refus scientifiques restent dans ces fichiers ; ils ne deviennent pas des exécutions manquantes.

4. Comparer les prédictions scellées aux réponses de chaque groupe.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_prf_by_parity_open.py compare local/parites-independantes-demo/inputs/manifest.json --predictions local/parites-independantes-demo/predictions/predictions.json --output local/parites-independantes-demo/comparison
$LASTEXITCODE
```

**À vérifier.** Lire `comparison.json` avant de conclure à partir du code de retour.
Un bilan complet peut rendre `2` lorsque `open_targets_passed=false`.
Si `comparison.json` manque, conserver le message et les fichiers partiels avant toute lecture du bilan.

5. Lire les états d’exécution, les objectifs et les limites.

```powershell
$comparaison = Get-Content .\local\parites-independantes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, open_targets_passed, case_count, group_count, variant_state_count | ConvertTo-Json
$comparaison | Select-Object accepted, accepted_centres, maximum_accepted_centre_error_pixels, median_accepted_centre_bias_pixels, median_accepted_centre_bias_norm_pixels | ConvertTo-Json
$comparaison | Select-Object common_centre_defined, intergroup_covariance_available, reserved_validation, real_images_authorized | ConvertTo-Json
```

**À vérifier.** Comparer les admissions aux objectifs, sans confondre nombre de profils, de groupes et d’états.
Les valeurs de limite ne changent pas si un objectif échoue.

6. Lire les quatre centres fictifs du premier profil.

```powershell
$predictions = Get-Content .\local\parites-independantes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$profil = $predictions.results[0].profile
$profil.groups | Select-Object group_id, accepted, centre_native_pixels | ConvertTo-Json -Depth 4
($profil.PSObject.Properties.Name -contains 'centre_native_pixels') | ConvertTo-Json
```

**À vérifier.** Les identifiants JSON `parity_00`, `parity_01`, `parity_10`, `parity_11` correspondent aux groupes pédagogiques `p00`, `p01`, `p10`, `p11`.
Les coordonnées de chaque groupe sont dans l’ordre `(x,y)`, en pixels natifs.
Le dernier test rend `false` : aucun champ `centre_native_pixels` n’existe au niveau global du profil.
Une valeur de groupe refusée ou absente ne doit pas être remplacée par zéro.


### Résultat de l’exercice reproduit le 15 décembre 2026

L’export propre reprend les sources figées au commit `e0c33658`.
Ses `761` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `191` contrôles ciblés réussissent : `68` nouveaux et `123` du profil historique conservé.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées conservent sources et entrées intactes.
La surveillance suit le processus réel de calcul, pas seulement le lanceur Windows.
Les commandes montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Cas fictifs | Profils admis | Groupes admis |
|---|---:|---:|
| `C0/F0` | 8 / 8 | 32 / 32 |
| `C1/F0` | 8 / 8 | 32 / 32 |
| `C0/F1` | 8 / 8 | 32 / 32 |
| `C1/F1` | 8 / 8 | 32 / 32 |

Le bilan conserve `complete=true`, `open_targets_passed=true` et `exit_code=0`.
Il compte `32` profils admis sur `32` et `128` centres admis sur `128`.
L’erreur maximale des groupes admis vaut `0.313180` pixel.
La norme de leur biais médian vaut `4.001489e-11` pixel.
Si une statistique vaut `null`, aucune valeur numérique n’est disponible ; elle ne vaut pas zéro.
La notation `e-11` signifie multiplier par dix à la puissance moins onze.
Elle écrit un nombre très petit sans aligner beaucoup de zéros.
Le biais agrégé mélange `32` centres sans bruit et `96` centres bruités dans cet exercice.
Sa petite valeur ne signifie pas un biais physique nul et peut masquer des variations entre facteurs.
Ces résumés portent sur les groupes admis, y compris ceux d’un profil complet refusé.
Ils ne remplacent pas les états des groupes refusés et ne créent aucune position globale.

Les `640` états comprennent `640` admissions, `0` refus et `0` états `not_run_primary_refused`.
Une variante admise ne signifie pas que le groupe ou le profil complet est admis.
Les positions des groupes restent séparées ; aucune moyenne n’est fabriquée pour l’ancien recalage.
`common_centre_defined=false`, `intergroup_covariance_available=false` et `real_images_authorized=false` restent explicites.
Les cibles ouvertes sont lues séparément de l’état complet ; aucun critère ne change après le résultat.
Cet exercice ne constitue aucune qualification réservée ou démonstration de cause réelle.



### Distinguer le bilan complet et les objectifs ouverts

Les cibles fixées avant calcul sont `32` profils et `128` centres admis.
Chaque centre est comparé à la réponse de son propre groupe, avec erreur `<=0.5` pixel.
La norme du biais médian doit rester à `<=0.15` pixel.
Ce biais réunit les médianes des erreurs `x` et `y` des groupes admis ; sa norme donne sa longueur.
Il décrit des erreurs, sans créer un centre global ni des expériences indépendantes.

`prepare` et `predict` rendent `0` si leur phase est complète et intègre, sinon `2`.
`compare` peut garder `complete=true` et rendre `2` quand les cibles ouvertes ne sont pas satisfaites.
Lire `open_targets_passed`, les champs du bilan et le message avant d’interpréter ce code.
Le code `2` ne signifie donc pas toujours une interruption.
Un lot incomplet ou une empreinte différente reste un incident à conserver.

Le proxy de bruit est une approximation ; les poids peuvent changer entre images.
Une baisse de résidu pondéré ne prouve pas seule un meilleur modèle.
Un résidu est la différence entre une valeur de l’image et celle du modèle.
Toute limite ou observation inattendue reste conservée, sans réglage pour faire passer les données connues.

Un exercice ouvert n’est pas un réservé et ne donne aucun reçu autorisant le réel.
Un réservé est un jeu d’évaluation distinct, avec réponses cachées jusqu’au gel des prédictions.
Aucune image réelle, identité, astrométrie ou cause instrumentale n’est qualifiée.
Le jalon `T1` reste ouvert.
Un futur recalage par groupe demande ses propres repères, contrôles et qualification distincte.
Aucun FITS réel, USB, catalogue ou réseau astronomique n’intervient.

**Petite vérification.** Le modèle donne-t-il une moyenne des quatre centres pour l’ancien recalage ? Réponse : non.
Il retourne quatre groupes documentés, sans point global.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou conformité globale n’est annoncé.


## 77. Recaler quatre groupes avec trois repères et deux contrôles

Version : `0.17.0-alpha.13`, écrite `0.17.0a13` pour Python.

**But.** Vérifier quatre transformations à partir de coordonnées déclarées, sans calculer de centre depuis une image.
Le [guide du recalage par groupe](RECALER-PAR-GROUPE.md) fournit le contrat complet et le dépannage.
Ce chapitre ne charge aucun pixel ou FITS et n’ajuste aucune étoile.
Les anciens calculs, seuils et résultats restent conservés.
L’objectif accompagné dès 10 ans ne constitue pas un essai enfant ou un niveau scolaire vérifié.

### Imaginer deux feuilles transparentes

Sur chaque feuille, cinq points portent les noms `F1`, `F2`, `F3`, `C1`, `C2`.
Un recalage rigide rapproche les feuilles par rotation et déplacement, sans changer leur taille ou leur forme.
Les trois repères `F1/F2/F3` calculent ce mouvement.
Les contrôles `C1/C2` le vérifient ensuite, sans participer à son calcul.
Les noms et les rôles sont fixés avant l’analyse.
Une étiquette ne prouve pas l’identité d’un objet réel.

Les quatre groupes `parity_00`, `parity_01`, `parity_10`, `parity_11` restent séparés.
Ils sont définis par les indices pairs ou impairs de ligne et de colonne, en commençant à zéro.
Chaque groupe obtient sa rotation `R` et sa translation `T`.
`R` est une matrice de quatre nombres ; `T` est un vecteur de deux nombres.
La formule est `référence = R × courant + T`.
Elle transforme les coordonnées courantes vers le repère de référence, en pixels.
Le calcul utilise le centroïde des trois repères de chaque groupe, côté courant et référence.
Un centroïde est ici la moyenne des coordonnées de ces trois points.
Cette moyenne interne ne mélange pas les groupes.
Aucune moyenne des centres ou des transformations entre groupes n’est fabriquée.

![Schéma fictif : F1/F2/F3 forment un triangle, C1 reste dedans, C2 dehors ; quatre R/T restent distincts](images/recalage-par-groupe.svg)

**Lire sans image.** Les carrés représentent les trois repères du triangle de calcul.
Le cercle `C1` se trouve à l’intérieur ; le losange `C2` se trouve à l’extérieur.
Les contrôles vérifient le résultat, sans modifier la rotation ou le déplacement calculé.
Quatre cadres portent ensuite leur propre `R/T` ; aucun point global ne les remplace.
Les positions sont illustratives, distinctes des coordonnées réservées et des observations.
Ce dessin ne représente pas une mesure réussie ou une capture d’application.

### Lire les conditions et les cas particuliers

Une époque est un ensemble de mesures comparé à la référence.
Chaque groupe exige cinq mesures courantes et cinq mesures de référence déclarées admises.
Le champ `accepted=true` représente cette déclaration, sans démontrer un ajustement de pixels valide.
Dans le courant et la référence, les trois repères doivent former un triangle de hauteur minimale `20` pixels.
Un résidu est la distance entre un point transformé et sa référence.
Le RMS des repères est la racine de la moyenne des carrés de leurs résidus.
Le RMS doit rester à `<=1.5` pixel, ainsi que chaque résidu de contrôle.
L’époque complète exige quatre groupes admis.

Un groupe refusé ne fait pas disparaître les diagnostics des autres groupes.
Une référence refusée bloque son groupe à toutes les époques, sans `R/T` utilisable.
Une géométrie dégénérée désigne des repères trop proches d’un alignement pour fournir le triangle requis.
Elle rend aussi le groupe indisponible.
Un groupe refusé pour résidu excessif conserve des `R/T` diagnostiques, sans être admis.
Une valeur absente n’est pas remplacée par zéro.

`E0` est la référence comparée à elle-même.
Le programme exige d’abord des mesures identiques avant d’imposer l’identité, qui ne change aucune coordonnée.
Cette identité est construite ; ses résidus nuls ne sont pas un contrôle indépendant.
Une référence refusée ou une géométrie invalide ne devient pas admise à `E0`.

Un contrôle extérieur au triangle reçoit un marqueur d’extrapolation.
Ce marqueur décrit sa position ; il ne devient pas un nouveau seuil de refus.
Le contrôle reste soumis à son critère de résidu.

### Comprendre ce qui est réservé

Les coordonnées du banc interne sont générées seulement après publication des sources stabilisées.
Les paramètres de fabrication sont connus ; aucune certification externe ou cécité du générateur n’est revendiquée.
Les prédictions et leur liste complète sont scellées avant comparaison avec les réponses séparées.
Un sceau conserve des empreintes ; une empreinte est un code calculé sur les octets pour vérifier leur conservation.
Le banc contient quatre scénarios de huit époques et quatre groupes : `32` époques et `128` états.
Ces `128` états de recalage ne sont pas les `128` centres du chapitre 76.
Un bruit gaussien d’écart type `0.03` pixel est ajouté aux coordonnées selon la recette fixée.
Gaussien décrit une répartition en cloche ; l’écart type décrit l’étalement des variations.
Ces mouvements différents par groupe sont inventés pour tester le logiciel.
Ils ne sont pas un modèle physique du Seestar.

| Scénario prévu | Ce que le logiciel doit examiner |
|---|---|
| `A` | Cas nominal : `28` recalages et `7` époques hors `E0` ; erreur de transformation `<=0.5` pixel |
| `B` | Mauvais contrôle `C2` de `parity_01/E3`, déclaré admis ; autres groupes conservés |
| `C` | Référence `F2` de `parity_10` refusée ; groupe bloqué aux huit époques |
| `D` | Triangle de référence défectueux dans `parity_11` ; groupe bloqué aux huit époques |

L’erreur de transformation compare les positions vraies transformées aux positions vraies de référence.
Elle ne mesure pas une erreur de pixel ajusté ou une précision astrométrique du ciel.
Ces cibles sont fixées avant le calcul ; aucun succès n’est présumé.

### Refaire les trois phases, puis lire leurs états

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et les sources de cette livraison.
Ouvrir PowerShell à la racine du projet.
Choisir une sortie neuve sous `local/` ; conserver tout essai précédent.
Ne pas changer les sources ou dépendances entre les phases.
La génération du banc suit la publication du gel des sources, pas le développement.

La surveillance garde dix minutes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Elle conserve plus de `3` Gio de disque et suit le processus réel de calcul.
Les commandes seules ne remplacent pas cette surveillance extérieure.
Si `prepare` ou `predict` rend `2`, arrêter l’atelier.
Conserver le message et les fichiers partiels.
Pour `compare`, distinguer un objectif échoué d’un incident technique grâce aux champs et au message.

1. Déclarer la racine autorisée de cet atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable concerne la session et ses processus enfants ; les sorties restent dans son sous-dossier `local/`.

2. Préparer les seules coordonnées dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py prepare local/recalage-groupes-demo/inputs
$LASTEXITCODE
```

**À vérifier.** Une préparation réussie rend `0` et produit `manifest.json`, les réponses séparées et les entrées dans `cases/`.
Aucun NPY ou FITS n’est généré.

3. Prédire les états sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py predict local/recalage-groupes-demo/inputs/manifest.json --output local/recalage-groupes-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète rend `0` et conserve `predictions.json`, `prediction-seal.json` et ses fichiers de progression.
Le sceau doit exister avant comparaison aux réponses.

4. Comparer les prédictions scellées aux réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_registration.py compare local/recalage-groupes-demo/inputs/manifest.json --predictions local/recalage-groupes-demo/predictions/predictions.json --output local/recalage-groupes-demo/comparison
$LASTEXITCODE
```

**À vérifier.** Lire `comparison.json` avant d’interpréter le code de retour.
Un bilan complet peut rendre `2` si les cibles de coordonnées échouent.
Si ce fichier manque, conserver le message et les fichiers partiels avant toute lecture.

5. Lire l’état complet, les cibles et les limites.

```powershell
$comparaison = Get-Content .\local\recalage-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, coordinate_targets_passed, case_count, group_state_count | ConvertTo-Json
$comparaison | Select-Object A_nonreference_accepted_groups, A_nonreference_accepted_epochs, A_true_probe_count, A_maximum_true_probe_error_pixels | ConvertTo-Json
$comparaison | Select-Object coordinate_contract_only, pixel_pipeline_qualified, real_images_authorized, global_transform_defined | ConvertTo-Json
```

**À vérifier.** Les comptes concernent des époques et des états de groupe, pas des centres mesurés ou des images qualifiées.
`coordinate_contract_only=true` reste distinct des autorisations de pixels ou d’images réelles.

6. Lire les quatre transformations séparées de A-E1.

```powershell
$epoque = $comparaison.results | Where-Object case_id -eq 'A-E1'
$epoque.groups | Select-Object group_id, accepted, R, T | ConvertTo-Json -Depth 5
[pscustomobject]@{R_global_present=($epoque.PSObject.Properties.Name -contains 'R'); T_global_present=($epoque.PSObject.Properties.Name -contains 'T')} | ConvertTo-Json
```

**À vérifier.** Chaque groupe conserve son propre `R/T`.
Les deux champs `R_global_present` et `T_global_present` rendent `false` ; aucun couple global n’est produit.

7. Vérifier les marqueurs E0 et les contrôles de A-E1.

```powershell
$reference = $comparaison.results | Where-Object case_id -eq 'A-E0'
$reference.groups | Select-Object group_id, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json
$epoque.groups[0].controls | Select-Object label, extrapolated, independent_test, residual_pixels | ConvertTo-Json
```

**À vérifier.** Les identités admises de `A-E0` sont construites et non indépendantes.
Dans `A-E1`, le contrôle `C1` est intérieur et `C2` extrapolé.
Un marqueur d’extrapolation ne remplace pas la lecture du résidu.



### Résultat du banc de coordonnées reproduit le 16 décembre 2026

L’export propre reprend les sources figées au commit `6e629e15`.
Ses `768` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
Les `60` contrôles ciblés réussissent avant la génération du réservé de coordonnées.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées conservent sources et entrées intactes.
Le suivi vise le processus réel de calcul, pas seulement le lanceur Windows.
Les commandes montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Scénario | Époques admises | Groupes admis | Groupes refusés avec diagnostic | Groupes indisponibles |
|---|---:|---:|---:|---:|
| `A` | 8 / 8 | 32 / 32 | 0 | 0 |
| `B` | 7 / 8 | 31 / 32 | 1 | 0 |
| `C` | 0 / 8 | 24 / 32 | 0 | 8 |
| `D` | 0 / 8 | 24 / 32 | 0 | 8 |

Le bilan conserve `complete=true`, `coordinate_targets_passed=true` et `exit_code=0`.
Une cible de refus attendu peut être satisfaite ; réussir ce banc ne signifie pas admettre tous les états.
Pour `A`, hors `E0`, `28` groupes sur `28` et `7` époques sur `7` sont admis.
L’erreur maximale de transformation vaut `0.087358` pixel sur `140` positions vraies inventées.
Ces positions appartiennent aux cinq points de chaque groupe nominal hors référence.
Cette erreur ne mesure ni une précision de ciel, ni un centrage depuis des pixels.

Le bilan conserve `111` états admis, `1` refusé et `16` indisponibles.
Ces comptes décrivent des défauts imposés ; ils ne constituent pas un taux de performance sur images.
Les `14` identités `E0` admises restent construites et non indépendantes.
À `B-E3`, `parity_01` est refusé ; le résidu de `C2` vaut `7.178130` pixels, au-dessus de `1.5`.
Ses `R/T` diagnostiques restent conservés ; les trois autres groupes sont admis.
Dans `C`, `parity_10` est indisponible aux huit époques à cause de sa référence refusée.
Dans `D`, `parity_11` est indisponible aux huit époques à cause du triangle de référence défectueux.
Les états indisponibles ne possèdent aucun `R/T`, y compris à `E0`.
Les transformations diagnostiques d’un groupe refusé ne sont pas des transformations admises.
Les contrôles extérieurs conservent leur marqueur descriptif, sans nouveau seuil de rejet.
`pixel_pipeline_qualified=false`, `real_images_authorized=false` et `global_transform_defined=false` restent explicites.
Aucun reçu autorisant le réel n’est produit.
Une reproduction de ce banc maintenant connu n’est pas une nouvelle réserve indépendante.



### Garder les conclusions à la portée de la preuve

`prepare` et `predict` rendent `0` si leur phase est complète et intègre, sinon `2`.
`compare` peut conserver `complete=true` et rendre `2` lorsque `coordinate_targets_passed=false`.
Lire les champs et le message avant de confondre un échec scientifique avec une interruption.
Aucun échec ne provoque un réglage du générateur ou des seuils.

`pixel_pipeline_qualified=false` et `real_images_authorized=false` restent explicites, même si toutes les cibles de coordonnées passent.
Aucun reçu réel n’est émis.
La chaîne de pixels, la récupération d’étoiles, l’identité, l’astrométrie ou la détection de mobiles ne sont pas qualifiées.
L’astrométrie relie des positions d’image aux coordonnées du ciel.
Le jalon `T1` reste ouvert.
Un nouveau réservé sur images doit vérifier la chaîne complète de mesure et recalage avant toute utilisation réelle.
Ses repères et contrôles doivent être fixés avant analyse.
Aucun USB, FITS, catalogue ou réseau astronomique n’intervient ici.

**Petite vérification.** Des résidus nuls à `E0` prouvent-ils la précision aux autres époques ? Réponse : non.
L’identité `E0` est construite, sans contrôle indépendant.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou conformité globale n’est annoncé.


## 78. Vérifier ensemble les mesures et le recalage sur des images inventées

Version : `0.17.0-alpha.14`, écrite `0.17.0a14` pour Python.

**But.** Suivre une chaîne guidée depuis les pixels fictifs jusqu’aux quatre recalages contrôlés.
Le [guide de la chaîne par groupe](VALIDER-CHAINE-PAR-GROUPE.md) donne la recette complète et le dépannage.
Les images sont de nouveaux tableaux NPY, un format NumPy qui stocke des nombres.
Ce chapitre ne qualifie aucun lecteur FITS ou détecteur automatique.
Les guides sont fournis avant l’ajustement ; le programme ne cherche pas les étoiles.
Les modèles et critères des chapitres précédents restent figés.
Le parcours accompagné dès 10 ans n’est pas un essai enfant ou un niveau scolaire vérifié.

### Suivre cinq taches lumineuses inventées

Chaque image contient cinq étoiles fictives nommées `F1`, `F2`, `F3`, `C1`, `C2`.
Un guide est une position de départ, fixée avant la mesure.
Il utilise le mouvement de base prévu et l’arrondi `floor(v+0.5)`.
Cette expression arrondit ici à l’entier le plus proche en relevant les demi-unités.
Aucun centre ajusté ou moyenne entre groupes ne donne le guide.

Un profil décrit une étoile dans une image.
Chaque profil contient quatre groupes de mesure : `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Ces parités utilisent les indices pairs ou impairs de ligne et de colonne, en commençant à zéro.
Chaque groupe possède son centre et sa forme, sans couleur physique démontrée.
Une variante est un ajustement de vérification prévu ; chaque groupe en conserve cinq.

L’adaptateur extrait les centres et admissions sans refaire l’ajustement.
Dans chaque groupe, `F1/F2/F3` calculent la rotation `R` et le déplacement `T`.
`C1/C2` contrôlent ensuite ce recalage sans participer à son calcul.
Un recalage rapproche les positions de plusieurs images, sans changer leur taille ou leur forme.
Les quatre `R/T` restent séparés ; aucun résultat global n’est moyenné.
Le centroïde interne des trois repères est une moyenne au sein d’un seul groupe.
Cette moyenne ne mélange pas les groupes.

![Schéma explicatif : NPY et guides, mesures par groupe, adaptation et recalages contrôlés ; masque d’anneau dans un encart](images/chaine-par-groupe.svg)

**Lire sans image.** Les images fictives et les guides entrent dans l’ajustement.
Les centres et admissions passent ensuite par l’adaptateur.
Trois repères F calculent chaque `R/T` ; les deux contrôles C vérifient les résidus.
Le petit encart montre un anneau de fond ; seuls les carrés symbolisant un groupe sont masqués.
Le disque central reste intact.
Ce dessin décrit la chaîne, pas une image produite, un résultat admis ou une capture d’application.

### Compter les bons objets

| Objet | Calcul | Nombre prévu |
|---|---|---:|
| Images | `3` scènes × `8` époques | `24` |
| Profils | `24` images × `5` étoiles | `120` |
| Groupes de mesure | `120` profils × `4` groupes | `480` |
| États de variante | `480` groupes × `5` variantes | `2400` |
| États de recalage | `24` époques × `4` groupes | `96` |

Une époque est une image comparée à la référence dans une scène.
Un groupe de mesure concerne une étoile ; un recalage utilise plusieurs étoiles dans une époque.
Les comptes des chapitres précédents ne sont pas les résultats de ce nouveau banc.

### Comprendre les trois scènes et le défaut volontaire

Chaque image mesure `384 × 384` pixels, avec un fond constant de `8000` ADU.
ADU est l’unité numérique de l’image, sans conversion directe en photons.
Le coefficient de flux intégré vaut `200000` ADU par groupe et étoile.
Ce coefficient n’est pas la somme des seuls pixels échantillonnés.
La scène `A` utilise une largeur gaussienne de `2` pixels, sans bruit ajouté.
Les scènes `B/C` utilisent les largeurs `1.6,2.1,2.8,2.3` pixels dans l’ordre des quatre groupes.
Elles ajoutent un bruit normal d’écart type `250` ADU, avec un tirage complet par image.
Gaussien, ou normal, décrit une forme en cloche ; l’écart type décrit son étalement.
Les images, bruits et réponses précédents ne sont pas réutilisés.
Le générateur indépendant compare les intégrations `32/64`, avec écart maximal `<=0.0001` ADU avant bruit et masque.
L’intégration additionne la lumière sur la surface du pixel ; l’ordre `64` est conservé.

Dans `C/E0`, le groupe `parity_10` de `F2` reçoit un masque dans son anneau de fond seulement.
L’anneau comprend les rayons `16` à `24` pixels autour du guide.
Un masque exclut des pixels ; `NaN` est une valeur indéfinie, pas un zéro.
Le disque central n’est pas masqué.
Masquer tout le disque ferait aussi bloquer des groupes sains par la dilatation historique.
La dilatation élargit la zone exclue autour des pixels concernés.
Le lecteur NPY refuse tout masque ou contenu hors du contrat fixé.

Ce défaut doit rendre le fond insuffisant pour un seul groupe de la référence.
Un primaire refusé conserve quatre variantes non exécutées ; aucun centre n’est inventé.
Le recalage de ce groupe reste indisponible aux huit époques de `C`, sans remplacer la référence.
Les autres groupes restent examinés.
Ces comportements sont des cibles avant calcul, pas des résultats présumés.

Les réponses restent séparées ; toutes les prédictions sont scellées avant leur comparaison.
Pendant la prédiction, le programme ne lit pas les réponses et ne rappelle pas le générateur.

### Reproduire les trois phases, puis lire leurs résultats

**Prérequis.** Utiliser les dépendances de [l’installation](../INSTALL.md) et les sources de cette livraison.
Ouvrir PowerShell à la racine du projet.
Choisir une arborescence neuve sous `local/` ; conserver tout essai antérieur.
Ne pas changer les sources ou dépendances entre les phases.
La génération suit le gel publié des sources, pas le développement.

Chaque phase surveillée garde `600` secondes, un pic inférieur à `4` Gio et plus de `1` Gio de mémoire disponible.
Elle conserve plus de `3` Gio d’espace disque et suit le processus réel de calcul.
Les commandes seules ne remplacent pas cette surveillance extérieure.
Si `prepare` ou `predict` rend `2`, arrêter l’atelier.
Conserver le message et les fichiers partiels.
Pour `compare`, distinguer une cible échouée d’un incident technique avec les champs et le message.

1. Déclarer la racine autorisée de l’atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Cette variable concerne la session et ses processus enfants ; les sorties restent dans son sous-dossier `local/`.

2. Préparer les images fictives dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py prepare local/chaine-groupes-demo/inputs
$LASTEXITCODE
```

**À vérifier.** Une préparation réussie rend `0` et crée `manifest.json`, `specification.json`, `truth.json` et les tableaux dans `arrays/`.
Aucun FITS n’est produit.

3. Mesurer et recaler sans ouvrir les réponses.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py predict local/chaine-groupes-demo/inputs/manifest.json --output local/chaine-groupes-demo/predictions
$LASTEXITCODE
```

**À vérifier.** Une passe complète rend `0` et conserve `predictions.json`, `prediction-seal.json` et les fichiers de progression.
Les refus attendus restent des résultats ; toutes les prédictions doivent être scellées avant comparaison.

4. Comparer les prédictions scellées aux réponses séparées.

```powershell
.\.venv\Scripts\python.exe examples/validate_stellar_parity_pipeline.py compare local/chaine-groupes-demo/inputs/manifest.json --predictions local/chaine-groupes-demo/predictions/predictions.json --output local/chaine-groupes-demo/comparison
$LASTEXITCODE
```

**À vérifier.** Lire `comparison.json` avant d’interpréter le code de retour.
Un bilan complet peut rendre `2` si les cibles échouent.
Si ce fichier manque, conserver le message et les fichiers partiels avant toute lecture.

5. Lire séparément l’exécution, les mesures, les recalages et la portée.

```powershell
$comparaison = Get-Content .\local\chaine-groupes-demo\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object complete, exit_code, synthetic_image_pipeline_targets_passed, synthetic_image_pipeline_qualified, fits_reader_qualified, real_images_authorized | ConvertTo-Json
$comparaison.measurement_counts | Select-Object profiles_total, profiles_accepted, groups_total, groups_accepted, variants_total, variant_states | ConvertTo-Json -Depth 4
$comparaison.registration_state_counts | ConvertTo-Json
$comparaison | Select-Object AB_nonreference_accepted_groups, AB_nonreference_accepted_epochs, AB_true_probe_count, AB_maximum_true_probe_error_pixels, reference_identities | ConvertTo-Json
```

**À vérifier.** Les qualifications FITS et réelle restent `false`.
La qualification synthétique reprend les seules cibles de ce domaine guidé.
Les groupes de mesure ne sont pas les états de recalage.

6. Lire les erreurs et biais par scène et groupe.

```powershell
$comparaison.centre_metrics | ConvertTo-Json -Depth 6
```

**À vérifier.** Chaque groupe de `A/B` est évalué séparément, avec son effectif de centres admis.
Ne pas fusionner ces lignes pour présenter un petit biais global comme une précision physique.

7. Examiner le défaut prévu de C-E0/F2/parity_10.

```powershell
$predictions = Get-Content .\local\chaine-groupes-demo\predictions\predictions.json -Raw | ConvertFrom-Json
$cas = $predictions.results | Where-Object case_id -eq 'C-E0'
$groupe = $cas.profiles.F2.groups | Where-Object group_id -eq 'parity_10'
$groupe | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json
$groupe.cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$cas.registration.groups | Select-Object group_id, accepted, status, reference_identity_by_definition, pixel_pipeline_qualified, real_images_authorized | ConvertTo-Json
$bloque = $cas.registration.groups | Where-Object group_id -eq 'parity_10'
[pscustomobject]@{R_is_null=($null -eq $bloque.R); T_is_null=($null -eq $bloque.T)} | ConvertTo-Json
```

**À vérifier.** Lire le primaire et les quatre variantes attendues non exécutées.
L’indice interne `2` désigne `parity_10` dans l’ordre fixe des quatre groupes.
Lire ensuite le groupe de recalage et ses `R/T` absents.
Les marqueurs limités du parent restent distincts de la qualification synthétique de l’assemblage.



### Résultat du banc d’images fictives reproduit le 16 décembre 2026

L’export propre reprend les sources figées au commit `e4ee982a`.
Ses `773` contenus Git sont vérifiés ; les `16` FITS publics sont exclus de cet export.
La copie propre donne `91` contrôles réussis avant la génération du nouveau réservé.
Un contrôle de lien symbolique est sauté, car ce lien n’est pas disponible dans cet environnement.
L’interpréteur préparé et ses dépendances sont réutilisés, sans installation neuve dans l’export.
Les trois phases surveillées conservent sources et entrées intactes ; les prédictions sont scellées avant les réponses.
Le suivi vise le processus réel de calcul, pas seulement le lanceur Windows.
Les commandes montrent l’interpréteur habituel dans `.venv` ; l’export utilise le chemin de l’interpréteur préparé.
Les mêmes phases et arguments ont été exercés avec ce chemin adapté.

| Scène | Profils admis | Groupes de mesure admis | Variantes admises | Recalages admis | Recalages indisponibles |
|---|---:|---:|---:|---:|---:|
| `A` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `B` | 40 / 40 | 160 / 160 | 800 / 800 | 32 / 32 | 0 |
| `C` | 39 / 40 | 159 / 160 | 795 / 800 | 24 / 32 | 8 |

| Scène / groupe | Centres admis | Erreur maximale, pixel | Norme du biais médian, pixel |
|---|---:|---:|---:|
| `A/parity_00` | 40 | 3.080662e-11 | 0.000000 |
| `A/parity_01` | 40 | 4.823324e-12 | 2.842171e-14 |
| `A/parity_10` | 40 | 4.500327e-11 | 1.421085e-14 |
| `A/parity_11` | 40 | 2.592683e-11 | 0.000000 |
| `B/parity_00` | 40 | 0.085299 | 0.006407 |
| `B/parity_01` | 40 | 0.145114 | 0.014643 |
| `B/parity_10` | 40 | 0.317870 | 0.026101 |
| `B/parity_11` | 40 | 0.191413 | 0.018398 |

Au total, `119/120` profils et `479/480` groupes de mesure sont admis.
Les variantes comprennent `2395` admissions, `1` refus et `4` états non exécutés.
Les recalages comptent `88` admissions et `8` états indisponibles.
Les erreurs de `A/B` sont lues par scène et groupe, sans statistique globale qui mélangerait bruit et absence de bruit.
Les zéros de `A` appartiennent à ce calcul sans bruit ; ils ne représentent pas une incertitude physique nulle.
La notation `e-11`, si présente, signifie multiplier par dix à la puissance moins onze.
Une statistique `null` n’est pas zéro ; une petite valeur n’est pas un biais physique nul.
Les lignes `C` du fichier restent descriptives pour les erreurs de centre ; leurs cibles visent le défaut local et sa propagation.

Hors `E0`, `A/B` comptent `56` recalages admis sur `56` et `14` époques admises sur `14`.
L’erreur maximale de transformation vaut `0.310254` pixel sur `280` sondes vraies inventées.
Cette erreur ne remplace ni les erreurs de centre, ni les résidus des repères ou contrôles.
Les `11` identités `E0` admises sont construites et non indépendantes.
Les refus volontairement introduits ne constituent pas un taux de performance sur observations réelles.

Le bilan indique `complete=true` et `exit_code=0`.
`synthetic_image_pipeline_targets_passed=true` et `synthetic_image_pipeline_qualified=true` décrivent uniquement ce domaine guidé NPY.
Le parent de recalage garde `pixel_pipeline_qualified=false` pour son propre contrat de coordonnées.
Le nouveau pilote évalue l’assemblage sur images fictives ; il ne réécrit pas ce marqueur du parent.
`fits_reader_qualified=false` et `real_images_authorized=false` restent conservés, sans reçu réel.
Rejouer ces réponses maintenant connues ne crée aucune nouvelle réserve indépendante.



### Lire les erreurs, les cibles et les limites

Une erreur de centre compare la mesure à la réponse inventée de son propre groupe.
Une erreur de transformation compare des positions vraies transformées aux positions vraies de référence.
Un résidu est la distance entre un point mesuré transformé et sa référence mesurée.
Ces trois quantités ne doivent pas être confondues.
Le biais médian réunit les médianes des erreurs `x` et `y` ; sa norme donne la longueur de ce vecteur.
Les erreurs et biais restent séparés par scène et groupe.
Une petite statistique mélangée ne signifie pas un biais physique nul.

`E0` réutilise exactement ses propres mesures comme référence.
Les identités admises sont construites, sans contrôle indépendant.
Une référence refusée ne devient pas admise grâce à l’identité.
Les contrôles C restent exclus du calcul ; le marqueur d’extrapolation de `C2` ne crée aucun nouveau seuil.

`complete` décrit l’exécution ; les cibles scientifiques sont un autre état.
Un code `2` peut conserver un bilan complet lorsque les cibles échouent.
`synthetic_image_pipeline_targets_passed` décrit les seules cibles du domaine fictif guidé.
`synthetic_image_pipeline_qualified` reprend ce même verdict limité.
Les marqueurs des parents conservent leur propre portée et ne sont pas remplacés.
`fits_reader_qualified=false` et `real_images_authorized=false` restent explicites ; aucun reçu réel n’est produit.
Un essai complet échoué reste conservé sans réglage pour faire passer les réponses connues.

Ni détection automatique, précision de ciel, horloge UTC, recherche de mobiles ou cause des refus réels n’est qualifiée.
UTC est une référence de temps ; ce banc ne vérifie pas une horloge.
La suite sur copies réelles demande un périmètre et des critères séparés.
Le jalon `T1` et la grande fouille restent ouverts.

**Petite vérification.** Le total de groupes de mesure est-il le total de recalages ? Réponse : non.
Les premiers concernent des étoiles ; les seconds concernent des époques et plusieurs étoiles.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou conformité globale n’est annoncé.


## 79. Vérifier une lecture FITS avant de mesurer un atelier fictif

**But.** Vérifier les cases et valeurs du lecteur, puis suivre les mesures par groupe sur huit fichiers inventés.
Le [guide de l’essai FITS par groupe](ESSAI-FITS-PAR-GROUPE.md) donne les détails du contrat et le dépannage.
La procédure publique utilise uniquement les fichiers créés par `qualify-reader` et `demo`.
Aucun FITS personnel, accès USB ou service astronomique n’est nécessaire.
Les nouveaux résultats réels restent privés ; leur exécution limitée est une opération distincte.
Le parcours accompagné dès 10 ans n’est pas un essai enfant ou un niveau scolaire vérifié.
Le début du secondaire reste un repère de rédaction distinct, sans niveau validé.

### Imaginer une feuille quadrillée dans une enveloppe

Un fichier FITS contient un en-tête et des données.
L’en-tête décrit le fichier ; les données contiennent ici les nombres représentant les pixels.
Avant de mesurer une tache lumineuse, il faut vérifier que la lecture conserve ses cases et ses valeurs.
La prélecture examine la structure avant les pixels.
Le lecteur effectue ensuite une lecture de pixels par pose, en lecture seule.
Astropy applique `BSCALE/BZERO` une seule fois ; le raccord copie ensuite les valeurs en `float64`.
Astropy est une bibliothèque Python d’astronomie ; `float64` représente des nombres à virgule flottante sur 64 bits.

| Convention | Sens |
|---|---|
| `x` | Colonne, avec indices commençant à zéro |
| `y` | Ligne, avec indices commençant à zéro |
| Forme NumPy | `[NAXIS2,NAXIS1]`, lignes puis colonnes |
| Valeur décodée | `BSCALE × valeur stockée + BZERO`, sans seconde application |

Il n’y a ni retournement, transposition, interpolation, rotation ou conversion de couleur.
Transposer échange lignes et colonnes ; dématricer reconstruit une image couleur depuis une mosaïque.
Le raccord n’exécute aucun dématriçage.
Les parités utilisent les indices natifs, pas une orientation physique déduite de l’en-tête.

![Schéma fictif : quatre contrôles du lecteur, lecture native, atelier ouvert et groupes séparés ; résultats réels privés](images/essai-fits-par-groupe.svg)

**Lire sans image.** Les quatre contrôles vérifient entier signé, entier avec échelle, flottant et entier non signé.
La lecture garde `x=colonne`, `y=ligne` et applique l’échelle une fois.
L’atelier fournit ensuite huit FITS fictifs et des guides.
Chaque étoile conserve quatre centres ; chaque pose conserve quatre recalages séparés.
La branche réelle ne montre aucun résultat ; son statut public reste séparé de son bilan privé.
Ce dessin est explicatif, sans photo ou capture d’application inventée.

### Distinguer les preuves avant de commencer

Le bilan du chapitre 78 conserve son domaine guidé NPY fictif.
NPY est un format NumPy stockant un tableau de nombres ; son bilan ne devient pas un reçu réel.
Le nouveau rapport du lecteur vérifie quatre cas FITS avec les sources et dépendances courantes.
Le plan de l’atelier décrit les fichiers, leurs empreintes, les guides et les rôles.
Une empreinte est un code calculé sur les octets pour contrôler leur conservation.
Ces trois preuves restent distinctes et doivent être intactes.
L’autorisation limitée d’un essai sur copies réelles ne modifie pas cette distinction.

Les quatre contrôles du lecteur ont `64` lignes et `80` colonnes.
Le motif asymétrique `3*x+181*y-5000` distingue lignes et colonnes.
Avec l’échelle `(1,0)`, il reste inchangé ; avec `(2,100)`, il devient deux fois le motif plus `100`.
Le contrôle flottant utilise `3*x+181*y+0.125`.
Le contrôle non signé sur 16 bits utilise `3*x+181*y+32768`, sans appliquer le décalage une deuxième fois.
Les valeurs choisies sont exactement représentables ; les dimensions, axes, parités et descripteurs doivent rester cohérents.
Un descripteur rassemble les renseignements de structure utilisés pour vérifier la lecture.
Ces contrôles logiciels ne qualifient pas toutes les variantes FITS ou la physique d’un instrument.

### Comprendre l’atelier ouvert et ses comptes

`demo` crée huit FITS fictifs de `288 × 288` pixels, avec cinq étoiles et des guides fournis.
Un guide est une position de départ fixée avant l’ajustement.
Le fond vaut `7000` ADU ; ADU est l’unité numérique de l’image, sans conversion directe en photons.
Le coefficient de flux intégré vaut `230000` ADU, distinct de la somme des seuls pixels échantillonnés.
La largeur gaussienne vaut `2.2` pixels et le bruit normal a un écart type de `150` ADU.
Gaussien, ou normal, décrit une forme en cloche ; l’écart type décrit son étalement.
La recette emploie une intégrale par `erf`, une fonction mathématique, indépendante du modèle de production.
Cet exemple est ouvert, pas un nouveau réservé indépendant.
Ses résultats doivent être mesurés ; aucune admission n’est présumée.

| Objet du périmètre | Calcul | Nombre prévu |
|---|---|---:|
| Poses | `8` fichiers | `8` |
| Profils | `8 × 5` étoiles | `40` |
| Groupes de mesure | `40 × 4` | `160` |
| États de variante | `160 × 5` | `800` |
| États de recalage | `8 × 4` | `32` |

Ces nombres décrivent la taille du traitement, pas le nombre de résultats admis.
Un profil décrit une étoile dans une pose.
Chaque profil contient quatre groupes, nommés `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Ils regroupent les indices pairs ou impairs de ligne et de colonne ; ils ne démontrent aucune couleur physique.
Chaque groupe garde son centre, sa forme et cinq variantes de vérification.
Un état non exécuté n’est pas une mesure nulle.

Les fonctions parentales restent figées : mesure, adaptation des groupes, puis recalage.
Les trois repères `F1/F2/F3` calculent chaque rotation et déplacement `R/T`.
Les contrôles `C1/C2` le vérifient sans participer au calcul.
Un recalage rapproche des coordonnées sans changer leur échelle.
Il exige un triangle de hauteur `>=20` pixels, un RMS `<=1.5` pixel et chaque contrôle `<=1.5` pixel.
RMS est la racine de la moyenne des carrés des résidus des repères.
Un résidu est la distance entre un point transformé et sa référence.
Chaque groupe garde son propre `R/T`, sans moyenne entre groupes.
Le centroïde des trois repères reste une moyenne interne au groupe, sans point global entre groupes.

Un alias est un autre nom pour une même mesure.
La table des alias du plan conserve les guides et les rôles historiques, sans choisir de remplaçant.
Le raccord ne modifie pas les variables globales des parents pour changer leurs étiquettes.
Une référence refusée bloque son groupe aux huit époques, sans remplacement après résultat.
`E0` réutilise ses propres mesures ; son identité est construite, sans contrôle indépendant.
L’extrapolation d’un contrôle est un marqueur descriptif, pas un nouveau seuil.

### Exécuter les trois phases sur des fichiers fictifs

**Conditions.** Ouvrir PowerShell à la racine du projet, avec l’interpréteur préparé et ses dépendances.
Le [chapitre 78](TUTORIEL.md#78-vérifier-ensemble-les-mesures-et-le-recalage-sur-des-images-inventées) décrit le bilan NPY requis.
Utiliser un bilan complet, positif et lié aux mêmes parents et dépendances.
Ce bilan ne devient pas un reçu autorisant des images réelles.
Choisir des sorties neuves ; conserver les essais précédents.
Geler les sources avant de créer les contrôles ou l’atelier.
Ne pas changer les sources, dépendances, guides ou seuils entre les phases.

Une surveillance extérieure suit le processus réel de calcul, pas seulement son lanceur Windows.
Chaque phase est limitée à `600` secondes, avec un pic inférieur à `4` Gio et plus de `1` Gio de RAM disponible.
Les contrôles S1 exigent aussi au moins `3` Gio + `512` Mio d’espace disque libre.
La mémoire disponible doit couvrir l’estimation S1 plus `1` Gio.
Les commandes ci-dessous ne remplacent pas cette surveillance.
Si une limite ou un contrôle technique échoue, arrêter et conserver l’incident.

1. Déclarer la racine autorisée de l’atelier.

```powershell
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
```

**À vérifier.** Les sorties de cette session restent sous `local/`, dans des dossiers nouveaux.

2. Vérifier les quatre cas fictifs du lecteur.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py qualify-reader local/fits-par-groupe-demo/reader
$LASTEXITCODE
```

**À vérifier.** Un contrôle complet rend `0` et crée `reader-report.json` dans la sortie indiquée.
Si le code vaut `2`, arrêter avant `demo` et garder le message ainsi que les fichiers partiels.

3. Créer l’atelier ouvert dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py demo local/fits-par-groupe-demo/demo
$LASTEXITCODE
```

**À vérifier.** Une génération complète rend `0` et crée `plan.json` avec les huit FITS fictifs et leurs guides.
Ces images ne contiennent aucune observation réelle.

4. Mesurer l’atelier avec les deux preuves distinctes.

```powershell
.\.venv\Scripts\python.exe examples/measure_stellar_parity_fits.py measure local/fits-par-groupe-demo/demo/plan.json --reader-report local/fits-par-groupe-demo/reader/reader-report.json --qualification local/chaine-groupes-demo/comparison/comparison.json --output local/fits-par-groupe-demo/measurement
$LASTEXITCODE
```

**À vérifier.** Une exécution complète rend `0` et produit `measurement.json` dans la sortie indiquée.
Lire ses refus scientifiques ; le code `0` ne signifie pas que chaque groupe est admis.
Un code `2` signale un incident technique ou une sortie incomplète ; conserver les preuves et arrêter.

5. Lire le bilan des quatre contrôles du lecteur.

```powershell
$lecture = Get-Content .\local\fits-par-groupe-demo\reader\reader-report.json -Raw | ConvertFrom-Json
$lecture | Select-Object complete, reader_contract_passed, exit_code, sources_unchanged | ConvertTo-Json
$lecture.fixtures | Select-Object name, passed, inputs_unchanged, parity_checks | ConvertTo-Json -Depth 4
```

**À vérifier.** Les quatre cas et leurs parités doivent passer ; la portée reste celle des motifs fictifs décrits.

6. Lire l’exécution et les quantités réellement produites.

```powershell
$mesure = Get-Content .\local\fits-par-groupe-demo\measurement\measurement.json -Raw | ConvertFrom-Json
$mesure | Select-Object complete, execution_complete, products_valid, exit_code, input_kind, inputs_unchanged, sources_unchanged, evidence_unchanged | ConvertTo-Json
$mesure.actual_counts | ConvertTo-Json
$mesure | Select-Object common_centre_defined, global_transform_defined, reference_identity_independent, real_scientific_qualification, identities_confirmed, motion_validated | ConvertTo-Json
```

**À vérifier.** Distinguer les quantités produites des admissions ; les marqueurs de qualification scientifique réelle restent `false`.

7. Examiner un profil et les recalages de référence.

```powershell
$pose = $mesure.frames | Where-Object epoch -eq 0
$pose.profiles.F1.groups | Select-Object group_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.profiles.F1.groups[0].cases | Select-Object case_id, accepted, status, refusal_reasons | ConvertTo-Json -Depth 4
$pose.registration.groups | Select-Object group_id, accepted, status, refusal_reasons, reference_identity_by_definition, independent_control_test_performed | ConvertTo-Json -Depth 4
```

**À vérifier.** Les groupes restent séparés ; une identité `E0` construite n’est pas un contrôle indépendant.
Pour un refus, lire les raisons de son groupe et de ses variantes.
Ne pas remplacer un état non exécuté par zéro.

#### Résultats fictifs vérifiés le 16 décembre 2026

Les sources stabilisées `0baa5b93` ont été publiées avant les trois phases.
L’export propre vérifie `778` contenus Git ; il exclut les `16` FITS publics historiques.
Les tests ciblés donnent `36` réussites ; la copie propre donne `127` réussites et un contrôle sauté.
Ce contrôle nécessite un lien symbolique indisponible dans cet environnement Windows.
Ces contrôles utilisent des données fictives ; aucun test d’inventaire ne devient une validation scientifique.
Les trois phases surveillées rendent `0`, avec sources, entrées et preuves conservées.
Le suivi vise le vrai processus de calcul ; les commandes seules ne fournissent pas cette garde.
Les exemples utilisent l’interpréteur de `.venv` ; l’export propre utilise son chemin préparé avec les mêmes phases et arguments.

| Contrôle ou résultat fictif | Bilan constaté |
|---|---:|
| Cas du lecteur admis | `4 / 4` |
| Vérifications de parité du lecteur admises | `16 / 16` |
| Poses traitées | `8 / 8` |
| Profils admis | `40 / 40` |
| Groupes de mesure admis | `160 / 160` |
| Variantes admises | `800 / 800` |
| Recalages de groupe admis, dont référence | `32 / 32` |
| Identités de référence `E0` construites | `4`, sans contrôle indépendant |

Le rapport indique `input_kind="synthetic"`, `complete=true`, `execution_complete=true`, `products_valid=true` et `exit_code=0`.
`inputs_unchanged`, `sources_unchanged` et `evidence_unchanged` sont `true`.
Les `32` recalages comprennent `28` états hors `E0` et les `4` identités construites.
Aucun centre commun, transformation globale, identité confirmée ou mouvement validé n’est produit.
`real_scientific_qualification=false` reste explicite.
Ces admissions sur atelier ouvert ne prouvent ni précision instrumentale, ni performance sur observations réelles.
Les réponses connues ne créent pas un nouveau réservé indépendant.

Une pause de ressources a précédé les contrôles ; l’exécution a repris après rétablissement d’espace disponible.
Deux incidents du lanceur privé sont conservés localement.
Leurs corrections concernent les dossiers de sortie et la liste exacte des fichiers surveillés.
Aucun moteur ou seuil n’a changé.

**Statut public de l’essai limité réel.** L’essai autorisé est exécuté et complet.
Les sources, copies et preuves sont intactes.
Le bilan, les refus et les nouvelles vignettes restent privés.
Aucune qualification scientifique réelle, identité ou mouvement n’est établi.
Le jalon `T1` reste ouvert.






### Arrêter sur incident et lire les limites

Si `qualify-reader`, `demo` ou `measure` rend `2`, arrêter l’atelier et conserver le message et les fichiers partiels.
Un incident technique invalide les produits.
Les poses restantes conservent leur raison de non-traitement, sans faux profil ajouté.
Un bilan complet peut rendre `0` avec des refus scientifiques.
Le code `0` ne garantit donc ni admission de tous les profils, ni qualification physique.
Lire les causes et les états de chaque groupe avant d’interpréter le bilan.
Ne pas changer les guides, la référence ou les seuils pour améliorer le résultat.

La procédure et les résultats de l’atelier fictif sont publics.
Les nouveaux nombres d’admission réels, vignettes, en-têtes, coordonnées et chemins personnels restent privés.
Le bilan public de l’exécution limitée réelle reste un statut autorisé, avec résultats privés.
Les anciennes exceptions de fichiers publics ne publient pas ces nouveaux produits.

Les résidus sont des contrôles internes, pas des erreurs absolues sur le ciel.
Les heures restent déclarées ; UTC, le milieu d’exposition et la vitesse ne sont pas qualifiés.
UTC est une référence de temps ; une heure déclarée ne prouve pas une horloge qualifiée.
Aucune identité, nouvelle candidature, comète, trajectoire, WCS ou photométrie n’est qualifiée.
WCS relie les pixels au ciel ; la photométrie mesure la lumière.
Le jalon `T1` et la grande fouille restent ouverts.

**Petite vérification.** Un bilan complet de code `0` signifie-t-il que chaque groupe est admis ? Réponse : non.
Un refus scientifique reste un résultat utile, distinct d’un incident technique.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou conformité globale n’est annoncé.

## 80. Expliquer un refus sans refaire la mesure

**But.** Comprendre les décisions d’un rapport conservé, sans ouvrir d’image ou relancer un ajustement.
Le [guide des refus par groupe](EXPLIQUER-REFUS-PAR-GROUPE.md) détaille le contrat et le dépannage.
L’exercice public écrit des états JSON fictifs ; il ne crée aucun pixel et ne mesure aucune étoile.
JSON est un format de texte organisant des valeurs et des listes.
Aucun FITS, NPY, accès USB ou service astronomique n’est nécessaire.
Le parcours accompagné dès 10 ans reste un objectif, sans essai enfant ou niveau scolaire vérifié.
Le repère du début du secondaire est distinct.

### Imaginer un carnet avec huit feuilles

Imagine huit feuilles nommées `E0` à `E7`.
Chacune porte cinq repères, répartis en quatre groupes de mesure séparés.
Chaque groupe contient une variante primaire et quatre sensibilités déjà prévues.
Une sensibilité vérifie une autre configuration ; ici, nous relisons seulement son état.

Trois repères `F1/F2/F3` servent au calcul du recalage.
Deux contrôles `C1/C2` le vérifient sans participer au calcul.
Le recalage rapproche des coordonnées avec une rotation `R` et un déplacement `T` propres à chaque groupe.
Il ne crée aucun centre commun ou déplacement global entre groupes.

Si une fiche obligatoire est refusée dans la référence `E0`, les huit recalages de son groupe deviennent indisponibles.
Un contrôle de référence obligatoire peut aussi bloquer ces huit états.
Un refus de contrôle à une époque ultérieure reste distinct de cette propagation.

![Schéma fictif : deux groupes bloqués par la référence et un autre recalage refusé par un contrôle tardif](images/expliquer-refus-par-groupe.svg)

**Lire sans image.** `E0/F2/parity_01` porte une incertitude déclarée de `0.8` pixel ; la borne conservée est `0.5` pixel.
Ses quatre sensibilités non exécutées ne sont pas quatre nouvelles causes primaires.
`E0/C2/parity_00/radius_14` porte une distance déclarée de `0.9` pixel ; la borne est `0.5` pixel.
Ces deux références bloquent chacune huit recalages, sans `R/T`.
Enfin, `E5/parity_11/C1` porte un résidu déclaré de `2.4` pixels ; la borne est `1.5` pixel.
Il refuse un autre recalage, sans bloquer les huit époques de ce groupe.
Ce dessin explique la recette fictive ; il ne représente aucune observation réelle.

### Lire une valeur sans inventer une nouvelle décision

Une valeur, une borne et une décision sont trois renseignements distincts.
La décision enregistrée fait autorité ; un nombre sous une borne ne démontre pas l’admission.
Une valeur absente reste absente, jamais zéro.
Les seuils restent figés : `0.5` pixel pour l’incertitude formelle et la distance de sensibilité.
Le proxy de résidu pondéré garde la borne `5`, sans unité pixel.
Le résidu de contrôle du recalage garde la borne `1.5` pixel.
Un proxy est un indicateur ; il ne mesure pas une erreur absolue sur le ciel.

Une raison inconnue reste « non mappée », avec son texte exact.
Le diagnostic ne devine ni cause physique ni correctif.
Une identité `E0` admise reste construite par définition, sans contrôle indépendant.
Le marqueur d’extrapolation reste descriptif, sans nouveau seuil.
Aucune covariance entre groupes ou incertitude absolue n’est déduite.

### Refaire les deux phases sans image

**Conditions.** Ouvrir PowerShell à la racine du projet, avec l’interpréteur `.venv` préparé.
Le nouvel outil utilise uniquement la bibliothèque standard Python.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse.
Garder les sources intactes ; l’ancien atelier FITS n’est pas un préalable.

Une surveillance extérieure suit le vrai processus Python pendant chaque phase.
La limite est `600` secondes, avec pic inférieur à `4` Gio et plus de `1` Gio de RAM disponible.
Garder plus de `3` Gio d’espace disque libre ; arrêter sur incident et conserver les preuves.
Les commandes seules ne fournissent pas cette surveillance.

1. Créer l’exemple déclaré dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py demo local/refus-par-groupe-demo/fixture
$LASTEXITCODE
```

**À vérifier.** La création complète rend `0` et écrit `fixture.json`.
Son schéma est `gar-stellar-parity-refusal-fixture-1`, explicitement sans pixels ou ajustement.

2. Calculer l’empreinte du seul rapport choisi.

```powershell
$empreinte = (Get-FileHash .\local\refus-par-groupe-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux représentant les octets du fichier.

3. Diagnostiquer ce rapport vers une autre sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py diagnose local/refus-par-groupe-demo/fixture/fixture.json --expected-sha $empreinte --output local/refus-par-groupe-demo/diagnostic
$LASTEXITCODE
```

**À vérifier.** Le diagnostic complet rend `0` et crée `diagnosis.json`, `report.md` bilingue et `reasons.svg`.
Les refus sont conservés ; `0` ne signifie pas que toutes les mesures sont admises.
Un code `2` signale un incident technique ; conserver son message et les fichiers partiels.
Le diagnostic ne suit aucun chemin d’image, plan, figure ou preuve inscrit dans le rapport.

4. Lire les objets comptés et leurs états.

```powershell
$diagnostic = Get-Content .\local\refus-par-groupe-demo\diagnostic\diagnosis.json -Raw | ConvertFrom-Json
$diagnostic.counts | ConvertTo-Json
Get-Content .\local\refus-par-groupe-demo\diagnostic\report.md
```

**À vérifier.** Séparer les objets traités, les admissions, les refus et les états non exécutés.

### Compter les conséquences de l’exemple déclaré

| Objet ou état fictif prévu | Nombre |
|---|---:|
| Époques / profils / groupes de mesure | `8 / 40 / 160` |
| États de variante | `800` |
| Variantes admises / refusées / non exécutées | `794 / 2 / 4` |
| Groupes de mesure admis / refusés | `158 / 2` |
| Profils admis / refusés | `38 / 2` |
| Recalages admis / indisponibles / refusés | `15 / 16 / 1` |
| Identités `E0` construites parmi les admissions | `2`, sans contrôle indépendant |

Les `16` indisponibilités héritées viennent de deux groupes de référence, bloqués chacun aux huit époques.
Elles ne sont pas `16` nouvelles causes primaires ou physiques.
Les quatre sensibilités non exécutées restent des états distincts d’un refus mesuré.
Cet exemple public diffère du rapport réel privé ; ses comptes ne décrivent aucune observation réelle.

### Résultat JSON vérifié le 16 décembre 2026

Les sources stabilisées `89ad27cc` ont été publiées avant l’exécution.
L’export propre vérifie `783` contenus Git, sans les `16` FITS publics historiques.
Les tests ciblés donnent `17` réussites et un contrôle sauté, dans le travail courant et l’export propre.
Le contrôle sauté exige un lien symbolique indisponible dans cet environnement Windows.
Il ne devient pas une réussite présumée.

Les deux phases JSON rendent `0` ; leurs comptes correspondent exactement au tableau ci-dessus.
Les lectures PowerShell des sorties publiques ont été vérifiées.
L’export propre utilise son interpréteur préparé, avec les mêmes sous-commandes et arguments.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `recorded_decisions_authoritative` valent `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed` et `embedded_paths_followed` valent `false`.
Les sources et le rapport sont intacts ; aucun critère d’admission n’est réévalué.
Les deux groupes bloqués gardent `R/T` absents aux huit époques.
Les deux identités `E0` admises restent construites, sans contrôle indépendant.
L’ancien rapport d’atelier fictif S2D-10 a aussi été diagnostiqué sans refus enregistré, sans répéter ses calculs.
Ces contrôles JSON ne mesurent aucune performance sur images ou observations réelles.

**Statut public du diagnostic réel.** Le diagnostic autorisé du JSON conservé est exécuté et complet.
La fidélité des états et les empreintes intactes ont été vérifiées.
Les nouveaux détails, valeurs et graphiques réels restent privés.
Aucune cause physique, correction instrumentale ou qualification scientifique nouvelle n’est établie.

### Conserver les limites et les inconnues

Le diagnostic explique une règle du logiciel ; il ne répare ni modèle ni instrument.
Il ne change aucun seuil, guide, référence, moteur ou résultat historique.
Un rapport incomplet, invalidé ou incohérent est refusé, avec un incident explicite.
Les nouvelles valeurs, coordonnées, raisons détaillées et figures réelles restent privées dans `local/` ignoré.
Seuls l’exemple fictif et le statut générique autorisé sont publics.

Aucune nouvelle mesure, recherche de mobile, identité, trajectoire ou qualification UTC n’est produite.
UTC est une référence de temps ; une heure déclarée n’établit pas une horloge qualifiée.
`T1` et la fouille générale restent ouverts.
Aucun audit d’accessibilité, conformité WCAG, niveau scolaire vérifié ou essai débutant n’est annoncé.

**Petite vérification.** Une valeur absente vaut-elle zéro ? Non.
Un contrôle de référence obligatoire refusé peut-il bloquer tout son groupe aux huit époques ? Oui.
Ces conséquences prouvent-elles leur cause physique ? Non.

## 81. Préparer une hypothèse avant de lancer un essai

**But.** Préparer des comparaisons pour comprendre les blocages de T1, sans effectuer une nouvelle mesure.
Cette étape fournit seulement un protocole ; les essais H1 à H5 restent `not_executed`, soit « non exécuté ».
La version applicative reste `0.17.0-alpha.16` et son équivalent de paquet reste `0.17.0a16`.
Aucune commande `gar` ne change.

Le [guide illustré](PREPARER-HYPOTHESES-T1.md) explique le parcours dès 10 ans avec accompagnement.
Le [protocole détaillé](PROTOCOLE-HYPOTHESES-T1.md) fixe les grilles, témoins, critères et conditions d’arrêt.
Ces documents suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md), sans annoncer une conformité ou un essai débutant réalisé.

### Séparer observation, règle et hypothèse

Une observation enregistrée décrit ce que contient un rapport.
Une règle explique comment le logiciel refuse une valeur ou un groupe.
Une hypothèse propose un mécanisme à comparer ; elle doit prévoir des résultats compatibles, contraires et indécidables.
Une explication de refus ne démontre pas une cause physique.

**Exemple de papier entièrement fictif.** Une carte déclare `9 mm`, pour une règle limite de `7 mm`.
Ce refus ne prouve pas que la règle graduée était inclinée.
Une lecture inchangée serait contraire à cette prédiction ; une graduation illisible rendrait la comparaison indécidable.
Ces nombres ne décrivent ni T1 ni un essai réalisé ici.

![Schéma conceptuel bilingue : déclaration, règle, hypothèse, plan et trois issues possibles ; H1 à H5 non exécutées](images/hypotheses-t1.svg)

**Lire sans image.** La carte fictive déclare `9 mm`, au-delà d’une limite fictive de `7 mm`.
Le dessin distingue cette déclaration, la règle de refus et une hypothèse possible.
Un plan précède l’essai, avec une seule intervention par comparaison et des témoins.
Il conserve trois issues : compatible, contraire et indécidable dans le domaine étudié.
La dernière case indique « préparé, non exécuté » pour H1 à H5.
Ce schéma ne montre aucune observation ou capture d’application.

### Préparer cinq questions distinctes

| ID | Question préparée | Limite à conserver |
|---|---|---|
| H1 | Le point de départ numérique influence-t-il le résultat ? | Garder guide, fenêtre, masque, poids et bornes fixes ; ne pas choisir le meilleur départ. |
| H2 | Le centre est-il peu contraint, avec forme et fond couplés ? | Réoptimiser les paramètres de nuisance depuis la même base ; vérifier le déplacement nul. |
| H3 | Le proxy scalaire de bruit change-t-il la covariance formelle ? | Examiner la branche algébrique et son plancher résiduel ; une baisse seule ne prouve rien. |
| H4 | Un masque ou une asymétrie changent-ils le résultat ? | Comparer un facteur à la fois dans la matrice appariée ; conserver le centre de la composante principale. |
| H5 | La géométrie amplifie-t-elle un écart au contrôle ? | L’enveloppe préparée est diagnostique, sans valeur d’erreur instrumentale ou cause réelle établie. |

Un témoin est un cas de comparaison fixé avant l’essai.
Les cinq hypothèses peuvent coexister ; une petite grille ne donne aucune probabilité de cause.
Les bornes historiques restent `0.5 pixel` pour l’incertitude formelle et la sensibilité, `5` pour le proxy de résidu pondéré.
Le contrôle du recalage conserve `1.5 pixel` ; les autres critères restent intacts.
Les tolérances diagnostiques `1e-3 pixel` et `1e-6` d’objectif relatif ne remplacent aucune borne d’admission.
L’objectif relatif vaut `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))` ; tout désaccord doit être rapporté avant interprétation.

Le banc futur prévoit `72` images de base de `81×81` pixels, avec `8` conditions et `8` réalisations bruitées par condition.
Il comprend aussi un témoin sans bruit par condition.
Les graines PCG64 suivent `2026121612 + 100*c + r`, pour `c=0..7` et `r=0..7`.
H4 prévoit `32` cellules sur quatre bases, dont `28` dérivés supplémentaires ; aucune image n’est créée ici.
Les quatre états de masque sont croisés avec deux états d’asymétrie, avec comparaisons appariées à un seul facteur.
La dilatation `3×3` concerne le masque natif complet, avant sélection de parité ; elle peut retirer des voisins d’un autre groupe.
Son effet seul ne prouve ni saturation ni mélange de sources.

### Lire seulement le protocole public

**Conditions.** Ouvrir PowerShell à la racine du projet.
Ces commandes lisent uniquement le JSON public ; elles ne suivent aucun chemin qu’il contient.
Elles ne génèrent pas d’image et ne lancent aucun ajustement.
Aucun Python, FITS, NPY, USB ou catalogue astronomique n’est nécessaire.

1. Charger le protocole.

```powershell
$protocole = Get-Content .\docs\protocols\t1-hypotheses.json -Raw | ConvertFrom-Json
```

**À vérifier.** La lecture termine sans erreur ; un document lisible ne constitue pas une preuve scientifique.

2. Lire son statut et ses versions.

```powershell
$protocole | Select-Object schema, schema_version, status, application_version, experiments_executed, synthetic_images_generated | ConvertTo-Json
```

**À vérifier.** Le schéma vaut `gar-t1-hypotheses-protocol`, avec version documentaire `1.0` et version applicative `0.17.0-alpha.16`.
`status` vaut `not_executed`, `experiments_executed` vaut `false` et `synthetic_images_generated` vaut `0`.
Ce sont des déclarations préparatoires, sans résultats d’expériences.

3. Lire les hypothèses et leurs statuts.

```powershell
$protocole.hypotheses | Select-Object id, status | Format-Table -AutoSize
```

**À vérifier.** Exactement `H1`, `H2`, `H3`, `H4`, `H5` apparaissent, tous non exécutés.

4. Lire le banc, les interventions et les conditions de passage.

```powershell
$protocole.common_bank | ConvertTo-Json -Depth 12
$protocole.hypotheses | ConvertTo-Json -Depth 20
$protocole.numerical_comparison | ConvertTo-Json -Depth 8
$protocole.execution_gates | ConvertTo-Json -Depth 12
```

**À vérifier.** Distinguer les `72` bases prévues, les `28` dérivés H4 supplémentaires et les `0` images générées.
Comparer le contenu au protocole détaillé avant tout lot d’exécution séparément autorisé.

### Conserver les inconnues et les refus

Si le fichier manque, vérifier la racine et le chemin exact ; ne pas chercher une observation de remplacement.
Si un champ manque ou diffère, conserver le message et demander une revue du protocole.
Un champ absent ne vaut jamais zéro.
Un contrôle non concluant conduit à « indécidable dans ce domaine », avec ses limites.

Aucune étoile, référence, guide, rôle, alias ou décision historique n’est remplacé.
Aucun seuil n’est ajusté pour faire accepter un refus.
Une future exécution aura son propre plan avant les résultats, avec tous les témoins et incidents conservés.
Les détails réels restent privés ; le statut public de cette étape est uniquement « préparé ».
Cette préparation ne qualifie ni UTC, orientation physique, identité, mobilité ou cause instrumentale.
T1, la fouille générale, la photométrie et les soumissions restent des travaux distincts.

**Petite vérification.** Une règle explique une décision ; elle ne démontre pas une cause.
Un résultat contraire doit rester visible.
`not_executed` ne signifie ni réussite ni échec de l’essai : il signifie qu’il n’a pas été exécuté.

### Contrôles documentaires du 16 décembre 2026

Les quatre lectures PowerShell ci-dessus ont été exécutées sur le protocole public.
Elles retrouvent H1 à H5 non exécutées, `false` pour les expériences, `0` image générée et `72` bases prévues.
Les commandes FR/EN sont identiques ; les préfixes des 80 chapitres précédents sont conservés octet par octet.
Le XML du SVG a été lu et son rendu local de `760×1280` pixels examiné, sans texte coupé.
Une colonne locale de `380` pixels garde la description lisible quand l’image rétrécit.
Le premier cadrage étroit coupait le contenu ; la colonne explicite corrige le rendu de contrôle.
Les contrastes du texte du SVG valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les traces restent dans `local/s2d12-control/docs/` ; ces vérifications documentaires ne sont pas des expériences scientifiques.
La revue ne constitue ni essai clavier du lecteur GitHub, ni audit global, ni essai débutant.

## 82. Lire une branche de bruit sans refaire un ajustement

**But.** Expliquer une formule de covariance depuis les nombres enregistrés, sans recalculer les mesures ou leurs admissions.
Le périmètre correspond à `0.17.0-alpha.17` ; son équivalent de paquet est `0.17.0a17`.
Le [guide illustré](BRANCHES-BRUIT-T1.md) fournit le parcours complet.
Cette étape examine G1 et l’algèbre de H3 du [protocole préparé](PROTOCOLE-HYPOTHESES-T1.md#7-h3--distinguer-proxy-et-plancher-résiduel).
Elle ne valide pas expérimentalement H3 sur des images.
Les autres hypothèses et les expériences sur pixels attendent leurs lots distincts.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire vérifié n’est annoncé.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).

### Comprendre le plancher avant les commandes

Un proxy est un indicateur de remplacement ; ici, `s` représente un bruit positif en ADU.
ADU désigne l’unité des valeurs numériques d’une image.
`RSS` est la somme des carrés des résidus pondérés, sans unité.
Un résidu est un écart entre le modèle et une donnée.
`nu` représente les degrés de liberté, positifs ; le ratio enregistré `r` doit correspondre à `RSS/nu`.
La covariance décrit les incertitudes formelles et leurs liens dans un modèle.
Une erreur type est la racine carrée d’une variance, située sur sa diagonale.
Elle ne garantit pas une erreur absolue sur le ciel.

Pour les facteurs de bruit `f=0.5,1,2`, la prédiction conditionnelle est :

```text
K(f,r) = max(f²,r) / max(1,r)
facteur d’erreur type = sqrt(K(f,r))
```

`max` choisit le plus grand nombre ; `sqrt` signifie racine carrée.
Cette formule suppose les mêmes pixels, optimum, Jacobien et bornes, avec le même ensemble de bornes actives.
Le Jacobien décrit comment les prédictions changent lorsque les paramètres changent.
Un optimum est un point retenu par l’ajustement ; l’audit ne le recalcule pas et ne vérifie pas sa fixité.

![Schéma fictif bilingue : branches proxy, frontière et plancher ; facteurs conditionnels de covariance et d’erreur type](images/branches-bruit-t1.svg)

**Lire sans image.** Les colonnes suivent `f=0.5,1,2`.
Pour le ratio fictif déclaré `r=0.0625`, la covariance est multipliée par `0.25,1,4`, et l’erreur type par `0.5,1,2`.
À la frontière exacte `r=1`, les listes deviennent `1,1,4` et `1,1,2`.
Au plancher `r=4`, les deux listes valent `1,1,1`.
Ces nombres proviennent de la formule déclarée, sans ajustement ou mesure d’image.
Les branches portent des libellés ; aucune conclusion ne dépend d’une couleur.

| Ratio enregistré | Branche | Sens |
|---|---|---|
| `r<1` | `proxy` | Le proxy domine à la base ; le plancher peut limiter sa diminution. |
| `r=1` | `boundary` | La valeur est exactement à la frontière, sans tolérance de reclassement. |
| `r>1` | `residual_floor` | Le plancher domine à la base ; augmenter le facteur peut changer de branche. |

L’audit vérifie `abs(r-RSS/nu)/max(1,abs(r),abs(RSS/nu)) <= 1e-9`.
Cette tolérance concerne la cohérence des nombres, jamais le reclassement de la branche.
Il examine séparément convergence, rang, conditionnement, présence de covariance et bornes.
Leurs états restent `met`, `not_met` ou `unknown`, soit satisfait, non satisfait ou inconnu.
Une formule calculable ne suffit pas à démontrer une covariance valide ou une cause physique.
La branche reste classée indépendamment des prérequis ; `prediction_applicability` signale leur état enregistré.
Les libellés sont `recorded_prerequisites_met`, `not_met` et `unknown`.
Si ces conditions manquent ou échouent, les facteurs restent des expressions formelles conditionnelles.

### Préparer l’exercice JSON fictif

**Conditions.** Ouvrir PowerShell à la racine, avec l’interpréteur `.venv` préparé.
L’outil séparé `examples/audit_stellar_noise_branches.py` utilise seulement la bibliothèque standard.
Aucune commande `gar` n’est ajoutée.
Choisir deux sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; garder les anciennes sorties.
Aucun FITS, NPY, pixel, USB ou catalogue n’est nécessaire.
L’outil lit le seul rapport nommé et ne suit aucun chemin inscrit dans celui-ci.

Une surveillance extérieure suit le vrai processus : limite `600` secondes, pic mémoire inférieur à `4` Gio.
Avant chaque phase, garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Ces commandes ne remplacent pas cette surveillance ; ces budgets ne mesurent aucune performance sur images.

1. Créer les états fictifs déclarés.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py demo local/branches-bruit-demo/fixture
$LASTEXITCODE
```

**À vérifier.** Une création complète rend `0` et écrit `fixture.json`.
La recette fixe le cycle `r=0.0625/1/4`, `s=8 ADU`, `nu=100` et une dimension `9`, ou `7` pour le fond constant.
Ces valeurs enrichissent des états fictifs ; elles ne résultent pas d’un nouvel ajustement.

2. Calculer l’empreinte du seul fichier choisi.

```powershell
$empreinte = (Get-FileHash .\local\branches-bruit-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Auditer ce JSON dans une autre sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_noise_branches.py audit local/branches-bruit-demo/fixture/fixture.json --expected-sha $empreinte --output local/branches-bruit-demo/audit
$LASTEXITCODE
```

**À vérifier.** Un audit complet rend `0` et écrit `audit.json`, `report.md` bilingue et `branches.svg`.
Un code `2` signale un incident technique ; conserver son message et les produits partiels.
Le code `0` signifie audit complet, sans admission générale ou qualification scientifique.

4. Lire les garanties et les comptes conservés.

```powershell
$audit = Get-Content .\local\branches-bruit-demo\audit\audit.json -Raw | ConvertFrom-Json
$audit | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed, covariance_recomputed, fixed_optimum_verified | ConvertTo-Json
$audit.counts | ConvertTo-Json -Depth 8
$audit.algebra_controls | ConvertTo-Json -Depth 8
Get-Content .\local\branches-bruit-demo\audit\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-noise-branch-audit-1`.
`covariance_recomputed` et `fixed_optimum_verified` restent `false` : aucune covariance recalculée ou fixité d’optimum démontrée.
Dans les lignes, `covariance_relation_verified` reste également `false`.
Séparer les états d’audit, les branches, les décisions et les conditions numériques.

5. Lire les facteurs et les états sans facteur.

```powershell
$audit.rows | Select-Object -First 3 | ConvertTo-Json -Depth 12
$audit.rows | Where-Object audit_state -ne 'classified' | ConvertTo-Json -Depth 12
```

**À vérifier.** `classified` porte une branche ; `missing_fields` conserve les champs manquants ; `not_run` conserve les états non exécutés.
Les facteurs de covariance et d’erreur type restent distincts, dans l’ordre `0.5,1,2`.

### Garder les refus, les absences et les limites

Dans un audit complet, les `800` états prévus restent comptés, y compris ceux non exécutés après un primaire refusé.
Un état non exécuté ne devient pas un nouvel ajustement échoué.
Une absence ne vaut jamais zéro ; une condition inconnue ne devient pas satisfaite.
Une empreinte différente, un ratio incohérent, un doublon ou un rapport incomplet exige un incident explicite.
Si la sortie existe, choisir un autre dossier neuf, sans effacer l’ancien.

Les témoins scalaires déclarés utilisent `J0=1`, `nu=1`, RSS brute `4`.
Cette RSS brute diffère de la RSS pondérée décrite plus haut.
Pour `f=0.5,1,2`, la formule donne `[4,4,4]` depuis le proxy de base `1`, et `[16,64,256]` depuis le proxy `8`.
Ces calculs expliquent une identité algébrique, sans valider un instrument ou H3 sur des images.

Aucun seuil, moteur, guide, rôle, référence, alias, score ou décision historique n’est modifié.
Les bornes historiques `0.5 pixel`, `5` pour le proxy de résidu pondéré et `1.5 pixel` restent conservées.
Aucun facteur ne sert à réadmettre une mesure ou prédire son admission.
Les détails réels restent privés ; l’illustration et l’exercice publics sont fictifs.
T1 et la fouille générale restent ouverts.

**Petite vérification.** Diviser la covariance par quatre divise l’erreur type par deux, sous les conditions fixes.
Un plancher peut empêcher cette diminution.
La formule conditionnelle ne prouve pas que ces conditions sont réalisées.

### Résultats publics vérifiés le 16 décembre 2026

Le code corrigé `19be922` a été publié avant les reprises depuis une copie propre ; les deux phases fictives rendent `0`.
Après confirmation de la fin des tests, le coordinateur a repris la démo puis les audits strictement en séquence.
Une première orchestration avait fait chevaucher tests et audit ; cette séquence a été invalidée.
Les comptes ci-dessous proviennent uniquement des reprises finales.
Les lectures PowerShell des sorties publiques ont été vérifiées, sans relancer l’audit.

| Objet de l’exemple fictif | Nombre constaté |
|---|---:|
| États de variante | `800` |
| Classés / champs manquants / non exécutés | `796 / 0 / 4` |
| Branches proxy / frontière / plancher | `266 / 265 / 265` |
| Décisions admises / refusées / non exécutées après primaire | `794 / 2 / 4` |
| Conditions numériques satisfaites / non satisfaites / inconnues | `3980 / 0 / 20` |

Les conditions sont des objets distincts : cinq par état, avec `20` inconnues pour les quatre états non exécutés.
Ces inconnues ne sont pas de nouveaux ajustements échoués.
Les témoins scalaires retrouvent `[4,4,4]` et `[16,64,256]`, avec `answers_match=true` et `fit_performed=false`.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `recorded_decisions_authoritative` valent `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed`, `embedded_paths_followed`, `covariance_recomputed` et `fixed_optimum_verified` valent `false`.
Les refus restent conservés ; aucune condition hypothétique n’est démontrée par ces seuls facteurs.

Les tests ciblés finaux donnent `28` réussites et un contrôle sauté sous Windows, faute de privilège de lien symbolique (erreur `1314`).
Un premier essai a rencontré une erreur de préparation : le garde-fou JSON a refusé un nom `.fit` fictif.
La préparation a été corrigée ; aucune image n’a été lue ou créée pour ces tests.
Le contrôle sauté ne devient pas une réussite présumée.
Le premier audit du JSON réel s’était arrêté sur des indicateurs de borne sérialisés en `0.0`.
Le correctif traite ce format sans modifier valeurs, décisions ou moteurs historiques.

**Statut générique réel.** L’audit du seul JSON réel autorisé est désormais complet, sans lecture de pixels.
Ses détails restent privés ; cette lecture ne valide pas expérimentalement H3 et n’établit aucune cause physique.

Les `81` chapitres précédents restent conservés octet par octet.
Les cinq blocs PowerShell sont identiques entre langues et entre guide et tutoriel ; les dix cibles locales des guides existent.
Le XML du SVG est lisible ; ses rendus locaux de `760×1280` pixels et dans une colonne de `380` pixels ont été examinés.
Aucun texte n’est coupé ; la description garde sa taille lorsque l’image rétrécit.
Les contrastes du texte du SVG valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les traces restent dans `local/s2d13-control/docs/`.
Ce bilan ne couvre ni lecteur GitHub au clavier, audit global d’accessibilité, essai débutant ou résultat sur des images réelles.

## 83. Comparer les départs internes sans choisir un gagnant

**But.** Comparer cinq départs du même calcul sur un banc fictif, avec toutes les réponses conservées.
Ce parcours accompagne `0.17.0-alpha.18`, équivalent de paquet `0.17.0a18`.
Le [guide illustré](DEPARTS-NUMERIQUES-T1.md) présente le parcours complet.
Cette étape examine H1 du [protocole préparé](PROTOCOLE-HYPOTHESES-T1.md#5-h1--changer-le-départ-interne-seulement).
Les charges du plan et les résultats observés sont distingués ci-dessous.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire vérifié n’est annoncé.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).

### Garder le guide, changer seulement le départ

Un ajustement cherche des paramètres qui réduisent l’écart entre modèle et données.
Le guide choisit la fenêtre de pixels ; son emplacement reste fixe.
Le départ interne donne une première valeur au calcul, sans déplacer le guide ou la fenêtre.
Les cinq décalages sont `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels, dans cet ordre.
Pixels retenus, masque, poids, bruit, médiane, bornes, forme initiale et solveur restent identiques.
Un solveur est une méthode numérique de recherche ; une borne limite un paramètre.

![Schéma conceptuel bilingue : même guide et données, cinq départs, cinq réponses gardées et dix paires](images/departs-numeriques-t1.svg)

**Lire sans image.** Une case contient le guide et les données fixes.
Cinq cartes montrent les décalages `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels.
Les cinq résultats sont conservés, puis les dix paires non ordonnées sont comparées.
Accord, désaccord, échec et borne restent distincts ; aucune réponse gagnante n’est choisie.
Le dessin ne montre ni observation, capture d’application, centre mesuré ou résultat du solveur.

L’outil clone `_fit_case` depuis son arbre syntaxique, une représentation de la structure du code.
Il change seulement les deux constantes initiales du centre ; les trois autres composantes de l’initialisation restent identiques.
Après restauration de ces constantes, tout l’arbre doit correspondre au parent, hors positions du texte.
Les copies du dictionnaire global restent séparées, sans modification d’objet partagé.
Les sources, paramètres, tableaux et fonction parent sont contrôlés avant et après.

### Fixer le banc avant les résultats

Le générateur utilise des intégrales gaussiennes séparables avec `math.erf`, indépendamment de la PRF de production.
La PRF décrit la réponse d’un point lumineux dans les pixels.
Le plan est public et connu : la séparation des réponses n’est pas une étude en aveugle.
Aucune photo réelle, FITS, USB ou requête astronomique n’intervient.
Les tableaux NPY fictifs sont de type float64 ; NPY est un format de tableau numérique.

| Élément fixé | Valeur |
|---|---|
| Bases / dimensions | `72` bases de `81×81` pixels |
| Fond / bruit normal | `8000 ADU` / sigma `250 ADU` |
| Phases | `(40.25,40.75)` et `(40.65,40.10)` pixels |
| Largeurs / coefficients par groupe | `1.6/2.8` pixels / `80000/200000 ADU`, sans facteur quatre ajouté |
| Décalages `00/01/10/11` | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Condition | `c=4*p+2*w+f`, indices `p,w,f` de `0` à `1` |
| Graine PCG64 | `2026121612+100*c+r`, `c=0..7`, `r=0..7` |
| Guide | `floor(phase+0.5)`, avant décalages de groupe |

ADU est l’unité des valeurs numériques ; `floor` prend l’entier inférieur.
Chaque condition comprend huit réalisations bruitées, puis un témoin sans bruit.
Le centre vrai est propre au groupe, sans centre commun ; aucun dérivé H4 n’est ajouté.

| Charge prévue | Nombre |
|---|---:|
| Lots / problèmes | `8 / 288` |
| Ajustements primaires par lot | `180` |
| Ajustements primaires par clones | `1440` |
| Contrôles directs du parent | `16` |
| Total des ajustements réservés | `1456` |
| Paires par problème / total des paires | `10 / 2880` |

Ces cas primaires ne sont pas des profils D7 complets à cinq variantes.
Les contrôles directs utilisent `c=0` puis `7`, réalisation `r=0` puis sans bruit, et les quatre groupes.
Ils comparent le parent aux résultats zéro déjà enregistrés, sans nouvel appel du clone.
Structures, statuts, raisons et entiers exigent une correspondance exacte ; nombres finis : `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Une incohérence bloque le lot et les suivants, avec toutes les raisons conservées.

### Préparer, prédire, sceller, comparer

**Conditions.** Publier le code et sceller l’environnement avant le premier lot réservé.
Utiliser PowerShell à la racine, avec Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Photutils `3.1.1` et Astropy `7.2.0`.
Conserver les empreintes de l’interpréteur et des exécutables des distributions, plus la configuration BLAS.
BLAS fournit des calculs numériques ; demander un fil par variable d’environnement n’en garantit pas l’application.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; garder les anciennes sorties.
Aucune commande `gar` n’est ajoutée.

Une surveillance extérieure suit chaque vrai processus, avec phases séquentielles et limite de `600` secondes par phase.
Garder un pic mémoire inférieur à `4` Gio, plus de `1` Gio disponibles et plus de `3` Gio libres sur C:.
Les commandes ne remplacent pas cette surveillance ; les sources restent fixes entre les huit lots.

1. Préparer le banc fictif.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0`, avec `manifest.json`, `generation.json`, `truth.json` et `72` fichiers `images/*.npy`.
La vérité contient les réponses séparées ; ne pas l’ouvrir ni la hacher pendant les prédictions.
Son empreinte déclarée suffit avant le scellement des résultats.

2. Prédire les huit lots dans l’ordre fixé.

```powershell
foreach ($condition in 0..7) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**À vérifier.** Chaque lot complet rend `0` et crée `predictions.json`, `prediction-seal.json` et `progress.jsonl`.
Il lit seulement le manifeste et ses neuf NPY explicitement choisis, sans lire ou hacher la vérité.
Le sceau lie le contenu de chaque prédiction à son empreinte avant accès aux réponses.
Tout code `2` ou interruption arrête la suite ; conserver les messages et les produits partiels.

3. Comparer les huit prédictions scellées.

```powershell
$predictions = @(0..7 | ForEach-Object { "local/departs-numeriques/predict-$_" })
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py compare local/departs-numeriques/bank --predictions $predictions --output local/departs-numeriques/comparison
$LASTEXITCODE
```

**À vérifier.** Les huit sceaux sont vérifiés avant ouverture de la vérité.
Une comparaison complète rend `0`, avec `comparison.json`, `report.md` bilingue et `starts.svg`.
Le code `0` signifie registre techniquement complet ; H1 peut rester indécidable.

4. Lire les comptes et les limites.

```powershell
$comparaison = Get-Content .\local\departs-numeriques\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, truth_opened, truth_opened_after_eight_verified_seals, native_modules_imported_by_compare, blind_study, best_start_selected, mean_centre_computed, historical_decisions_changed, instrumental_precision_qualified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 8
$comparaison.comparator_controls | Select-Object control_id, expected_categories, observed_categories, answers_match, solver_called | ConvertTo-Json -Depth 8
$comparaison.problems | Select-Object -First 1 | ConvertTo-Json -Depth 12
Get-Content .\local\departs-numeriques\comparison\report.md
```

**À vérifier.** Le schéma est `gar-stellar-start-comparison-1`.
`blind_study`, `best_start_selected`, `mean_centre_computed` et `historical_decisions_changed` restent `false`.
Les schémas du banc et des prédictions sont `gar-stellar-start-bank-1` et `gar-stellar-start-prediction-1`.
Un champ absent reste absent, jamais zéro.

### Comparer toutes les paires sans sélectionner

La distance euclidienne entre centres utilise `1e-3 pixel` ; l’objectif `weighted_rss` utilise `1e-6` relatif.
La différence relative vaut `abs(a-b)/max(1,abs(a),abs(b))` ; l’égalité à la tolérance reste dans l’accord.
Le ratio `RSS/nu` ne remplace pas l’objectif et les seuils historiques d’admission restent conservés.

| Catégorie exacte | Lecture |
|---|---|
| `agreement` | Centre et objectif dans les tolérances |
| `centre_and_objective_disagreement` | Centre et objectif différents |
| `equivalent_objective_different_centres` | Objectif équivalent, centres différents |
| `centre_equivalent_objective_disagreement` | Centres équivalents, objectifs différents |
| `start_dependent_failure` | Échec de convergence pour un des deux départs |
| `both_failed` | Deux échecs, sans interprétation de leur différence de centre |
| `missing_fields` | Champs nécessaires absents, sans valeur inventée |

Le champ `active_bounds_present` reste séparé.
Les bornes, échecs et motifs mixtes peuvent laisser H1 indécidable.
Un cas convergé mais refusé reste comparé si ses champs existent ; son refus n’est pas annulé.
Les distances à la vérité restent descriptives pour chaque départ, sans nouveau seuil.

Le témoin négatif déclare cinq centres `(0,0)` et objectifs `1`.
Le positif déclare quatre centres `(0,0)`, un `(0.01,0)`, quatre objectifs `1` et un `2`.
Ils vérifient le classement des dix paires, pas l’existence de plusieurs minima du solveur.
Aucun meilleur départ, centre moyen, optimum global, unicité, probabilité ou précision instrumentale n’est déduit.
L’accord sur cette grille ne qualifie aucune image réelle, identité, orientation, horloge ou mobilité.

Garder tout incident technique, contrôle direct incohérent, source modifiée, sceau différent, interruption et produit incomplet.
Un correctif après début du réservé exige un incident documenté et un nouveau gel.
Ne pas effacer un essai ni utiliser les réponses pour régler paramètres, sélection ou seuils.
H2, H3 expérimental, H4 et H5 restent distincts ; T1 et la fouille générale restent ouverts.

**Petite vérification.** Cinq départs donnent dix paires ; aucun gagnant n’est choisi.
Un autre départ ne réadmet pas un ancien refus.
Un accord local ne prouve pas l’optimum global.

### Résultats observés sur le banc fictif

Le gel `7c241e5` a été publié avant la préparation et les prédictions réservées.
Un premier passage des tests donnait `31` réussites et un échec.
Le test attendait l’omission des catégories à zéro ; seule cette attente a été corrigée, sans modifier le programme.
Après publication, les `32` tests ciblés passent, sans contrôle sauté.

La préparation a créé `72` NPY fictifs et rendu `0`.
Les huit prédictions séquentielles et la comparaison finale rendent toutes `0`.
Les `16` contrôles directs correspondent au parent selon le critère fixé.
Les huit prédictions ont été scellées avant ouverture de la vérité.

| Objet constaté dans `comparison.json` | Nombre |
|---|---:|
| Ajustements primaires par clones | `1440` |
| Contrôles directs du parent | `16` |
| Problèmes / paires | `288 / 2880` |
| Paires en accord | `2880` |
| Chacune des six autres catégories de paire | `0` |
| Décisions des cas primaires : admises / refusées | `1425 / 15` |
| Paires avec borne active / interprétation limitée | `0 / 0` |
| Écart maximal entre centres d’une paire | environ `1.25959639e-4 pixel` |
| Différence relative maximale d’objectif d’une paire | environ `1.52839404e-9` |

La revue interne a confirmé ces comptes et les `16` contrôles, sans refaire les ajustements.
Les `15` refus sont conservés ; l’accord entre départs ne les réadmet pas.
Ils portent tous `weak_valid_pixel_peak_in_parity`, soit un pic valide trop faible selon le critère du groupe.
Les `1440` cas convergent, avec rang `9` et covariance présente ; ces constats ne qualifient pas une précision absolue.
Les témoins déclarés retrouvent leurs catégories, avec `answers_match=true` et `solver_called=false`.
Le négatif produit dix accords ; le positif produit six accords et quatre désaccords de centre et d’objectif.
Ils vérifient le comparateur, pas plusieurs minima du solveur.

`complete`, `products_valid`, `sources_unchanged` et `inputs_unchanged` valent `true` au dernier contrôle d’intégrité.
`truth_opened_after_eight_verified_seals` vaut `true` ; `native_modules_imported_by_compare` vaut `false`.
Le comparateur utilise la bibliothèque standard ; les calculs numériques natifs restent limités aux tests, préparation et prédictions.
`blind_study`, `best_start_selected`, `mean_centre_computed`, `historical_decisions_changed` et `instrumental_precision_qualified` valent `false`.

Ces accords affaiblissent H1 dans cette grille fictive, pour les cinq départs et les tolérances fixées.
Ils ne réfutent pas H1 ailleurs et n’expliquent pas les blocages réels de T1.
Ils ne démontrent ni optimum global, unicité, précision instrumentale ou cause physique.
Pour `c0-r0/parity_00`, le départ `(0,0)` est à environ `0.186355 pixel` du centre vrai fictif.
Le maximum enregistré parmi les `1440` cas primaires, admis ou refusés, est d’environ `0.778286 pixel`.
Cette distance à la vérité n’est pas l’incertitude formelle utilisée pour l’admission.
Cette distance descriptive enregistrée n’ajoute aucun seuil d’admission ou qualification de précision.
Elle répond à une autre question que l’accord entre départs.

Les lectures PowerShell des sorties synthétiques ont été vérifiées, sans relancer les calculs.
Les `82` chapitres précédents restent conservés octet par octet ; les quatre blocs PowerShell sont identiques dans les quatre supports.
Les dix cibles locales des guides existent ; les ancres H1 et S2D-14 correspondent aux titres.
Le SVG est un XML bien formé ; ses rendus locaux de `760×1160` pixels et dans une colonne de `380` pixels ont été examinés.
Aucun texte n’est coupé ; la description garde sa taille quand l’image rétrécit.
Les contrastes du texte valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les preuves restent dans `local/s2d14-control/docs/`.
Cette revue ne constitue ni essai clavier du lecteur GitHub, audit global d’accessibilité ou essai débutant.

## 84. Reproduire un cas avant une comparaison limitée des départs

**But.** Vérifier une reproduction complète, puis comparer cinq départs sans choisir de gagnant.
Ce parcours accompagne `0.17.0-alpha.19`, équivalent de paquet `0.17.0a19`.
Le [guide illustré](DEPARTS-REELS-LIMITES-T1.md) détaille le contrat limité S2D-15 et ses arrêts.
L’essai réel prévu cible deux problèmes primaires déjà désignés par des blocages connus, sans remplacement.
Cette sélection exploratoire connue n’est ni une étude en aveugle ni une estimation de performance générale.
Cet exercice public utilise seulement un nouvel atelier fictif ; les charges du contrat et le bilan observé sont distingués.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).
Aucun chemin, coordonnée, résultat détaillé ou média d’observation réelle n’est fourni.
Aucun accès USB, catalogue, copie supplémentaire d’observation ou écriture D: n’est nécessaire.

### Vérifier trois résultats complets

Le guide sélectionne la fenêtre de pixels ; le départ interne donne une première valeur au calcul.
Le guide, les pixels, le masque natif, les poids, le bruit, les bornes et le solveur restent fixes.
Les cinq départs sont `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels, dans cet ordre.
Avant toute interprétation, le clone zéro, l’appel direct au parent D7 et le cas du reçu doivent être équivalents.
Un clone est une copie contrôlée de la fonction de calcul.
La méthode H14 change seulement les deux constantes initiales du centre dans l’arbre syntaxique de `_fit_case`.
Après restauration, tout l’arbre doit correspondre au parent, hors positions du texte.
Les paramètres restent `primary`, rayon `12`, fond plan, avec mêmes autres composantes initiales, poids et bornes.
Aucun objet partagé ou moteur historique n’est modifié.

Structures, raisons, statuts et entiers doivent être identiques.
Les nombres finis utilisent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Aucun champ gênant n’est retiré pour faire correspondre les résultats complets.
Un désaccord bloque l’interprétation, avec écarts et cas non exécutés conservés.

![Schéma entièrement fictif : contrôle zéro-parent-reçu, deux problèmes, cinq départs et vingt paires prévues](images/departs-reels-limites-t1.svg)

**Lire sans image.** L’atelier utilise un FITS fictif de `96×98` pixels et deux problèmes des groupes `00/11`.
La porte vérifie le clone zéro, le parent direct et le reçu fictif complet.
Chaque problème garde cinq départs ; le probe prévoit dix clones, deux contrôles directs et vingt paires.
Un échec du contrôle arrête l’interprétation ; aucun gagnant ou centre moyen n’est choisi.
Ce dessin ne contient ni donnée réelle, résultat mesuré ou capture d’application.

### Garder les coordonnées et la provenance

FITS est un format d’image scientifique ; la prélecture de son descripteur vérifie dimensions, format et limites avant les pixels.
Le lecteur S1 inchangé conserve le tableau natif complet et applique `BSCALE/BZERO` une seule fois.
Ces champs définissent la conversion numérique des valeurs.
Après décodage, descripteur et dimensions doivent être identiques.
Le repère global reste `x=colonne`, `y=ligne`, sans origine remise à zéro pour la parité.
D7 prend son extrait autour du même guide sans changer ce repère.
Aucun retournement, dématriçage, rééchantillonnage, conversion de couleur ou vue PNG n’intervient dans la lecture.

Plan, reçu et copie sont épinglés et contrôlés avant et après ; aucun autre chemin embarqué n’est suivi.
Une copie inaccessible, empreinte différente, absence ou référence ambiguë impose un arrêt, sans substitution.
Les sources et les modules effectivement chargés sont vérifiés avec leur emplacement `__file__`.
Un module provenant d’une autre copie est refusé.
Pour `gar.__init__`, seul un écart du littéral `__version__` peut être expliqué par comparaison d’empreintes en mémoire.
Aucun fichier normalisé n’est écrit ou exécuté ; les sources historiques restent intactes.
Les imports actuels supplémentaires sont épinglés et l’absence d’empreinte ancienne reste explicite.
Ce profil courant ne requalifie aucun reçu S1/D9/D10 ; les portes globales D10 ne sont ni appelées ni contournées.

### Déclarer l’atelier et la charge

| Élément entièrement fictif | Valeur fixée |
|---|---|
| Dimensions / phase | `96×98` pixels / `(48.2,48.4)` pixels |
| Largeur / coefficient / fond | sigma `2.1 pixels` / `200000 ADU` / `8000 ADU` |
| Bruit ajouté | Aucun |
| Décalages `00/01/10/11` | `(-0.1,0.2)`, `(0.2,-0.1)`, `(0.15,0.05)`, `(-0.2,-0.15)` pixels |
| Groupes choisis / guide | `00/11` / `(48,48)` pixels |

ADU est l’unité des valeurs numériques ; la phase précède les décalages de groupe.
Le générateur `erf` indépendant H14 ne réutilise aucune des `72` bases réservées précédentes.
La démo crée son reçu fictif de deux cas, après deux appels directs D7 et un décodage.
Ce reçu n’est pas un faux registre D10 de `800` mesures.

| Charge prévue | Démo fictive | Probe d’un plan limité |
|---|---:|---:|
| Problèmes / clones | `2 / 0` | `2 / 10` |
| Appels directs D7 | `2` | `2` |
| Total des ajustements | `2` | `12` |
| Décodages natifs | `1` | `1` |
| Paires comparées | Aucun | `20` |

Les deux appels de la démo ne sont pas inclus dans les douze ajustements du probe.
Le probe conserve dix paires par problème, sans sensibilité supplémentaire, masque dilaté, profil ou recalage.
Aucun `R/T`, association, candidat ou grand traitement n’est produit.
Ces nombres décrivent le contrat, sans publier de compte réel observé.

### Exécuter seulement le plan fictif

**Conditions.** Publier et sceller le code, puis ouvrir PowerShell à la racine avec l’interpréteur `.venv` prévu.
Reproduire cet atelier depuis une copie propre du commit `6c117c0b2daa89686e81372cc9b2dcd6710d0f18`, version canonique `0.17.0-alpha.19`.
Le contrôle de version refuse un mélange entre cette recette figée et les métadonnées d’une application plus récente.
Les versions fixées sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` et Pillow `13.0.0`.
Conserver les empreintes des bibliothèques, de l’interpréteur et des sources, avec la configuration numérique.
Choisir deux sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; garder les anciennes sorties.
Aucune commande `gar` n’est ajoutée.

Surveiller chaque vrai processus, avec phases séquentielles et limite de `600` secondes par phase.
Garder un pic mémoire inférieur à `4` Gio, plus de `1` Gio disponibles et plus de `3` Gio libres sur C:.
Les commandes ne remplacent pas cette surveillance extérieure ; demander un fil ne garantit pas son application.

1. Créer l’atelier fictif.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py demo local/departs-limites-demo/fixture
$LASTEXITCODE
```

**À vérifier.** Une démo complète rend `0`, avec `demo.fit`, `synthetic-receipt.json` et `plan.json`.
Le plan ne désigne que ces entrées fictives.

2. Calculer l’empreinte du seul plan fictif choisi.

```powershell
$empreinte = (Get-FileHash .\local\departs-limites-demo\fixture\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux liés aux octets du plan.
Ne pas remplacer ce plan par un plan d’observation réelle pour suivre cet exercice public.

3. Comparer les départs du plan fictif.

```powershell
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py probe local/departs-limites-demo/fixture/plan.json --expected-plan-sha $empreinte --output local/departs-limites-demo/probe
$LASTEXITCODE
```

**À vérifier.** Un probe complet rend `0`, avec `probe.json`, `report.md` bilingue, `starts.svg` et `progress.jsonl`.
Le code `0` signifie registre complet, sans qualification scientifique globale.
Un code `2` signale incident ou produit incomplet ; conserver messages, `failure.json` éventuel et produits partiels.

4. Lire les comptes et les portes fictives.

```powershell
$probe = Get-Content .\local\departs-limites-demo\probe\probe.json -Raw | ConvertFrom-Json
$probe | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, historical_decisions_changed, best_start_selected, mean_centre_computed, old_receipts_requalified, D10_gates_invoked, D10_gates_bypassed | ConvertTo-Json
$probe.counts | ConvertTo-Json -Depth 8
$probe.reproduction | ConvertTo-Json -Depth 12
Get-Content .\local\departs-limites-demo\probe\report.md
```

**À vérifier.** Le schéma est `gar-real-stellar-start-probe-1`, même pour l’atelier fictif.
`reproduction.all_zero_direct_historical_match` doit être `true` avant toute interprétation.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` et `D10_gates_bypassed` restent `false`.
Un champ absent reste absent, jamais zéro.

### Conserver les limites et les refus

Les tolérances sont `1e-3 pixel` pour la distance entre centres et `1e-6` relatif pour `weighted_rss`.
La différence relative vaut `abs(a-b)/max(1,abs(a),abs(b))` ; l’égalité à la tolérance reste dans l’accord.
Ces marqueurs ne remplacent aucun seuil historique d’admission.
Convergence, bornes, covariance, refus et champs absents restent séparés des différences entre départs.
Tous les cas comparables, même refusés mais convergés, restent conservés sans réadmission.

Un accord affaiblirait H1 dans le seul domaine testé, sans démontrer H2 ou une cause physique.
Un désaccord peut rester indécidable ou coexister avec d’autres mécanismes.
Aucun meilleur départ, centre moyen, optimum global, précision instrumentale, identité ou mouvement n’est déduit.
Aucun centre vrai absolu n’est disponible pour l’essai réel ; aucune distance à une vérité réelle ou probabilité de cause n’est produite.
Les données, positions, descripteurs, résultats et médias réels restent privés ; seul un statut générique peut être public.

Garder tout écart de source, module, empreinte, descripteur ou dimension, ainsi que les cas non exécutés et leur raison.
Un contrôle zéro-parent-reçu incohérent bloque l’interprétation ; ne pas ajouter une référence, un guide ou une copie de secours.
Conserver les produits partiels et les incidents ; ne pas effacer une sortie ancienne.
Aucun réglage après le début de l’essai réel ; moteurs, scores et décisions historiques restent conservés.
Le reste de T1 et la grande fouille attendent leurs portes.

**Petite vérification.** Le nouveau diagnostic ne requalifie pas un reçu ancien.
Une version expliquée en mémoire ne modifie aucun fichier.
L’accord entre départs ne démontre pas une cause physique.

### Bilan public de l’atelier fictif

Les exécutions utilisent le gel `6c117c0`, avec sources et moteurs historiques conservés.
Les `33` tests ciblés réussissent au premier passage, sans contrôle sauté.
La démo et le probe fictifs sont complets et rendent `0`, après des phases exécutées en séquence.
La démo réalise deux appels directs et un décodage fictif ; ces appels ne sont pas inclus dans le probe.

| Objet constaté dans le probe fictif | Nombre |
|---|---:|
| Ajustements par clones / contrôles directs | `10 / 2` |
| Total des ajustements | `12` |
| Problèmes / paires | `2 / 20` |
| Décodages natifs / tentatives de décodage | `1 / 1` |
| Paires en accord | `20` |
| Chacune des six autres catégories de paire | `0` |
| Décisions des cas par clone : admises / refusées | `10 / 0` |
| Paires avec borne active / interprétation limitée | `0 / 0` |

Les deux portes clone zéro/parent direct/reçu fictif complet sont satisfaites.
La revue interne a confirmé ces comptes et les deux portes complètes, sans refaire les ajustements.
`reproduction.all_zero_direct_historical_match`, `complete`, `products_valid`, `sources_unchanged` et `inputs_unchanged` valent `true`.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` et `D10_gates_bypassed` valent `false`.
Ces comptes concernent seulement le nouvel atelier fictif ; ils ne sont pas un taux de réussite sur observations réelles.
Ils ne démontrent ni H2, cause physique, précision, identité ou mouvement.

**Statut public de l’essai réel limité : complet.** Ses preuves, données et résultats détaillés restent privés.
Ce statut indique une complétude technique, sans requalification des anciens reçus.
Il ne qualifie ni horloge UTC, identité, mouvement ou précision instrumentale.

Les lectures PowerShell des sorties fictives ont été vérifiées, sans relancer les calculs.
Les `83` chapitres précédents sont conservés octet par octet ; les quatre blocs PowerShell sont identiques dans les quatre supports.
Les dix cibles locales des guides existent ; les ancres S2D-15 correspondent aux titres.
Le SVG est un XML bien formé ; ses rendus locaux de `760×1230` pixels et dans une colonne de `380` pixels ont été examinés.
Aucun texte n’est coupé ; la description garde sa taille lorsque l’image rétrécit.
Les contrastes du texte valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les preuves documentaires restent dans `local/s2d15-control/docs/`.
Cette revue ne constitue ni essai clavier du lecteur GitHub, audit global d’accessibilité ou essai débutant.

## 85. Fixer le centre et profiler les paramètres de nuisance

**But.** Examiner une compensation entre centre, forme et fond sur quatre bases fictives connues.
Ce parcours accompagne `0.17.0-alpha.20`, équivalent de paquet `0.17.0a20`.
Le [guide illustré](PROFILER-INFORMATION-CENTRE-T1.md) détaille H2, les calculs locaux et les portes d’arrêt.
**État des exécutions : complet sur le banc fictif connu.** Le bilan est distingué de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).
Le banc est connu ; ce n’est ni une étude en aveugle ni une validation indépendante des données.
Aucune image réelle, FITS, USB, requête astronomique ou écriture D: n’intervient.
Les quatre commandes H2 ne lisent ni ne hachent la vérité, même lors de l’assemblage.

### Garder le centre imposé, laisser répondre la forme et le fond

Un profil fixe le centre et ajuste les autres paramètres autorisés.
La forme et le fond sont ici des nuisances : des paramètres du modèle, sans être le centre étudié.
Ils ne sont pas des erreurs à supprimer.
Le centre de la grille est le centre ajusté H14 déjà conservé, jamais la vérité du générateur.
Chaque axe reçoit `[-0.5,-0.25,0,0.25,0.5] pixel` autour de cette baseline.
Une baseline est le résultat de référence conservé avant le nouveau calcul.
Aucun ajustement libre du centre n’est effectué.
Une cellule hors des bornes historiques `guide±6 pixels` reste non exécutable, sans déplacement ou remplacement.

![Schéma conceptuel fictif : grille de vingt-cinq cellules autour du centre conservé, seize zéros avant les autres cellules](images/profil-information-centre-t1.svg)

**Lire sans image.** La grille possède cinq lignes et cinq colonnes de décalages relatifs en pixels.
Sa case `(0,0)` porte le centre ajusté conservé, pas une vérité connue.
Dans chaque case, le centre reste fixe tandis que forme et fond sont ajustés localement.
Les seize zéros passent avant les autres cases ; un seul échec bloque les `384` autres cellules.
Les zéros font partie du total de `400`, sans double compte.
Ce dessin ne contient ni surface mesurée, photo ou capture d’application.

### Fixer les problèmes et les portes

Les bases, dans l’ordre, sont `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless`.
Chaque base conserve les groupes natifs `00/01/10/11`, ancrés sur les résultats H14 de départ zéro scellés.
Guide, fenêtre native, rayon `12`, indices globaux, masque natif avant parité, pixels et colonnes du fond restent fixes.
Le fond médian et le proxy scalaire D7 sont reconstruits une seule fois par groupe.
Ce proxy de bruit n’est pas remplacé par le sigma générateur `250 ADU`.
Aucun poids, masque ou fond médian n’est recalculé par cellule.
Les colonnes linéaires restent `1,x-guide_x,y-guide_y`, avec réponse positive, constante et deux pentes du fond.

Chaque cellule ajuste seulement `log_sigma_x`, `log_sigma_y` et `rho`, avec les mêmes bornes D7.
À chaque résidu, la projection BVLS résout les quatre coefficients linéaires.
TRF utilise un Jacobien trois points, `diff_step=1e-4`, `x_scale=jac`, perte linéaire et tolérances `1e-8`.
Les plafonds sont `300` évaluations et `4000` appels résiduels.
Chaque cellule repart de la même forme historique, jamais d’une voisine ou d’un meilleur résultat.
Les coefficients linéaires historiques sont conservés ; leur nouvelle projection ne les utilise pas comme départs du solveur non linéaire.
Le résidu est réévalué à la solution finale, sans cache issu d’une dérivée perturbée.

`Q` est la somme pondérée des carrés des résidus.
La reconstruction historique complète et chaque zéro profilé doivent reproduire le `Q0` conservé à `1e-6` relatif.
Une amélioration supérieure à cette tolérance est également un échec de porte.
Un seul zéro non reproduit bloque les `384` autres cellules, sans remplacer ou recentrer la baseline.
Une augmentation finale au-delà de `1e-6` relatif face au premier résidu reste un échec explicite.
Conserver les différences signées ; une amélioration négative n’est pas ramenée à zéro.

| Charge H2 prévue | Nombre |
|---|---:|
| Images / groupes par image / problèmes | `4 / 4 / 16` |
| Grille par problème | `5×5 = 25` cellules |
| Zéros inclus, exécutés d’abord | `16` |
| Autres cellules par lot image | `96` |
| Autres cellules, quatre lots | `384` |
| Total incluant les zéros | `400` |

Garder `Q` à nuisances fixes, après projection linéaire à forme initiale, puis final.
Convergence, bornes, comptes, paramètres, échecs et non-exécutables gardent leurs états et raisons.
Aucune admission D7 n’est recalculée ; les seuils, moteurs et anciens résultats restent conservés.
### Préparer, vérifier les zéros, profiler et assembler

**Conditions supplémentaires.** Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et l’environnement scellé prévus.
Pour reproduire H2, utiliser une copie propre du gel `53c980ed6355e2b2472bc7ad41a01906a669239f`, version `0.17.0-alpha.20`.
Publier et sceller les sources et tests avant de traiter les quatre bases choisies.
Les versions fixées restent Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des bibliothèques, de l’interpréteur et des sources, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les trois variables demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Ne pas commencer une phase dépendante avant la fin vérifiée de la précédente.
Les commandes ne remplacent pas cette surveillance extérieure.

**Seulement si les sorties H14 manquent.** Utiliser la source H14 figée au gel `7c241e5`, avec les dépendances ci-dessus.
Cette reconstruction distincte crée le banc complet et deux lots de prédiction complets, jamais un faux reçu partiel.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_stellar_start_points.py prepare local/departs-numeriques/bank
$LASTEXITCODE
```

```powershell
foreach ($condition in @(0,7)) {
    $sortie = "local/departs-numeriques/predict-$condition"
    .\.venv\Scripts\python.exe examples/probe_stellar_start_points.py predict local/departs-numeriques/bank --condition $condition --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Prediction interrompue / Prediction stopped: $condition" }
}
```

**À vérifier.** Les phases H14 complètes rendent `0` ; chaque prédiction possède son sceau.
La génération crée `72` bases ; les deux prédictions traitent `18` images, avec `360` clones et `16` contrôles directs.
Ces `376` ajustements H14 sont séparés des `400` cellules H2 ; H2 ne les ajoute pas à ses comptes.
La préparation H14 écrit et hache ses propres réponses, dans cette étape distincte de génération.
Les prédictions H14 `0/7` et les quatre commandes H2 ne lisent ni ne hachent ce fichier de vérité.
Ne pas exécuter `H14 compare` ni ouvrir ou hacher la vérité ; seuls les deux lots scellés sont nécessaires ici.
Reprendre ensuite avec ces sorties intactes ; ne pas écraser un ancien banc.

1. Préparer le plan depuis les seuls JSON H14 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py prepare local/departs-numeriques/bank --predictions local/departs-numeriques/predict-0 local/departs-numeriques/predict-7 --output local/profil-centre/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et crée `plan.json`, sans lire les pixels ou la vérité.
Elle épingle manifeste, deux prédictions et sceaux ; aucun nouveau banc n’est généré.

2. Calculer l’empreinte du seul plan préparé.

```powershell
$empreinte = (Get-FileHash .\local\profil-centre\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte SHA-256 contient `64` caractères hexadécimaux liés aux octets du plan.
Ne pas ouvrir ou hacher un fichier de vérité pour cette étape.

3. Vérifier les seize origines avant tout autre profilage.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py zero local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --output local/profil-centre/zero
$LASTEXITCODE
```

**À vérifier.** Une porte complète réussie rend `0` et crée `zero.json` et `zero-seal.json`.
Un code `2`, un zéro non reproduit ou un produit incomplet arrête la suite.
Conserver l’incident ; ne pas régler la baseline pour passer la porte.

4. Profiler les quatre lots d’images dans l’ordre fixé.

```powershell
foreach ($imageIndex in 0..3) {
    $sortie = "local/profil-centre/profile-$imageIndex"
    .\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py profile local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --image-index $imageIndex --output $sortie
    if ($LASTEXITCODE -ne 0) { throw "Profilage interrompu / Profiling stopped: $imageIndex" }
}
```

**À vérifier.** Chaque lot complet rend `0` et crée `profile.json` et `profile-seal.json`.
Il conserve les `96` cellules non nulles prévues de cette image, sans double compte des zéros.
Une cellule hors bornes reste non exécutable ; aucun point n’est déplacé.

5. Assembler les profils sans accès à la vérité.

```powershell
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/profile_stellar_centre_information.py compare local/profil-centre/plan/plan.json --expected-plan-sha $empreinte --zero local/profil-centre/zero --profiles $profils --output local/profil-centre/comparison
$LASTEXITCODE
```

**À vérifier.** Un assemblage complet rend `0`, avec `comparison.json`, `report.md` bilingue et `surface.svg`.
Cette phase n’importe aucun calculateur numérique et ne lit ni ne hache la vérité.
Le code `0` indique un produit complet, sans qualification scientifique implicite.

6. Lire les comptes et le rapport conservés.

```powershell
$comparaison = Get-Content .\local\profil-centre\comparison\comparison.json -Raw | ConvertFrom-Json
$comparaison | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, zero_gate_passed, truth_opened, truth_hashed, native_modules_imported_by_compare | ConvertTo-Json
$comparaison | Select-Object new_covariance_computed, historical_decisions_changed, best_cell_selected, warm_starts_used, physical_cause_inferred, real_images_authorized, exact_nonlinear_hessian, global_nuisance_minimum_verified | ConvertTo-Json
$comparaison.counts | ConvertTo-Json -Depth 12
$comparaison.algebra_controls | Select-Object control_id, answers_match, numerical_fit_performed, physical_uncertainty_inferred | ConvertTo-Json
Get-Content .\local\profil-centre\comparison\report.md
```

**À vérifier.** Séparer `computed`, `not_executable` et `failed` : calculé, non exécutable et échoué.
Le schéma attendu est `gar-stellar-centre-information-comparison-1` ; `counts.free_centre_fits` vaut `0`.
Les absences et prédictions inconnues ne deviennent jamais zéro.

### Lire une approximation locale sans conclure à une cause

La covariance historique du centre inclut les liens avec les autres paramètres ; son bloc est marginalisé.
Aucune nouvelle covariance, intervalle de confiance ou probabilité de cause n’est calculée.
La prédiction descriptive Gauss–Newton est `I × deltaᵀ Ccentre⁻¹ delta`.
`delta` est le déplacement imposé ; `Ccentre` est le bloc centre historique.
Le facteur reste `I=max(1,Q0/(N−9))`, avec degrés de liberté historiques `N−9`, jamais `N−7`.
`N` désigne le nombre de valeurs retenues.
Un bloc absent, singulier ou non défini positif rend la prédiction inconnue, sans remplacement par zéro.

Gauss–Newton est une approximation locale, pas le Hessien non linéaire exact.
Le Hessien décrit une courbure du problème ; ces deux objets ne sont pas interchangeables.
Un désaccord ne démontre ni bogue, cause physique ou précision absolue.
Le profil des nuisances reste une solution locale, sans preuve de minimum global.

**Témoin algébrique fictif.** Avec scalaires sans unité, poser `Q=1+(x-u)^2+y²+0.01u²`.
La nuisance `u` peut compenser `x` ; son profil vaut `1+x²/101+y²`, avec bloc `diag(101,1)`.
Le témoin sans couplage est `1+x²+y²+u²`.
Ces expressions expliquent une compensation ; elles ne sont ni photos ni résultats des quatre bases.

Conserver les écarts au modèle local, les signes et les cas inconnus, sans sélectionner le meilleur centre.
Aucune admission, identité, orientation, horloge UTC, mobilité ou précision instrumentale n’est déduite.
Un futur H2 réel exige un autre plan publié ; T1 et la grande fouille restent derrière leurs portes.

**Petite vérification.** Les seize zéros font partie des quatre cents cellules.
Le centre de la grille est le centre ajusté conservé, jamais la vérité.
Une approximation locale n’est pas le Hessien exact.

### Bilan observé sur les quatre bases fictives

Le gel `53c980ed6355e2b2472bc7ad41a01906a669239f` a précédé les exécutions réservées.
Le programme scientifique est resté inchangé depuis sa publication initiale `0f29751`.
Une première passe donnait `28` tests réussis et une fixture en échec.
Après correction de cette fixture, les `29` tests réussissent dans la copie propre, sans contrôle sauté.
La préparation, les zéros, les quatre profils et l’assemblage rendent tous `0`, dans cet ordre.

| Objet constaté dans `comparison.json` | Nombre |
|---|---:|
| Images / problèmes | `4 / 16` |
| Zéros inclus / autres cellules | `16 / 384` |
| Total des cellules / ajustements de nuisance | `400 / 400` |
| Cellules calculées / non exécutables / échouées | `400 / 0 / 0` |
| Ajustements libres du centre | `0` |
| Prédictions quadratiques inconnues | `0` |

Les seize origines passent la porte ; aucune cellule n’a de borne active dans ce relevé.
La revue interne en lecture seule confirme ces comptes et les témoins, sans nouvelle optimisation.
De petites différences signées sont conservées au zéro, avec contrôle réussi ; aucune cause ne leur est attribuée ici.
Les deux témoins algébriques réussissent, avec `answers_match=true` et `numerical_fit_performed=false`.
Ils vérifient leurs expressions déclarées, sans devenir une validation des images ou d’un instrument.

`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `zero_gate_passed` valent `true` au dernier contrôle d’intégrité.
`truth_opened`, `truth_hashed` et `native_modules_imported_by_compare` valent `false`.
Les phases H2 n’ont ni lu ni haché la vérité ; le comparateur n’a importé aucun module numérique natif.
`new_covariance_computed`, `historical_decisions_changed`, `best_cell_selected`, `warm_starts_used` et `physical_cause_inferred` valent `false`.
`real_images_authorized`, `exact_nonlinear_hessian` et `global_nuisance_minimum_verified` valent également `false`.

Ce registre conserve des profils locaux de nuisance, pas des minima globaux démontrés.
Dans `19` cellules non nulles sans bruit, `Q_final=Q_initial_projection` et la forme reste inchangée, malgré une convergence déclarée.
Ces cellules ne sont pas `19` échecs techniques supplémentaires.
Les détails expliquant pourquoi le calcul s’est arrêté n’ont pas été conservés.
Il manque notamment `optimality`, une mesure numérique liée au gradient, la variation locale de l’objectif selon les paramètres.
Le solveur l’utilise dans un critère d’arrêt ; elle ne donne ni intervalle de confiance ni garantie globale.
La cause de ces arrêts reste inconnue.
La prochaine étape doit tracer ces arrêts sur les seules données fictives, avant toute interprétation réelle de H2.
La recette de S16 reste inchangée après le réservé.
Les écarts à Gauss–Newton restent descriptifs ; ils ne vérifient pas un Hessien non linéaire exact.
Les conditions `c0/c7` changent simultanément phase, largeur et coefficient ; elles ne séparent pas ces trois effets.
Les comparaisons restent propres à chaque base, sans intervalle de confiance, précision absolue, nouvelle admission ou cause physique.
Ces résultats fictifs ne valident aucune observation réelle ; un futur H2 réel exige un plan distinct.

Les lectures PowerShell des seuls `comparison.json` et `report.md` synthétiques ont été vérifiées, sans relancer les calculs.
Les `84` chapitres précédents sont conservés octet par octet ; les huit blocs PowerShell restent identiques dans les quatre supports.
Les douze cibles locales des guides et leurs ancres ont été vérifiées.
Le SVG conceptuel reste distinct d’une surface calculée ; ses rendus locaux large et étroit ont été inspectés.
Les preuves documentaires restent dans `local/s2d16-control/docs/`, avec le résumé `local/s2d16-control/docs-source-review.json`.
Cette revue n’est ni un audit global d’accessibilité, un essai clavier du lecteur GitHub ou un essai débutant.

## 86. Tracer pourquoi un calcul s’arrête sans changer son résultat

**But.** Récupérer les détails d’arrêt manquants après vingt reproductions complètes des résultats S16.
Ce parcours accompagne `0.17.0-alpha.21`, équivalent de paquet `0.17.0a21`.
Le [guide illustré](TRACER-ARRETS-NUISANCES-T1.md) détaille le contrat et l’ordre fixé des contrôles.
**État des exécutions : complet sur les vingt cas fictifs retenus.** Le bilan est distingué du contrat prévu.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).
Le plan, les cinq phases scellées et l’assemblage S16 doivent déjà être conservés ; leur reconstruction reste distincte.
Aucune image, génération, donnée réelle, vérité, FITS, archive USB ou requête astronomique n’est ajoutée.
Les sources, seuils, masques, guides, poids, nuisances initiales et `400` résultats S16 restent conservés.

### Comprendre une réussite déclarée

Un solveur recherche des paramètres selon des règles numériques.
Son message de réussite indique une condition d’arrêt satisfaite, pas la preuve qu’aucune amélioration n’est possible.
S16 contient dix-neuf cellules dont objectif et forme physique n’ont pas changé malgré une convergence déclarée.
Le vecteur interne TRF exact et les détails d’arrêt historiques manquent ; aucune cause n’est présumée.
Une forme physique identique ne démontre pas l’identité des bits du vecteur interne ancien.
Les bits sont les `0` et `1` utilisés pour représenter les nombres dans l’ordinateur.
Le témoin à gain est le premier cas dans l’ordre S16, sans choisir le plus grand gain.
Cette sélection connue reste exploratoire, sans aveugle ou mesure de performance générale.

| Charge prévue | Nombre |
|---|---:|
| Cellules connues sans changement / témoin à gain | `19 / 1` |
| Rejeux de nuisance / résultats complets à reproduire | `20 / 20` |
| Images fictives existantes | `3` |
| Nouveau centre libre / appel supplémentaire au modèle | `0 / 0` |

Les trois images sont `c0-r0`, `c0-noiseless`, `c7-noiseless` ; l’ordre des vingt identifiants reste celui du plan publié.
Aucun autre départ, zéro réoptimisé, meilleur résultat, covariance ou optimisation alternative n’est ajouté.

![Schéma conceptuel fictif : vingt rejeux inchangés, vingt reproductions avant lecture des diagnostics d’arrêt](images/arrets-nuisances-t1.svg)

**Lire sans image.** Une sélection connue réunit dix-neuf cellules et un témoin à gain sur trois images fictives conservées.
Un relais transmet le même appel au solveur et garde son objet retourné.
Les vingt dictionnaires complets doivent reproduire S16 avant lecture des champs d’arrêt.
Une seule porte échouée bloque leur libération ; résultats et raisons restent conservés.
Après vingt équivalences, les diagnostics sont transcrits sans appel supplémentaire au modèle.
Ce dessin ne montre ni image, résultat mesuré ou capture d’application.

### Garder le calcul et vérifier la porte globale

Le relais remplace seulement `least_squares` dans un espace de noms moteur copié, sans modifier un global du parent.
Cet espace de noms réunit les fonctions et paramètres accessibles au calcul.
Il transmet exactement l’appel original et garde une référence vers le résultat.
Il n’ajoute aucun appel résiduel, Jacobien, gradient, solveur, callback ou évaluation de modèle.
Un callback est une fonction appelée pendant un calcul ; aucun nouveau callback n’est installé.
S16 garde sa réévaluation finale habituelle et ses compteurs, sans en supprimer une pour compenser une trace.
Les références des résultats ne sont pas lues pour leurs diagnostics avant la porte globale.

Les références d’équivalence viennent des JSON de phase originaux, pas des lignes enrichies du comparateur.
Les types, structures, compteurs entiers, statuts, raisons et absences doivent correspondre exactement.
Les flottants finis utilisent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, égalité incluse.
Aucun champ gênant n’est retiré ; aucune moyenne ne simplifie le contrôle.
Un désaccord arrête le lot et conserve sa raison, les cas produits et les cas non traités.
Ne pas extraire de diagnostics partiels ou régler le calcul pour passer la porte.

Après vingt équivalences seulement, le reçu transcrit `status`, `message`, `optimality`, `njev`, `jac`, `grad`, `x`, `fun`, `cost`, `nfev`, `active_mask`, `success`.
`optimality` est une mesure numérique liée au gradient, utilisée dans un critère d’arrêt.
Le gradient décrit la variation locale de l’objectif ; le Jacobien décrit celle des résidus.
Ils concernent trois nuisances non linéaires après projection de quatre coefficients, pas une covariance du centre.
`optimality` ne donne ni intervalle de confiance ni garantie de minimum global.
Les relations de coût, dimensions et compteurs sont vérifiées sans réévaluer le modèle.
Tout champ requis absent ou non fini garde un état incomplet, sans remplacement par zéro.
### Préparer, tracer et résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les vingt rejeux retenus.
Pour reproduire cet outil, utiliser une copie propre du gel `204269c375b51078e69e48e234381bbb52c1efba`, version `0.17.0-alpha.21`.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances numériques fixées pour S16.
Ces versions sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les variables de fil demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Vérifier la fin de chaque phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer la sélection depuis les JSON S16 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py prepare $planS16 --expected-plan-sha $empreinteS16 --zero local/profil-centre/zero --profiles $profils --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --output local/arrets-nuisances/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et écrit `plan.json`, depuis les seuls JSON et leurs sceaux.
Elle fixe les vingt cas, sans lire pixels ou vérité et sans suivre un chemin arbitraire.
Une empreinte SHA-256 identifie les octets du fichier ; elle ne lui donne pas une qualité scientifique.

2. Calculer l’empreinte du seul plan de trace préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\arrets-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** L’empreinte contient `64` caractères hexadécimaux liés aux octets du plan.

3. Rejouer les vingt cas sans changer leur calcul.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py trace local/arrets-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/arrets-nuisances/trace
$LASTEXITCODE
```

**À vérifier.** Une trace complète rend `0` et écrit `trace.json` avec son journal `progress.jsonl`.
Les diagnostics ne sont libérés qu’après les vingt reproductions complètes.
Un code `2` signale incident, porte échouée ou produit incomplet ; conserver messages et produits partiels.

4. Calculer l’empreinte du seul reçu final à résumer.

```powershell
$empreinteTrace = (Get-FileHash .\local\arrets-nuisances\trace\trace.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace
```

**À vérifier.** Un reçu incomplet ne devient pas une trace interprétable parce que son empreinte est calculable.

5. Résumer la trace sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py summarize local/arrets-nuisances/trace/trace.json --expected-trace-sha $empreinteTrace --output local/arrets-nuisances/summary
$LASTEXITCODE
```

**À vérifier.** Une synthèse complète rend `0` et crée `summary.json`, `report.md` bilingue et `stops.svg` décrit.
Cette phase utilise la bibliothèque standard ; elle ne lit ni pixels ni vérité et ne produit aucune covariance.

6. Lire les comptes et les portes du reçu final.

```powershell
$synthese = Get-Content .\local\arrets-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, products_valid, exit_code, equivalence_gate_passed, diagnostics_released, diagnostics_complete, sources_unchanged, inputs_unchanged, native_modules_imported_by_summarize, truth_opened, truth_hashed | ConvertTo-Json
$synthese | Select-Object best_cell_selected, historical_decisions_changed, new_covariance_computed, physical_cause_inferred, real_images_authorized, global_minimum_verified, old_receipts_requalified | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\arrets-nuisances\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-nuisance-stop-summary-1`.
Les schémas du plan et de la trace sont `gar-stellar-nuisance-stop-plan-1` et `gar-stellar-nuisance-stop-trace-1`.
Un produit complet conserve vingt cas, correspondances et diagnostics, sans centre libre ou évaluation supplémentaire du modèle.
Un champ absent reste absent, jamais zéro.

### Garder les limites du diagnostic

Une réussite du solveur ne démontre pas l’absence d’une amélioration possible.
Une relation entre un arrêt et les cas connus reste descriptive, sans probabilité de cause ou validation réelle.
La trace ne sélectionne aucun meilleur point et ne réadmet aucun résultat.
Elle ne crée aucun nouveau centre, intervalle, diagnostic de covariance ou réglage alternatif.
Une reproduction des sorties conservées ne reconstitue pas les bits d’un ancien vecteur TRF non enregistré.

| Incident | Action utile |
|---|---|
| Empreinte, filiation, phase ou résultat conservé différent | Arrêter la préparation ; garder la différence, sans substitution. |
| Une reproduction complète échoue | Arrêter ; conserver raisons, cas produits et cas non traités, sans extraire les diagnostics. |
| Champ d’arrêt requis absent ou non fini | Garder l’état incomplet ; ne pas inventer une valeur. |
| Refus avant création de dossier | Conserver `stderr` et le code d’échec. |
| Incident après création de dossier | Garder le journal, `failure.json` éventuel et les produits partiels. |

Aucun réglage n’est autorisé après le début des rejeux.
H2 réel, réadmission, horloge, identité, mouvement et grande fouille restent hors de ce lot.

**Petite vérification.** Les vingt portes précèdent la lecture des vingt diagnostics.
Un appel d’observation ne doit pas ajouter une évaluation au modèle.
Un message de réussite n’est pas une preuve de minimum global.

### Bilan du 17 décembre 2026

Le gel `204269c375b51078e69e48e234381bbb52c1efba` a précédé les rejeux ; aucun code scientifique n’a changé après ce gel.
L’outil conserve le SHA-256 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
Une première passe comptait `53` tests réussis et un échec sur la grille d’un exemple de test.
Cette grille a été corrigée, puis le contrôle ciblé repris ; les `54` tests réussissent dans la copie propre.
La préparation, la trace et la synthèse sont complètes et rendent toutes `0`, dans cet ordre.

| Objet constaté dans les reçus | Nombre |
|---|---:|
| Images fictives conservées | `3` |
| Rejeux de nuisance / reproductions complètes | `20 / 20` |
| Diagnostics libérés après la porte globale | `20` |
| Ajustements libres du centre | `0` |
| Évaluations supplémentaires de modèle / résidu / Jacobien / gradient | `0 / 0 / 0 / 0` |

La revue interne a confirmé les vingt dictionnaires complets et les diagnostics, sans réévaluation du modèle.
Aucune borne active n’est relevée dans ces cas.
Les évaluations habituelles nécessaires aux vingt rejeux restent comptées ; le relais n’en ajoute aucune.
Les références des résultats n’ont été lues pour leurs diagnostics qu’après les vingt correspondances complètes.

| Groupe de cas conservé | Nombre | `status` du solveur | Arrêt indiqué | `nfev / njev` |
|---|---:|---:|---|---|
| Cas connus sans changement | `19` | `3` | `xtol`, critère de petit pas | `11–14 / 1` |
| Premier témoin à gain | `1` | `2` | `ftol`, critère de variation du coût | `5 / 5` |

Ces statuts internes du solveur sont distincts du code de retour des commandes, ici `0`.
Les compteurs du solveur ne remplacent pas le compteur S16 des appels résiduels.
`success=true` décrit un critère d’arrêt satisfait, sans garantir un petit gradient ou un minimum.
Les valeurs rapportées d’`optimality` dépassent `gtol=1e-8` pour les vingt cas.
Ce nombre n’est ni une erreur de centre ni une précision en pixels.
Les messages expliquent un arrêt numérique ; aucune cause physique ou qualification réelle n’en découle.

`complete`, `products_valid`, `equivalence_gate_passed`, `diagnostics_released` et `diagnostics_complete` valent `true` au dernier contrôle d’intégrité.
`sources_unchanged` et `inputs_unchanged` valent aussi `true`.
`truth_opened`, `truth_hashed` et `native_modules_imported_by_summarize` valent `false`.
`best_cell_selected`, `historical_decisions_changed`, `new_covariance_computed`, `physical_cause_inferred`, `real_images_authorized`, `global_minimum_verified` et `old_receipts_requalified` valent `false`.
La trace décrit trois nuisances après projection de quatre coefficients ; aucune covariance de centre ou nouvelle admission n’est produite.
La sélection connue reste exploratoire ; elle ne donne ni probabilité, performance générale ou validation de H2 réel.
Le nouveau vecteur `x` est conservé dans ce rejeu.
Le vecteur TRF exact de S16 n’avait pas été enregistré ; ses bits restent inconnus.
Aucune nouvelle position n’est adoptée ; la cause de ces arrêts reste inconnue.
Un futur contrôle des dérivées et de l’échelle numérique reste à préparer dans un plan distinct.

Les lectures des seuls reçus JSON et du rapport synthétique autorisés ont été vérifiées, sans commande scientifique supplémentaire.
Les `85` chapitres précédents sont conservés octet par octet ; les six blocs PowerShell restent identiques dans les quatre textes.
Les dix cibles locales des guides et leurs ancres ont été vérifiées.
Le schéma conceptuel public reste distinct de la synthèse calculée ; ses rendus large et étroit ont été inspectés.
Les preuves restent dans `local/s2d17-control/docs/`.
Cette revue n’est ni un audit global d’accessibilité, un essai clavier du lecteur GitHub ou un essai débutant.

## 87. Comparer les pas de dérivée sans changer le point ajusté

**But.** Examiner les dérivées à vingt points exacts reçus par S17, sans nouveau point adopté ou réglage corrigé.
Ce parcours accompagne `0.17.0-alpha.22`, équivalent de paquet `0.17.0a22`.
Le [guide illustré](AUDITER-DERIVEES-NUISANCES-T1.md) détaille les appels, les portes et la portée descriptive.
**État des exécutions : complet sur les vingt cas fictifs retenus.** Le bilan observé reste distinct de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les deux langues suivent les [règles de rédaction](REDACTION-ACCESSIBLE.md).
Le plan et la trace complète S17 doivent déjà être conservés, avec leur filiation S16/H14 intacte.
Aucune génération, image réelle, vérité, FITS, archive USB, requête astronomique ou écriture D: n’intervient.
La sélection connue reste exploratoire, sans aveugle ou mesure de performance générale.

### Comprendre une pente locale

Pour estimer une pente, on compare des valeurs proches.
Ici, les variations concernent les log-largeurs et `rho`, pas un déplacement du centre en pixels.
Un résidu est un écart pondéré entre modèle et données retenues.
Une colonne du Jacobien décrit sa variation lorsqu’un seul paramètre change.
Le principe de différence centrale est `(r(x+h)-r(x-h))/(2h)`.
Un stencil est l’ensemble des points utilisés ; `h` désigne le pas et `r` le vecteur résiduel.
Le pas relatif dépend du paramètre ; le pas absolu fixe directement sa taille dans ces coordonnées.
Les points réellement évalués et leurs séparations flottantes restent conservés, sans supposer un pas exactement représenté.

Les vingt références restent les vecteurs `x` reçus par S17, y compris le point final du témoin.
Les évaluations voisines sont diagnostiques ; aucun point n’est réajusté et aucun meilleur pas n’est choisi.

![Schéma conceptuel fictif : points fixes et vingt portes avant les pas absolus ; BVLS conservé, zéro TRF](images/derivees-nuisances-t1.svg)

**Lire sans image.** Vingt points conservés utilisent trois images fictives existantes.
Le résidu S16 est capturé sans lancer TRF ; BVLS résout encore ses coefficients linéaires.
Deux bases et trois colonnes relatives sont contrôlées pour chaque cas.
Les vingt portes précèdent les pas absolus `1e-8`, `1e-6`, `1e-4`, `1e-3`.
La charge prévue totalise `660` résidus/BVLS et `20` PRF fixes, soit `680` PRF.
`640` vecteurs sont conservables après capture ; vingt préparations gardent leur absence de vecteur, sans appel pour la combler.
Ce dessin ne contient ni dérivée mesurée, classement de stabilité ou capture d’application.

### Capturer la même fonction et passer les portes

Les sources S16/S17/H14/D7/PRF, centre imposé, guide, rayon, masque, pixels, médiane, proxy, bornes et paramètres restent inchangés.
La PRF décrit la réponse d’un point lumineux dans les pixels.
Seul `least_squares` est intercepté dans un espace de noms moteur copié.
L’interception garde la fonction résiduelle et son contexte, puis interrompt l’appel avant l’optimiseur original.
Elle utilise une exception privée distincte des classes interceptées par S16, sans faux résultat ou succès.
Une fermeture absente ou différente arrête le lot, sans version parallèle du résidu.

S16 a déjà évalué une PRF fixe et un résidu avec projection linéaire avant la capture.
Le vecteur de cette préparation initiale n’était pas retenu par S16.
Point, objectif, coefficients, bornes et compteur disponibles sont conservés, avec la raison de l’absence du vecteur.
Ne pas rejouer ou instrumenter cet appel pour combler l’absence.
BVLS, le solveur linéaire conservé, reste utilisé à chaque résidu ; TRF non linéaire n’est jamais lancé.

Au point reçu, deux évaluations de base doivent reproduire vecteurs float64, coefficients et bornes bit par bit.
Les bits sont les `0` et `1` utilisés pour représenter les nombres dans l’ordinateur.
Cette porte de déterminisme n’est pas un seuil binaire de stabilité des dérivées.
Résidu, coût et coefficients correspondent aussi aux champs S17 avec `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, égalité incluse.
Types, structures, compteurs et absences restent exacts ; aucun absent ou non-fini ne devient zéro.

Le Jacobien relatif reproduit trois colonnes avec le pas `1e-4`, les mêmes bornes et SciPy `1.18.1` épinglé.
`scipy.optimize._numdiff.approx_derivative` reçoit le résidu de base comme `f0` ; aucun nouvel appel implicite de base n’est permis.
Les remplacements de pas non représentables et les ajustements historiques aux bornes restent conservés.
Six nouveaux appels sont requis ; tous les éléments doivent correspondre au Jacobien S17 selon le même repère relatif `1e-10`.
Une seule porte échouée bloque les `80` Jacobiennes absolues prévues et garde ses preuves.
Après vingt reproductions, `relative-gate.json` est écrit et scellé ; les fermetures restent dans le même processus.

Les pas absolus suivent `[1e-8,1e-6,1e-4,1e-3]`, puis les colonnes log-largeur x, log-largeur y, `rho`.
Chaque Jacobien emploie six appels et le même `f0`.
Les deux points du stencil central doivent tenir dans les bornes originales.
Sinon, garder le refus non exécutable, sans clipping, déplacement ou remplacement unilatéral absolu.
Conserver points, vecteurs, coefficients et contraintes ; une contrainte différente rend la lecture d’une dérivée lisse indécidable.

### Compter sans promettre des données absentes

| Par cas, si les quatre pas sont exécutables | Résidus / BVLS |
|---|---:|
| Préparation S16 avant capture | `1` |
| Deux bases au point reçu | `2` |
| Colonnes relatives | `6` |
| Quatre Jacobiennes absolues | `24` |
| Total | `33` |

| Charge totale prévue | Nombre |
|---|---:|
| Résidus / projections BVLS | `660 / 660` |
| PRF fixes / total PRF | `20 / 680` |
| Appels TRF / nouveaux centres libres | `0 / 0` |
| Résidus avant porte / après, au maximum | `180 / 480` |
| Vecteurs après capture / préparations sans vecteur | `640 / 20` |

Les vingt préparations gardent une absence explicite ; ne pas promettre `660` vecteurs stockés.
Un incident ou stencil refusé réduit la charge ; ces plafonds ne sont pas des objectifs de consommation.
Les résultats historiques restent distincts des nouvelles évaluations diagnostiques.
### Préparer, auditer et résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les vingt calculs réservés.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances numériques fixées.
Les versions sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les variables demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Vérifier la fin de chaque phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les JSON S17 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS17 = 'local/arrets-nuisances/plan/plan.json'
$traceS17 = 'local/arrets-nuisances/trace/trace.json'
$empreinteS17 = (Get-FileHash $planS17 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace = (Get-FileHash $traceS17 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py prepare $planS17 --expected-plan-sha $empreinteS17 --trace $traceS17 --expected-trace-sha $empreinteTrace --output local/derivees-nuisances/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et crée `plan.json`, depuis les seuls JSON.
Elle épingle les vingt points et leur filiation, sans pixels ou vérité.

2. Calculer l’empreinte du seul plan d’audit préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\derivees-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Auditer les points fixes, puis les pas absolus après la porte globale.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py audit local/derivees-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/derivees-nuisances/audit
$LASTEXITCODE
```

**À vérifier.** Un audit complet rend `0` et conserve `audit.json`, `relative-gate.json`, son sceau et `progress.jsonl`.
Les pas absolus commencent dans ce même processus, après les vingt portes réussies seulement.
Un code `2` garde l’incident, les résultats partiels et les évaluations non exécutées, sans nouvel essai réglé.

4. Calculer l’empreinte du seul reçu d’audit final.

```powershell
$empreinteAudit = (Get-FileHash .\local\derivees-nuisances\audit\audit.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit
```

**À vérifier.** Un fichier incomplet ne devient pas interprétable parce que son empreinte est calculable.

5. Résumer sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/audit_stellar_nuisance_derivatives.py summarize local/derivees-nuisances/audit/audit.json --expected-audit-sha $empreinteAudit --output local/derivees-nuisances/summary
$LASTEXITCODE
```

**À vérifier.** Une synthèse complète rend `0` et écrit `summary.json`, `report.md` bilingue et `derivatives.svg` décrit.
Elle utilise seulement la bibliothèque standard et le reçu final, sans vérité ou nouveau calcul du modèle.

6. Lire les comptes et le rapport conservés.

```powershell
$synthese = Get-Content .\local\derivees-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\derivees-nuisances\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-nuisance-derivative-summary-1`.
Les schémas du plan et de l’audit sont `gar-stellar-nuisance-derivative-plan-1` et `gar-stellar-nuisance-derivative-audit-1`.
Les absences et refus restent explicites, sans vecteur inventé ou valeur remplacée par zéro.

### Lire les différences sans adopter un pas

Chaque cas présente un Jacobien relatif et quatre Jacobiennes absolues.
Les différences de colonnes sont normalisées par `max(1,norme(a),norme(b))`.
La norme est ici la longueur euclidienne du vecteur.
Les six paires entre pas absolus et leurs quatre comparaisons au relatif restent conservées pour chaque colonne.
Aucun seuil binaire de stabilité ou choix du meilleur pas n’est ajouté.
La répétition binaire de la base est une porte de reproduction distincte, sans classement stable/instable des dérivées.

Un accord entre pas ne fournit pas une dérivée exacte.
Un désaccord ne sépare pas les effets de PRF, conversion, arithmétique et BVLS.
Les témoins analytiques `r(u)=u` et `r(u)=1000+u`, au point `(0.37,-0.21,1e-11)`, ont pour Jacobien exact l’identité.
Ils examinent représentation et stencil ; ils ne calibrent pas une PRF ou un instrument.

Ne recalculer aucun gradient global, covariance, nouveau minimum ou précision instrumentale.
Aucun ancien reçu n’est requalifié ; aucun nouveau point, pas ou résultat n’est adopté.
H2 réel et la réadmission restent différés ; aucune cause physique ou validation réelle n’est déduite.
Garder les incidents, contraintes, champs absents et preuves de porte, sans régler la recette après le début de l’audit.

**Petite vérification.** Zéro TRF ne signifie pas zéro solveur : BVLS reste utilisé.
Le point fixé reste celui reçu par S17, même quand le pas change.
Les préparations sans vecteur gardent leur absence, sans appel pour la combler.

### Bilan observé le 17 décembre 2026

La copie propre passe `34` tests ; les phases `prepare`, `audit` et `summarize` se terminent avec le code `0`.
Les sources et entrées restent inchangées ; la synthèse n’importe aucun moteur numérique.
Le gel publié est `e2f8a01d85bae8a2b6dba457c6c95a23a8b859d5`.
L’outil conserve SHA-256 `e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452`.
Ce gel précède les calculs réservés ; la recette et les seuils restent ceux déclarés.

Les `20` bases répétées sont identiques bit par bit et les `20` Jacobiennes relatives reproduisent S17.
La porte globale est scellée avant les `80` Jacobiennes absolues, toutes calculées.
Aucune contrainte linéaire ne change dans les comparaisons conservées.

| Compte observé | Nombre |
|---|---:|
| Résidus / projections BVLS | `660 / 660` |
| PRF fixes / total PRF | `20 / 680` |
| Appels TRF / nouveaux centres libres | `0 / 0` |
| Vecteurs après capture / préparations sans vecteur | `640 / 20` |
| Comparaisons de colonnes | `600` |
| Jacobiennes absolues non exécutables | `0` |

Les vingt absences initiales restent déclarées ; aucun appel ne les comble.
Les différences numériques sont conservées sans meilleur pas choisi ou seuil binaire de stabilité.
Les colonnes absolues restent proches dans ce lot ; la colonne `rho` relative diffère pour les dix-neuf cas connus.

| Comparaison descriptive | Distance normalisée, sans unité |
|---|---:|
| Entre pas absolus, toutes colonnes | au plus `1,684e-6` |
| Relatif/absolus, `rho`, dix-neuf cas connus | environ `0,823` à `1,033` |
| Relatif/absolus, log-largeurs, dix-neuf cas connus | au plus `1,55e-6` |
| Relatif/absolus, `rho`, témoin unique | environ `4,90e-9` à `6,63e-7` |

Ces distances ne sont ni probabilités, seuils d’admission ou erreurs de centre en pixels.
Aucun pas exact ou meilleur n’est établi ; la recette historique reste inchangée.
Ce contraste ne démontre aucune cause physique ou lien causal avec `xtol`, l’arrêt sur un petit pas.
La suite exige un nouveau plan pour une intervention distincte sur le seul pas de `rho`.
Ce bilan ne valide ni dérivée exacte, minimum global, covariance, précision instrumentale ou H2 réel.
Aucun résultat historique ou point ajusté n’est remplacé.

## 88. Essayer un autre pas de rho depuis les mêmes nuisances initiales

**But.** Comparer vingt témoins d’adaptateur à vingt interventions sur le seul pas de `rho`.
Ce parcours accompagne `0.17.0-alpha.23`, équivalent de paquet `0.17.0a23`.
Le [plan S2D-19](../ROADMAP.md#t1-s2d-19--changer-seulement-le-pas-de-rho-dans-un-essai-séparé) fixe le domaine avant les calculs.
**État des exécutions : complet sur les vingt cas fictifs connus.** Le bilan observé reste distinct de la charge prévue.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer les deux départs identiques avant de préparer les outils.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan et de l’audit S18 complets, de leur filiation S17/S16/H14 et des trois images fictives déjà conservées.
Le [guide S18](AUDITER-DERIVEES-NUISANCES-T1.md) décrit ce parcours préalable.
Aucune génération, image réelle, FITS, vérité, archive USB, requête astronomique ou écriture D: n’intervient.
L’outil séparé `examples/probe_stellar_rho_step.py` n’ajoute aucune commande `gar`.

### 88.1. Repartir de la même ligne

Pour comparer deux façons de calculer, elles doivent partir de la même ligne.
Ici, les deux variantes reprennent les nuisances initiales originales S16 pour chacun des vingt cas.
Elles ne reprennent ni le résultat du témoin, ni le point final `x` reçu par S17.
Aucun résultat favorable ne fournit un meilleur départ au second calcul.

Les nuisances sont trois paramètres de forme : les deux log-largeurs et `rho`.
Leur ajustement garde le centre imposé, les pixels, poids, masque, guide, fond et modèle historiques.
Le pas d’une dérivée indique comment le calcul examine des valeurs voisines.
Changer ce pas ne déplace pas directement le centre en pixels.
Pendant TRF, les trois paramètres de forme peuvent évoluer.
Seule la règle du pas de dérivation de `rho` change ; les valeurs finales des log-largeurs peuvent donc différer.

![Schéma conceptuel fictif : deux variantes repartent des nuisances initiales S16, après une porte globale de vingt témoins](images/pas-rho-t1.svg)

**Lire sans image.** Vingt cas connus utilisent trois images fictives existantes.
Vingt témoins d’adaptateur doivent d’abord reproduire entièrement les résultats S16.
Leur porte globale est scellée avant vingt interventions.
Les deux branches repartent des mêmes nuisances initiales S16.
L’intervention fixe seulement le pas nominal de `rho` à `1e-4` ; les règles des log-largeurs restent historiques.
Les quarante ajustements au maximum sont prévus, sans résultat mesuré dans le dessin.

### 88.2. Vérifier le relais avant l’intervention

Les sources S16, S17, S18, H14, D7 et PRF restent inchangées et épinglées.
Un espace de noms moteur copié reçoit un relais local de `least_squares`.
Ce relais appelle le véritable solveur non linéaire TRF, avec un Jacobien callable séparé.
Le Jacobien décrit la variation des résidus, écarts pondérés entre modèle et données retenues.
Ici, « callable » désigne une fonction que le solveur appelle pour obtenir ce Jacobien.
BVLS, le solveur linéaire historique, reste utilisé pour les coefficients à chaque résidu.

Le relais garde seulement les résidus réellement évalués, sans les modifier ou supprimer un appel.
Ce cache neuf pour chaque ajustement fournit uniquement `f0`, le résidu déjà calculé au même point float64 exact.
Un `f0` absent, non fini ou associé à un autre point arrête le calcul.
Aucun appel supplémentaire ne le remplace ; les six points du stencil sont toujours de vraies évaluations.
Un stencil est l’ensemble des points voisins employés pour approcher une dérivée.
La préparation et la réévaluation finale habituelles S16 restent conservées.

Le témoin utilise le même calcul historique à trois points, avec pas relatif `1e-4`, base réelle et bornes identiques.
Chaque Jacobien exige six nouveaux résidus, sans appel caché pour recalculer `f0`.
Les vingt dictionnaires complets S16 doivent être reproduits avant toute intervention.
Pour les flottants finis, la porte exige `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, égalité incluse.
Structures, types, compteurs, raisons, statuts et absences restent exacts.
Un seul désaccord conserve sa preuve et bloque les vingt interventions.

### 88.3. Changer seulement une règle de pas

L’intervention fixe une magnitude nominale absolue de `1e-4` pour `rho`.
Le pas de `rho` est sans unité ; ce n’est pas une distance en pixels.
Cette taille reprend celle des dérivées centrées historiques ; elle n’est pas un meilleur pas sélectionné dans S18.
Les deux log-largeurs gardent exactement leur règle relative historique, au même point de chaque nouveau Jacobien.
Le SciPy `1.18.1` épinglé calcule les pas historiques ; seule la magnitude de la composante `rho` est remplacée.
Son signe historique reste conservé, avec la convention SciPy à zéro.

Le vecteur mixte passe au même calcul à trois points, avec `f0` réel et bornes historiques.
SciPy garde son ajustement aux bornes, central ou unilatéral.
Les points et séparations réellement employés restent enregistrés.
Aucun clipping manuel, autre taille de secours, modèle différent ou nouveau départ n’est ajouté.
Un ancien Jacobien absent sur la nouvelle trajectoire n’est pas inventé pour comparer les colonnes.

| Paramètre conservé | Valeur |
|---|---|
| Solveur / échelle / perte | `trf / jac / linear` |
| Tolérances / maximum `nfev` | `1e-8 / 300` |
| Budget de résidus par ajustement | `4000` |
| Nouveau pas nominal de `rho` | `1e-4` |
| Départs communs aux deux variantes | nuisances initiales originales S16 |

Le `diff_step` historique transmis au TRF reste enregistré ; le callable définit la règle mixte du nouveau profil.
Les deux variantes conservent les résultats disponibles, échecs, bornes et raisons des cas non traités.
Le contrôle des comptes vérifie `residual_calls=2+nfev+6*njev` lorsque ces champs existent.
Code `0` signifie registre complet, sans garantir convergence de tous les cas ou validation scientifique.

### 88.4. Préparer, contrôler, intervenir et résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les quarante ajustements prévus.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances fixées.
Versions : Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Les variables demandent un fil de calcul, sans garantir son application.

Surveiller chaque vrai processus, avec limite de `600` secondes par phase.
Garder un pic inférieur à `4` Gio, plus de `1` Gio disponible et plus de `3` Gio libres sur C:.
Vérifier la fin d’une phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les seuls JSON S18.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS18 = 'local/derivees-nuisances/plan/plan.json'
$auditS18 = 'local/derivees-nuisances/audit/audit.json'
$empreinteS18 = (Get-FileHash $planS18 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAudit = (Get-FileHash $auditS18 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py prepare $planS18 --expected-plan-sha $empreinteS18 --audit $auditS18 --expected-audit-sha $empreinteAudit --output local/pas-rho/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et écrit `plan.json`, sans pixels ou vérité.

2. Calculer SHA-256 du seul plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\pas-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Exécuter les vingt témoins avant toute intervention.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py controls local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/pas-rho/controls
$LASTEXITCODE
```

**À vérifier.** Une porte complète rend `0` et conserve `controls.json` avec `controls-seal.json`.

4. Exécuter les interventions après vérification du sceau des témoins.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py intervene local/pas-rho/plan/plan.json --expected-plan-sha $empreintePlan --controls local/pas-rho/controls --output local/pas-rho/intervention
$LASTEXITCODE
```

**À vérifier.** Le registre complet rend `0` et conserve `intervention.json`, même avec des échecs numériques déclarés.

5. Calculer SHA-256 du seul registre final.

```powershell
$empreinteIntervention = (Get-FileHash .\local\pas-rho\intervention\intervention.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention
```

**À vérifier.** Une empreinte calculable ne rend pas un registre incomplet interprétable.

6. Résumer sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/probe_stellar_rho_step.py summarize local/pas-rho/intervention/intervention.json --expected-intervention-sha $empreinteIntervention --output local/pas-rho/summary
$LASTEXITCODE
```

**À vérifier.** La synthèse complète rend `0` et écrit `summary.json`, `report.md` et `rho-step.svg` décrit.

7. Lire les comptes et le rapport conservés.

```powershell
$synthese = Get-Content .\local\pas-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\pas-rho\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-rho-step-summary-1`.
Les autres schémas sont `gar-stellar-rho-step-plan-1`, `gar-stellar-rho-step-controls-1` et `gar-stellar-rho-step-intervention-1`.
Code `2` signale une porte échouée, un incident ou un produit incomplet.
Garder stderr avant création du dossier, puis les preuves d’incident, progrès et cas bloqués disponibles.
Aucun nouvel essai réglé ne remplace un refus.

### 88.5. Comparer les coûts sans adopter une recette

Le coût `Q` est la somme des carrés des résidus pondérés, avec le même centre et les mêmes données.
Le résumé conserve vingt paires, leurs différences signées, statuts, bornes et diagnostics disponibles.
La distance relative des coûts utilise `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
Le repère H1 déjà déclaré `1e-6`, égalité incluse, distingue accord, baisse au-delà du repère et hausse.
Il reste distinct de la porte de reproduction `1e-10` et des seuils historiques d’admission.
Les échecs et champs absents restent distincts et inconnus, sans remplacement par zéro.

Un coût inférieur au même centre serait un contre-exemple au minimum global ancien dans ce modèle.
Il ne qualifierait ni un instrument, une précision absolue ou une cause physique.
Aucun meilleur pas, nouveau centre, covariance ou réadmission n’est choisi.
Les vingt cas sont connus et exploratoires, sans aveugle ou nouveau banc de validation indépendant.
La généralisation exige un banc nouveau déclaré avant analyse.
H2 réel et la grande fouille restent différés ; aucune recette corrective n’est adoptée automatiquement.

**Petite vérification.** Les deux variantes repartent de S16 initial, jamais du résultat du témoin.
Le cache ne remplace aucune des six évaluations du Jacobien.
Le repère `1e-10` reproduit ; le repère `1e-6` compare les coûts, sans admission.

### 88.6. Bilan observé le 17 décembre 2026

La première passe et la copie propre passent chacune `37` tests.
Les phases `prepare`, `controls`, `intervene` et `summarize` se terminent avec le code `0`.
Les sources et entrées restent inchangées ; la synthèse n’importe aucun moteur numérique.
Le gel publié est `e1cbed41740ca2fdfe5cb385b700bf00b901d7a3`.
L’outil conserve SHA-256 `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
Ce gel précède les quarante ajustements, sans changement de recette après leur début.

Les vingt témoins reproduisent les dictionnaires complets S16 avant le sceau global et les vingt interventions.
Les deux branches repartent des nuisances initiales S16 ; les centres imposés restent identiques.
Les quarante diagnostics sont complets ; aucun échec numérique ou borne active n’est enregistré.

| Compte observé | Témoins | Interventions |
|---|---:|---:|
| Ajustements TRF | `20` | `20` |
| Résidus totaux, avec préparation et réévaluation finale S16 | `439` | `663` |
| Jacobiennes callables | `24` | `89` |
| Diagnostics complets | `20` | `20` |

Le total atteint `40` appels TRF ; chaque Jacobien conserve ses six évaluations résiduelles.

| Comparaison des coûts au repère `1e-6` | Nombre |
|---|---:|
| Baisse au-delà du repère | `19` |
| Accord dans le repère, égalité incluse | `1` |
| Hausse au-delà du repère | `0` |
| Échec / coût absent | `0 / 0` |

Les vingt interventions s’arrêtent sur `ftol`, critère de variation du coût, avec le statut `2`.
Le nombre `optimality` est une mesure numérique liée au gradient, utilisée par le solveur pour son arrêt.
Il dépasse `1e-8` pour les vingt interventions ; ce n’est ni une erreur de centre ni une précision en pixels.
Ces arrêts ne prouvent aucun nouveau minimum global.
Les critères de variation du coût et de gradient sont distincts ; un arrêt `ftol` ne garantit pas un petit gradient.

Les baisses sont observées dans les dix-neuf cas connus ; elles ne valident pas un nouveau banc indépendant.
Ces contre-exemples numériques montrent que les dix-neuf anciennes solutions ne sont pas globales dans ce modèle.
Les anciens reçus indiquaient déjà `global_nuisance_minimum_verified=false` ; ils ne certifiaient aucun minimum global.
La revue confirme ces baisses et l’accord, sans certifier de nouveau minimum.
Un coût plus faible signifie des écarts modèle-image globalement réduits au même centre imposé.
Il ne correspond pas à un objet nouvellement détecté et ne démontre aucune cause physique ou qualification réelle.
Le prochain contrôle recommandé concerne la carte H2 fictive avec ce profil séparé, sans autre réglage.
Il n’est pas exécuté dans ce lot.
Aucun meilleur pas, nouveau centre, covariance, réadmission ou réglage correctif n’est adopté.
H2 réel et la grande fouille restent différés.

## 89. Cartographier un centre fictif avec le profil rho séparé

**But.** Examiner seize surfaces H2 fictives avec la règle de pas `rho` S19, sans autre réglage.
Ce parcours accompagne `0.17.0-alpha.24`, équivalent de paquet `0.17.0a24`.
Le [plan S2D-20](../ROADMAP.md#t1-s2d-20--cartographier-le-centre-fictif-avec-le-profil-rho-séparé) fixe sélection, porte et limites avant les calculs.
**État des exécutions : registre fictif complet.** Les `400` cellules et la synthèse sont calculées ; la portée reste exploratoire.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer la grille et la porte avant de préparer les outils.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan et de la comparaison S16, de leur filiation H14 et des reçus S19 complets.
Les guides [S16](PROFILER-INFORMATION-CENTRE-T1.md) et [S19](ESSAYER-PAS-RHO-T1.md) décrivent ces préalables.
Les quatre images fictives existent déjà ; aucun générateur n’est lancé dans ce parcours.
Aucune image réelle, FITS, vérité lue ou hachée, archive USB, requête astronomique ou écriture D: n’intervient.
L’outil séparé `examples/profile_stellar_rho_information.py` n’ajoute aucune commande `gar`.

### 89.1. Lire une carte sans choisir une nouvelle position

Imagine une grille placée autour du centre déjà ajusté et conservé.
Chaque case impose un petit décalage du centre ; le calcul ajuste ensuite la forme et le fond.
La carte décrit comment le coût change quand ces paramètres compensent le décalage.
Le coût `Q` est la somme des carrés des écarts pondérés entre modèle et image.
Une carte moins haute n’est pas une nouvelle détection ou une précision instrumentale.

Le centre de la grille reste celui de la baseline historique, jamais une vérité du générateur.
Une baseline est le résultat de référence conservé avant cette expérience.
Les décalages `dx` et `dy` parcourent `[-0.5,-0.25,0,0.25,0.5]` en pixels.
L’ordre reste groupe, puis `dx` extérieur croissant et `dy` intérieur croissant.
Chaque cellule repart des nuisances originales de sa baseline, jamais du zéro ajusté ou d’une cellule voisine.
Les nuisances sont trois paramètres de forme dont les valeurs peuvent évoluer.
TRF, le solveur non linéaire, les ajuste avec un centre imposé.
BVLS, le solveur linéaire, résout les coefficients du fond et de la réponse.

![Schéma conceptuel fictif : seize zéros vérifiés dans les deux sens avant quatre lots de quatre-vingt-seize cellules](images/carte-centre-rho-t1.svg)

**Lire sans image.** Une grille de cinq lignes et cinq colonnes représente les décalages en pixels.
Sa case centrale `(0,0)` porte le centre historique conservé.
Seize origines doivent reproduire le coût historique, sans hausse ou baisse hors repère.
Leur sceau global précède les quatre lots de `96` cellules non nulles.
Les `16` zéros font partie des `400` ajustements maximum ; ils ne s’y ajoutent pas.
Le schéma ne montre aucune surface mesurée, meilleure position ou capture d’application.

### 89.2. Garder le mécanisme S19

Le [profil séparé S19](ESSAYER-PAS-RHO-T1.md) conserve un pas nominal absolu `rho` de `1e-4`.
Une log-largeur est un codage logarithmique qui garde une largeur positive.
Les deux log-largeurs gardent leurs règles relatives historiques ; les trois paramètres de forme peuvent évoluer.
Le pas de `rho` est sans unité, sans déplacement direct du centre en pixels.
Le signe SciPy et ses ajustements aux bornes restent conservés, avec six vraies évaluations résiduelles par Jacobien.
Un Jacobien décrit comment les écarts changent quand un paramètre varie.
Le cache par ajustement fournit seulement `f0`, résidu réellement calculé au même point en `float64`.
`float64` désigne des nombres sur `64` bits ; ce format permet de retrouver exactement le point numérique conservé.
Aucun appel n’est supprimé ou ajouté implicitement pour fournir cette base.

TRF, BVLS, modèle, tolérances et budgets restent ceux de S16/S19.
L’adaptateur exact `rho_absolute` S19 est fourni dans un espace de noms moteur copié à la fonction S16 inchangée.
Les sources historiques, seuils, anciens résultats et recettes restent préservés.
Le SHA-256 S19 épinglé est `b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0`.
Un mécanisme différent exigerait de nouveaux témoins avant les cellules, sans adaptation silencieuse.

### 89.3. Passer la porte bilatérale des seize zéros

Chaque origine vérifie deux coûts contre `Q0` historique : la reconstruction à coefficients historiques et le coût final zéro.
La porte exige `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb)) <= 1e-6`, égalité incluse.
Elle agit dans les deux sens : une baisse hors repère échoue aussi.
Le plancher `1` concerne les coûts faibles ; ce repère n’est pas une précision instrumentale.
Une amélioration ne fournit donc pas une nouvelle baseline adoptée pour faire passer la porte.

Conserver `Q0`, coût reconstruit, coût fixe, projection initiale, coût final et différences signées.
Les états, diagnostics, bornes et absences restent explicites.
Un échec ou incident bloque les `384` cellules non nulles avec leurs raisons.
Les origines terminées et non traitées restent conservées.
Les seize reproductions sont scellées avant toute cellule non nulle.
Aucun `Q0`, bloc marginal `Cc` ou facteur `I` historique n’est remplacé.

| Charge prévue | Nombre |
|---|---:|
| Images : `c0-r0`, `c0-noiseless`, `c7-r0`, `c7-noiseless` | `4` |
| Groupes par image / surfaces | `4 / 16` |
| Grille par surface | `5×5 = 25` cellules |
| Zéros inclus, en premier | `16` |
| Autres cellules par image / total | `96 / 384` |
| Maximum d’ajustements | `400` |

Un incident réduit la charge ; ces plafonds ne sont pas des objectifs de consommation.
Un code `0` décrit un registre complet, sans garantir convergence de toutes les cellules ou validation scientifique.

### 89.4. Préparer, vérifier les zéros et calculer les quatre lots

**Recette exécutée sur les chemins de contrôle locaux.** Vérifier chaque résultat avant la phase suivante.
La préparation, les seize zéros, les quatre lots et la synthèse sont complets sur ces chemins.
Le premier `profile` était bloqué avant pixels et ajustements ; la reprise du 21 décembre conserve cet incident.
Les quatre lots repris et la synthèse terminent avec le code `0`, sans réglage après résultat.
**Conditions supplémentaires.** Publier et sceller code, tests et environnement avant les `400` cellules prévues.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances fixées.
Versions : Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Les variables demandent un fil de calcul, sans garantir son application.

Surveiller chaque vrai processus, avec limite de `600` secondes par phase.
Garder un pic inférieur à `4` Gio, plus de `1` Gio disponible et plus de `3` Gio libres sur C:.
Vérifier la fin d’une phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer le plan depuis les seuls JSON vérifiés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$planS19 = 'local/pas-rho/plan/plan.json'
$interventionS19 = 'local/pas-rho/intervention/intervention.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteS19 = (Get-FileHash $planS19 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteIntervention = (Get-FileHash $interventionS19 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py prepare $planS16 --expected-plan-sha $empreinteS16 --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --s19-plan $planS19 --expected-s19-plan-sha $empreinteS19 --intervention $interventionS19 --expected-intervention-sha $empreinteIntervention --output local/carte-centre-rho/plan
$LASTEXITCODE
```

**À vérifier.** La préparation complète rend `0` et écrit `plan.json`, sans pixels ou vérité.
Elle vérifie aussi les anciens `400` résultats, les vingt témoins scellés S19 et les vingt interventions avant pixels.

2. Calculer SHA-256 du seul plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\carte-centre-rho\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 fournit `64` caractères hexadécimaux liés aux octets, sans qualification scientifique.

3. Exécuter les seize zéros avant les autres cellules.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py zero local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --output local/carte-centre-rho/zero
$LASTEXITCODE
```

**À vérifier.** La porte réussie rend `0` et conserve `zero.json` avec `zero-seal.json`.
Une baisse hors repère bloque aussi la suite ; ne pas remplacer la baseline.

4. Calculer les `96` cellules non nulles de l’image `0`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 0 --output local/carte-centre-rho/image-0
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et écrit `profile.json` avec `profile-seal.json` dans `image-0`.

5. Calculer les `96` cellules non nulles de l’image `1`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 1 --output local/carte-centre-rho/image-1
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-1`.

6. Calculer les `96` cellules non nulles de l’image `2`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 2 --output local/carte-centre-rho/image-2
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-2`.

7. Calculer les `96` cellules non nulles de l’image `3`.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py profile local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --image-index 3 --output local/carte-centre-rho/image-3
$LASTEXITCODE
```

**À vérifier.** Un registre complet rend `0` et garde les deux fichiers dans `image-3`.

8. Assembler les reçus scellés sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/profile_stellar_rho_information.py summarize local/carte-centre-rho/plan/plan.json --expected-plan-sha $empreintePlan --zero local/carte-centre-rho/zero --profiles local/carte-centre-rho/image-0 local/carte-centre-rho/image-1 local/carte-centre-rho/image-2 local/carte-centre-rho/image-3 --output local/carte-centre-rho/summary
$LASTEXITCODE
```

**À vérifier.** La synthèse complète rend `0` et conserve `summary.json`, `report.md` et `surface.svg` décrit.

9. Lire les états et les comptes conservés.

```powershell
$synthese = Get-Content .\local\carte-centre-rho\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, exit_code, zero_gate_passed | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\carte-centre-rho\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-rho-information-summary-1`.
Les autres schémas sont `gar-stellar-rho-information-plan-1`, `gar-stellar-rho-information-zero-1` et `gar-stellar-rho-information-profile-1`.

### 89.5. Lire la carte et traiter un arrêt

Comparer les `400` états aux mêmes identifiants S16 ; conserver toutes les différences signées.
Le coût fixe, la projection linéaire initiale et le coût final décrivent des étapes différentes.
Leur baisse ne doit pas être confondue.
La prédiction Gauss–Newton locale réutilise `I × deltaᵀ Cc⁻¹ delta`, seulement si ses prérequis historiques sont établis.
`delta` est le décalage imposé ; `Cc` est le bloc marginal centre historique.
Le facteur reste `I=max(1,Q0/(N-9))`, avec `N` valeurs retenues et les degrés de liberté historiques `N-9`.
Un bloc absent ou invalide rend la prédiction inconnue, sans zéro de remplacement.

Cette approximation locale n’est pas un Hessien non linéaire exact.
Aucune nouvelle covariance, probabilité, meilleure position, admission ou cause physique n’est calculée ou certifiée.
Les surfaces restent conditionnelles aux arrêts reçus, sans preuve de minimum global.
Les images et cas sont connus ; aucune validation indépendante ou généralisation ne découle de cette carte.
H2 réel et la grande fouille restent différés ; un nouveau domaine exige un banc déclaré avant analyse.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Empreinte ou filiation refusée | Reprendre le reçu exact et ses sources ; ne pas substituer un autre résultat |
| Porte zéro échouée, même par amélioration | Garder les valeurs et raisons ; les `384` autres cellules restent bloquées |
| Échec numérique ordinaire | Conserver la cellule, son état et ses diagnostics disponibles |
| Incident de source, données, cache ou ressources | Arrêter la phase ; garder les cellules restantes avec leur raison |
| Code `2` ou produit incomplet | Garder stderr avant dossier, puis les preuves de progrès et d’incident disponibles |

Aucun retry, autre départ ou pas de secours ne remplace un cas défavorable.
Une synthèse complète peut inclure des échecs numériques déclarés ; elle ne devient pas une réussite scientifique.

**Petite vérification.** Les seize zéros sont inclus dans les quatre cents cellules.
Une baisse hors repère échoue à la porte, comme une hausse.
Le zéro ajusté ne devient pas le départ des cellules voisines.

### 89.6. Point historique : arrêt partiel du 17 décembre 2026

Le premier essai compte `8` tests réussis et `6` erreurs de fixture liées au champ `group_order`.
Après correction de cette fixture, les `6` tests ciblés passent, puis les `14` passent dans la copie propre.
Le code scientifique reste inchangé ; la première passe n’était pas entièrement réussie.
Le gel publié est `9ceeee5b4d20c5079b7ced18bcb496640d906678`.
L’outil conserve SHA-256 `ba3d5bf45d052b9ff31e49a1525db82c8d1625b5606c0b5805174ad5e525ee0a`.

La préparation et les seize zéros se terminent avec le code `0`.
La revue confirme la porte bilatérale `1e-6`, avec un écart relatif maximal d’environ `1,4390475e-10`.
Aucune nouvelle baseline n’est adoptée.

| Objet constaté | État ou nombre |
|---|---:|
| Zéros calculés / ajustements de nuisances | `16 / 16` |
| Résidus, préparation et réévaluation finale incluses | `256` |
| Diagnostics complets | `16` |
| Cellules non nulles calculées | `0 / 384` |
| Synthèse et surfaces assemblées | non exécutées |

Les huit origines bruitées s’arrêtent sur `ftol`, statut `2`, critère de variation du coût.
Les huit sans bruit s’arrêtent sur `xtol`, statut `3`, critère de petit pas.
Ces arrêts ne certifient aucun minimum global.

Le premier `profile` de l’image `0` rend le code `2` avant lecture des pixels ou ajustement.
La garde refuse un dossier parent que le coordinateur n’avait pas préparé ; c’est un incident de coordination conservé.
Les gardes ne sont donc pas présentées comme globalement vides.
Le coordinateur crée ensuite ce parent et prépare un lanceur privé `v2` distinct, sans modifier les anciens helpers ou élargir leurs droits.
La clarification est publiée dans `20f7ec5` ; ce lanceur `v2` n’est pas exécuté.

Le seuil de quota de `50 %` restant est observé ; aucun autre calcul scientifique n’est lancé.
Les `384` cellules et la synthèse restent non exécutées ; les `400` cellules ne sont pas déclarées calculées.
La PR reste en brouillon et `main` conserve `0.17.0-alpha.23` à cet arrêt.
Les commandes prévues ci-dessus ne constituent pas une reproduction complète vérifiée.

Aucune carte nouvelle, covariance, meilleure position, admission ou généralisation n’est déduite des seuls zéros.
H2 réel et la grande fouille restent différés ; les résultats historiques sont conservés.
La reprise exige de suivre le plan et les preuves de cet arrêt, sans réglage après résultat.

### 7. Reprise complète du registre fictif, le 21 décembre 2026

Le plan de reprise est publié dans `7a8b7ea`, avant les nouveaux calculs.
Le lanceur `v2` termine les quatre lots de `96` cellules, puis la synthèse, avec le code `0`.
Ces cinq phases n’enregistrent aucun nouvel incident de garde.
Le premier arrêt de code `2` reste conservé ; les gardes ne sont pas présentées comme toujours vides.
Les seize zéros validés et les quatorze tests propres ne sont pas rejoués pendant cette reprise.
Les sources scientifiques, paramètres, anciennes mesures et références restent inchangés.

| Objet observé dans le registre final | Nombre |
|---|---:|
| Images fictives / surfaces | `4 / 16` |
| Zéros / cellules non nulles | `16 / 384` |
| Cellules calculées / ajustements de nuisances | `400 / 400` |
| Diagnostics complets | `400` |
| Résidus totaux, avec préparation et réévaluation finale | `14548` |
| Échecs numériques / cas non exécutables | `0 / 0` |
| Ajustements libres du centre | `0` |

La synthèse conserve `summary.json`, `report.md` et `surface.svg`.
Les stencils complets restent dans les phases scellées ; leurs références sont conservées dans la synthèse.
Un stencil est l’ensemble des points voisins utilisés pour calculer une dérivée.
La figure publique ci-dessus reste un schéma conceptuel, sans représenter ces surfaces mesurées sur images fictives.

| Comparaison aux mêmes cellules S16, repère `1e-6` | Nombre |
|---|---:|
| Coût plus faible au-delà du repère | `19` |
| Accord dans le repère, égalité incluse | `381` |
| Coût plus élevé au-delà du repère | `0` |

Un coût plus faible signifie des écarts modèle-image globalement réduits, au même centre imposé.
Il ne correspond pas à un nouvel objet détecté et ne certifie pas un nouveau minimum global.
Les `384` différences de coût non nulles restent positives par rapport à `Q0` historique.
Aucune cellule gagnante ou nouvelle position n’est choisie.

La prédiction Gauss–Newton historique est disponible pour les `400` cellules.
Elle reste une approximation locale, sans nouvelle covariance ou Hessien non linéaire exact.
Les références `Q0`, `Cc` et `I` restent historiques ; leur présence ne qualifie pas une mesure réelle.
Ces quatre images et leurs cas étaient connus avant l’essai ; aucune généralisation indépendante n’est démontrée.
Les `400` valeurs `optimality` dépassent `1e-8` ; le critère de gradient `gtol` n’est donc pas atteint.
`optimality` est une mesure liée au gradient du calcul, sans unité de précision en pixels.
Les statuts d’arrêt ne prouvent pas la stationnarité ou un nouveau minimum global.
La décision d’intégration de la PR `66` suit la revue ; elle n’est pas présumée par ce bilan.
H2 réel et la grande fouille restent différés ; aucune recette corrective n’est adoptée.

## 90. Préparer un essai réel du profil rho avec un exemple fictif

**But.** Apprendre le parcours sur une image inventée, avant un essai limité sur des copies réelles privées.
Ce guide accompagne `0.17.0-alpha.25`, équivalent de paquet `0.17.0a25`.
Le [plan S21](../ROADMAP.md#t1-s2d-21--essai-h2-limité-aux-deux-primaires-réels-historiques) précède le code et fixe les limites.
**État : démonstration fictive et essai limité complets.** Leurs exécutions restent distinctes de la qualification scientifique des mesures.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Un adulte peut aider à lire les commandes et les messages.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre les deux portes

Une référence initiale est un résultat conservé avant les petits décalages du centre ; les fichiers utilisent aussi le mot `baseline`.
Le coût `Q` additionne les carrés des écarts pondérés entre modèle et image.
Pondérer signifie appliquer à chaque écart un poids conservé pendant la comparaison.
`Q0` est le coût historique de la référence.

Le zéro impose le centre initial, sans décalage.
Les deux groupes restent dans l’ordre `00`, puis `01`, avec leurs fonds respectifs inchangés.
Une première porte vérifie le coût reconstruit avec les anciens coefficients.
Une seconde vérifie le coût du zéro après ajustement de la forme et du fond.
Les deux comparaisons exigent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, égalité incluse.
Une baisse hors repère bloque aussi la suite ; elle ne crée pas une nouvelle référence adoptée.
Le plancher `1` concerne les coûts faibles ; ce repère ne mesure pas une précision instrumentale.

![Schéma conceptuel fictif : deux zéros vérifiés avant les autres cellules, avec branche de blocage conservée](images/profil-rho-reel-t1.svg)

**Lire sans image.** La démonstration invente une image et calcule réellement ses références.
Elle vérifie deux zéros, inclus dans les cinquante cellules maximum.
Si les portes passent, quarante-huit cellules supplémentaires peuvent être calculées.
Si une porte échoue, ces cellules restent bloquées, avec leur raison.
La synthèse conserve les états calculés, restants et bloqués, sans inventer une convergence.
Le dessin montre le parcours prévu, sans image Seestar ou résultat observé.

### 2. Garder le même calcul

Le [profil fictif précédent](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explique la règle séparée de `rho`.
`rho` décrit un paramètre de forme ; son pas nominal `1e-4` est sans unité, sans déplacement direct du centre.
Les deux log-largeurs gardent leurs règles historiques.
Une log-largeur code une largeur par son logarithme ; cette représentation garde la largeur positive.
TRF, le solveur non linéaire, ajuste la forme au centre imposé.
BVLS, le solveur linéaire, résout les coefficients de fond et de réponse à chaque résidu.
Un résidu est un écart pondéré entre modèle et donnée.

SciPy est la bibliothèque de calcul utilisée ici.
Le Jacobien décrit comment les résidus varient quand un paramètre change.
Chaque Jacobien garde six véritables appels de résidu, avec les ajustements SciPy aux bornes.
Le cache, mémoire temporaire du calcul, fournit seulement `f0`, résidu déjà calculé au même point exact.
Les nombres utilisent `float64`, un codage sur 64 bits permettant de retrouver ce point numérique.
Aucun appel caché ne remplace une base absente.
Chaque cellule repart de sa référence originale, jamais d’un zéro ajusté ou d’une voisine.

Les sources S16 et S19, moteurs, seuils, masques, poids et références historiques restent conservés.
FITS est un format de fichier qui garde une image avec ses informations.
Le lecteur natif applique `BSCALE` et `BZERO` une seule fois : ces balises FITS décrivent l’échelle et le décalage des valeurs.
Il ne dématrice, retourne ou rééchantillonne pas l’image.
Les coordonnées gardent leur origine native ; aucun autre fichier n’est choisi pour faire passer une porte.

### 3. Exécuter uniquement le parcours fictif public

**Conditions.** Utiliser les sources de cette version et l’interpréteur `.venv` à la racine du projet.
Le [parcours fictif S20](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) fournit son plan, sa synthèse et leur filiation.
Ces JSON sont des prérequis de cet atelier ; aucun rapport réel ne les remplace.
Un interpréteur exécute les instructions Python, le langage de ce projet.
Le dossier `.venv` contient cet outil et les bibliothèques propres au projet.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.
Gio est une unité de taille pour la mémoire ou les fichiers.
Publier et sceller code, tests et environnement avant les essais sélectionnés.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Préparer leurs parents avant le processus surveillé, sans élargir les droits du calcul.

Surveiller le vrai processus : `600` secondes par phase, pic inférieur à `4` Gio, RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C:, puis vérifier chaque fin avant la phase suivante.
Les commandes ne remplacent pas cette surveillance extérieure.
Le FITS de l’atelier est inventé ; aucune étape publique ne lit une photo Seestar privée.

1. Créer l’image et ses références fictives.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py demo --output local/atelier-rho-reel
$LASTEXITCODE
```

**À vérifier.** `demo` crée seulement `demo.fit`, `synthetic-receipt.json` et le manifeste `plan.json` avec ses références réellement calculées.
Il n’exécute aucune des cellules de la grille ; les phases suivantes sont séparées.

2. Lire les deux documents fictifs créés.

```powershell
Get-Content .\local\atelier-rho-reel\synthetic-receipt.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
Get-Content .\local\atelier-rho-reel\plan.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
```

**À vérifier.** Le reçu déclare `gar-real-rho-synthetic-receipt-1`.
Le premier `plan.json` est un manifeste fictif, pas le plan préparé de l’essai.
Aucun faux reçu D10 ou résultat Seestar n’est créé.

3. Préparer le plan depuis les preuves fictives.

```powershell
$manifeste = 'local/atelier-rho-reel/plan.json'
$recu = 'local/atelier-rho-reel/synthetic-receipt.json'
$planS20 = 'local/carte-centre-rho/plan/plan.json'
$syntheseS20 = 'local/carte-centre-rho/summary/summary.json'
$hManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
$hRecu = (Get-FileHash $recu -Algorithm SHA256).Hash.ToLowerInvariant()
$hPlanS20 = (Get-FileHash $planS20 -Algorithm SHA256).Hash.ToLowerInvariant()
$hSyntheseS20 = (Get-FileHash $syntheseS20 -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py prepare $manifeste --expected-manifest-sha $hManifeste --s15 $recu --expected-s15-sha $hRecu --s20-plan $planS20 --expected-s20-plan-sha $hPlanS20 --s20-summary $syntheseS20 --expected-s20-summary-sha $hSyntheseS20 --output local/atelier-rho-reel/prepare
$LASTEXITCODE
```

**À vérifier.** La préparation complète écrit `prepare/plan.json`, sans accès aux pixels.
Les huit options nommées identifient les quatre entrées et leurs empreintes.
Le nom `--s15` reste exact ; dans cet atelier, il reçoit le reçu fictif, sans rapport réel.

4. Calculer l’empreinte du plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-rho-reel\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** SHA-256 identifie ses octets par `64` caractères hexadécimaux ; ce n’est pas une qualification scientifique.

5. Exécuter la vérification des deux zéros.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py zero local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --output local/atelier-rho-reel/zero
$codeZero = $LASTEXITCODE
$codeZero
```

**À vérifier.** Une porte passée écrit `zero.json` et `zero-seal.json`, avec le code `0`.
Si la porte échoue, conserver les états et passer directement à l’étape 7.
Ne pas lancer les autres cellules pour chercher un meilleur résultat.

6. Si les deux portes passent, calculer les autres cellules.

```powershell
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py profile local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero --output local/atelier-rho-reel/profile
$LASTEXITCODE
```

**À vérifier.** Un registre complet conserve `profile.json` et `profile-seal.json`.
Les échecs numériques restent des états ; ils ne sont pas effacés.
Après un incident de source ou de ressources, arrêter et conserver les journaux.

7. Assembler les états disponibles.

```powershell
$profilArgs = @()
if (Test-Path .\local\atelier-rho-reel\profile\profile.json) {
    $profilArgs = @('--profile', 'local/atelier-rho-reel/profile')
}
.\.venv\Scripts\python.exe examples/profile_real_stellar_rho.py summarize local/atelier-rho-reel/prepare/plan.json --expected-plan-sha $empreintePlan --zero local/atelier-rho-reel/zero @profilArgs --output local/atelier-rho-reel/summary
$LASTEXITCODE
```

**À vérifier.** `$profilArgs` est une liste d’arguments ; elle reste vide si aucun fichier de profil n’existe.
La synthèse peut donc conserver une frontière après la porte bloquée, sans profil inventé.
`execution_complete` faux et le code `2` signifient que tous les calculs ne sont pas exécutés.
Un registre complet d’états n’est pas une exécution complète ou une réussite scientifique.

8. Lire le bilan fictif conservé.

```powershell
Get-Content .\local\atelier-rho-reel\summary\summary.json -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content .\local\atelier-rho-reel\summary\report.md
```

**À vérifier.** Le bilan garde `summary.json`, `report.md` et la figure décrite `surface.svg`.
Les phases fictives ont été vérifiées dans l’atelier contrôlé ; vérifier aussi chaque sortie lors d’une nouvelle reproduction.

### 4. Comprendre les phases sans utiliser les données privées

| Phase | Rôle et résultat à vérifier |
|---|---|
| `prepare` | Vérifier les preuves JSON et fixer les deux problèmes avant pixels |
| `zero` | Vérifier et sceller les deux reproductions, dans l’ordre conservé |
| `profile` | Exiger ce sceau avant les quarante-huit autres cellules |
| `summarize` | Lire les reçus sans moteur numérique, avec états manquants ou bloqués explicites |

Les cellules suivent une grille de cinq lignes et cinq colonnes par problème.
La grille utilise `[-0.5,-0.25,0,0.25,0.5]` pixels ; les zéros font partie des cinquante cellules.
Le centre reste imposé pendant l’ajustement ; aucune meilleure position n’est choisie.
Le facteur historique `I=max(1,Q0/(N-9))` et le bloc de covariance marginale `Cc` restent inchangés.
`N` compte les valeurs retenues ; une covariance est un tableau décrivant les variations liées des paramètres.
La prédiction locale Gauss–Newton reste inconnue si ses prérequis manquent, sans zéro ou tableau inventé.
Elle ne devient pas un Hessien non linéaire exact, tableau de courbure complet du coût.

Une preuve de provenance vérifie le code et les bibliothèques réellement utilisés.
L’explication du seul littéral de version reste une comparaison en mémoire ; les octets normalisés ne sont jamais exécutés.
Les anciens reçus gardent leur date et leur portée, sans nouvelle qualification.
Pour un essai réel, seule la copie locale autorisée est lue, sans USB, catalogue ou réseau astronomique.
Les rapports, valeurs et médias réels nouveaux restent privés ; seul l’état général et ses limites peuvent être publiés.

### 5. Traiter une difficulté

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le dossier de sortie existe déjà | Choisir un dossier neuf ; garder les anciens journaux |
| Une empreinte ou preuve de version échoue | Garder la raison ; aucun accès aux pixels ne doit précéder ces portes |
| Le coût zéro diffère trop, même vers le bas | Conserver la frontière ; les cellules suivantes restent bloquées |
| Une donnée diagnostique manque | Conserver son absence et sa raison ; ne pas écrire zéro à sa place |
| Un incident de source, données, cache ou ressources survient | Arrêter la phase et conserver les cellules restantes avec leurs raisons |
| Le code vaut `2` | Lire les états conservés ; ne pas annoncer cinquante calculs réussis |

Un échec de porte termine cet essai, sans nouveau pas, autre fichier, départ de secours ou répétition des ajustements.
Ces surfaces exploratoires ne prouvent ni une position exacte, un déplacement, un minimum global ou une cause physique.
Aucun ancien refus n’est réadmis automatiquement ; aucun candidat ou satellite n’est identifié par cette expérience.
Les commandes expérimentales restent séparées de `gar` ; le manuel DITA ne reçoit aucune nouvelle commande applicative.

**Petite vérification.** Une baisse hors repère bloque aussi la suite.
Un résultat fictif calculé reste fictif ; un registre complet peut décrire des cellules bloquées.

### 6. Bilan du 21 décembre 2026

**Tests et démonstration fictive.** La copie propre passe `28` tests.
Une fixture, exemple de test, et trois traitements de publication ont été corrigés avant le gel du code S21.
Les anciens moteurs et seuils restent intacts ; les erreurs initiales ne sont pas présentées comme des tests réussis.
Le gel publié est `de6b7ed5fafc5ed9e71492d15e83fb5b12b95f6b`.
Le SHA-256 de l’outil est `6f4397ee9c16903f9f8bd842b46692b9a5d35ea1acd5f93e3260c8d3878897b8`.
Les phases fictives séparées terminent avec le code `0`, sans incident de garde.

| Objet observé dans la démonstration fictive | Nombre |
|---|---:|
| Références initiales réellement calculées | `2` |
| Cellules calculées / diagnostics complets | `50 / 50` |
| Résidus | `1487` |
| Jacobiennes | `198` |
| Échecs numériques | `0` |
| Arrêt `gtol` / `ftol` / `xtol` | `1 / 47 / 2` |

`gtol` concerne une mesure numérique liée au gradient ; `ftol` concerne la variation du coût et `xtol` la taille du pas.
Le gradient décrit comment le coût varie localement.
Dans `49` cas fictifs, `optimality` reste supérieur à `1e-8` ; le critère `gtol` n’est pas atteint.
`optimality` est une mesure du calcul, pas une erreur de centre en pixels.
Aucun de ces arrêts ne certifie un minimum global ou une précision instrumentale.
Ces nombres décrivent exclusivement l’atelier fictif, sans observation Seestar nouvelle.

**Statut de l’essai réel privé : complet.** Les portes préalables sont franchies, puis le registre limité est exécuté jusqu’à sa synthèse.
Les contrôles d’intégrité sont conservés, sans incident de ressources ou de garde dans ces phases.
Aucun chiffre, chemin, coordonnée, horaire ou média réel nouveau n’est publié dans ce guide.
Ce statut est fourni par le coordinateur ; les rapports réels restent privés.

**Portée.** Les sources, seuils, anciennes références et mesures refusées restent conservés.
L’essai n’adopte aucune nouvelle covariance, position, précision, réadmission ou recette corrective.
Il ne prouve ni un nouveau minimum global, un déplacement, une cause physique ou une identification.
La grande fouille reste soumise aux critères du projet ; cet essai limité ne l’autorise pas automatiquement.

## 91. Comparer des profils avec un témoin, sur deux zones fictives

**But.** Comparer deux zones inventées avec les mêmes règles, sans confondre leurs références.
Ce guide accompagne `0.17.0-alpha.26`, équivalent de paquet `0.17.0a26`.
Le [plan S22](../ROADMAP.md#t1-s2d-22--comparer-les-refus-à-un-témoin-historique-accepté) précède le code et fixe les limites.
**État : démonstration fictive et comparaison réelle limitées complètes.** Leur exécution reste distincte de la qualification scientifique des mesures.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre les deux rôles

Un témoin est un point de comparaison ; il ne donne pas automatiquement la réponse vraie.
Dans l’essai réel privé, le témoin est accepté par les anciennes règles dans les groupes `00` et `01`.
Il est choisi dans l’ordre historique avant de regarder les nouveaux résultats, sans classement selon leur luminosité.
Accepté par ces règles ne signifie pas position vraie ou précision instrumentale vérifiée.
Le [lot S21](ESSAYER-PROFIL-RHO-REEL-T1.md) garde ses refus et leurs résultats ; ils ne sont pas renommés acceptés.

Dans l’atelier fictif public, deux zones portent les rôles `reference` et `witness`.
Ces noms sont des étiquettes de parcours, pas des vérités astronomiques.
Le programme calcule réellement quatre références initiales, appelées aussi `baselines`, sans forcer de décision acceptée/refusée.
Chaque zone garde ses propres pixels, guide, masque, fond et poids.
Le guide est le centre autour duquel les pixels sont retenus ; le masque indique les pixels exclus.

![Schéma conceptuel fictif : deux zones gardent leurs références avant une comparaison par groupe et décalage](images/temoin-accepte-t1.svg)

**Lire sans image.** Une image inventée contient deux zones et quatre références initiales calculées.
Chaque rôle vérifie ses deux zéros avant les autres cellules.
Les deux rôles peuvent produire cent cellules fictives maximum, en plus des quatre calculs initiaux.
La comparaison associe les mêmes groupes et décalages, sans mélanger leurs références ou remplacer les inconnues par zéro.
Le dessin explique le parcours, sans montrer des pixels mesurés ou une capture de l’application.

Le coût `Q` additionne les carrés des écarts pondérés entre modèle et image.
Pondérer signifie appliquer à chaque écart un poids conservé pendant la comparaison.
Chaque référence garde son propre coût historique `Q0`.
Le zéro impose son centre initial, sans décalage.
Les coûts reconstruits et zéro sont comparés à leur `Q0` : `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-6`, égalité incluse.
Une baisse hors repère bloque aussi la suite ; elle ne crée pas une nouvelle référence adoptée.
Le repère n’est pas une précision instrumentale.
Chaque groupe suit une grille `5 × 5`, avec `[-0.5,-0.25,0,0.25,0.5]` pixels par axe.
L’ordre reste `00`, puis `01`, avec décalage horizontal extérieur et vertical intérieur croissants.

### 2. Garder le même calcul

Le [profil fictif précédent](CARTOGRAPHIER-CENTRE-PAS-RHO-T1.md) explique la règle séparée de `rho`.
`rho` décrit un paramètre de forme ; son pas nominal `1e-4` est sans unité, sans déplacement direct du centre.
Les deux log-largeurs gardent leurs règles historiques.
Une log-largeur code une largeur par son logarithme ; cette représentation garde la largeur positive.
TRF, le solveur non linéaire, ajuste la forme au centre imposé.
BVLS, le solveur linéaire, résout les coefficients de fond et de réponse à chaque résidu.
Un résidu est un écart pondéré entre modèle et donnée.

SciPy est la bibliothèque de calcul utilisée ici.
Le Jacobien décrit comment les résidus varient quand un paramètre change.
Chaque Jacobien garde six véritables appels de résidu, avec les ajustements SciPy aux bornes.
Le cache, mémoire temporaire du calcul, fournit seulement `f0`, résidu déjà calculé au même point exact.
Les nombres utilisent `float64`, un codage sur 64 bits permettant de retrouver ce point numérique.
Aucun appel caché ne remplace une base absente.
Chaque cellule repart de sa référence originale, jamais d’un zéro ajusté ou d’une voisine.

Les sources S16 et S19, moteurs, seuils, masques, poids et références historiques restent conservés.
FITS est un format de fichier qui garde une image avec ses informations.
Le lecteur natif applique `BSCALE` et `BZERO` une seule fois : ces balises FITS décrivent l’échelle et le décalage des valeurs.
Il ne dématrice, retourne ou rééchantillonne pas l’image.
Les coordonnées gardent leur origine native ; aucun autre fichier n’est choisi pour faire passer une porte.

### 3. Exécuter seulement l’atelier fictif

Le [guide d’installation](../INSTALL.md) explique la création de `.venv` et l’installation du projet.
Le minimum Python déclaré du projet, `3.12`, ne remplace pas la recette précise vérifiée ci-dessous.
Conserver ces versions pour reproduire cet essai ; aucune compatibilité avec une autre version n’est présumée.
Si la provenance diffère, conserver son refus au lieu de contourner la porte.

| Composant | Version observée | Rôle |
|---|---|---|
| Python | `3.13.6` | Exécuter les instructions |
| NumPy | `2.4.1` | Manipuler les tableaux de nombres |
| SciPy | `1.18.1` | Résoudre les ajustements |
| Astropy | `7.2.0` | Lire le format FITS |
| Photutils | `3.1.1` | Fournir des outils pour les sources lumineuses |
| Pillow | `13.0.0` | Fournir des outils d’image |
| pytest, pour les tests | `7.4.4` | Vérifier les contrats logiciels |

Utiliser les sources de cette version et l’interpréteur `.venv` à la racine du projet.
Un interpréteur exécute les instructions Python ; `.venv` contient cet outil et les bibliothèques propres au projet.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.
Choisir des dossiers neufs sous `local/`, sans lien symbolique ou point de réanalyse.
Préparer leurs parents avant le processus surveillé, sans élargir les droits du calcul.
Surveiller le vrai processus : `600` secondes par phase et pic inférieur à `4` Gio.
Garder une RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C: ; vérifier chaque fin avant la phase suivante.
Gio est une unité de taille pour la mémoire ou les fichiers.
Ces commandes ne remplacent pas une surveillance extérieure.
Publier et sceller code, tests et environnement avant les essais sélectionnés.

1. Créer l’image et ses références fictives.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py demo --output local/atelier-temoin
$LASTEXITCODE
```

**À vérifier.** `demo` crée seulement `demo.fit`, `synthetic-receipt.json` et le manifeste `plan.json`, avec quatre références réellement calculées.
Aucune cellule de grille n’est exécutée dans cette première commande.

2. Préparer le plan des deux rôles depuis le manifeste fictif.

```powershell
$manifeste = 'local/atelier-temoin/plan.json'
$empreinteManifeste = (Get-FileHash $manifeste -Algorithm SHA256).Hash.ToLowerInvariant()
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py prepare $manifeste --expected-manifest-sha $empreinteManifeste --output local/atelier-temoin/prepare
$LASTEXITCODE
```

**À vérifier.** La préparation complète écrit `prepare/plan.json`, sans ouvrir les pixels.
Les options S21 sont absentes pour la démonstration ; aucun rapport réel ne doit les remplacer.

3. Calculer l’empreinte du plan préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\atelier-temoin\prepare\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** L’empreinte identifie les octets du plan ; ce n’est pas une qualification scientifique.

4. Vérifier les deux zéros fictifs du rôle `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --output local/atelier-temoin/reference-zero
$LASTEXITCODE
```

**À vérifier.** Une porte passée garde `zero.json` et `zero-seal.json`.
Si la porte échoue, garder la frontière et passer directement à l’étape 6.

5. Si la porte passe, calculer les autres cellules du rôle `reference`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero --output local/atelier-temoin/reference-profile
$LASTEXITCODE
```

**À vérifier.** Le registre conserve `profile.json` et `profile-seal.json`, avec les échecs explicites.
En cas d’incident de source ou de ressources, arrêter et conserver les journaux.

6. Assembler les états du rôle `reference`.

```powershell
$profilReferenceArgs = @()
if (Test-Path 'local/atelier-temoin/reference-profile/profile.json') {
    $profilReferenceArgs = @('--profile', 'local/atelier-temoin/reference-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role reference --zero local/atelier-temoin/reference-zero @profilReferenceArgs --output local/atelier-temoin/reference-summary
$LASTEXITCODE
```

**À vérifier.** La liste d’arguments reste vide si aucun profil n’existe ; aucune convergence n’est inventée.
La synthèse garde `summary.json`, `report.md` et `surface.svg`.

7. Vérifier les deux zéros fictifs du rôle `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py zero local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --output local/atelier-temoin/witness-zero
$LASTEXITCODE
```

**À vérifier.** Les mêmes portes s’appliquent, y compris après une baisse hors repère.
Si la porte échoue, garder la frontière et passer directement à l’étape 9.

8. Si la porte passe, calculer les autres cellules du rôle `witness`.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py profile local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero --output local/atelier-temoin/witness-profile
$LASTEXITCODE
```

**À vérifier.** Chaque cellule repart de sa référence originale, jamais d’un zéro ajusté ou d’une voisine.

9. Assembler les états du rôle `witness`.

```powershell
$profilTemoinArgs = @()
if (Test-Path 'local/atelier-temoin/witness-profile/profile.json') {
    $profilTemoinArgs = @('--profile', 'local/atelier-temoin/witness-profile')
}
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py summarize local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --role witness --zero local/atelier-temoin/witness-zero @profilTemoinArgs --output local/atelier-temoin/witness-summary
$LASTEXITCODE
```

**À vérifier.** Le registre conserve les états calculés, restants et bloqués, sans les confondre.

10. Comparer les deux synthèses fictives.

```powershell
.\.venv\Scripts\python.exe examples/compare_accepted_stellar_witness.py compare local/atelier-temoin/prepare/plan.json --expected-plan-sha $empreintePlan --reference local/atelier-temoin/reference-summary --witness local/atelier-temoin/witness-summary --output local/atelier-temoin/comparison
$LASTEXITCODE
```

**À vérifier.** La comparaison lit seulement les JSON et vérifie leurs empreintes, rôles, plans et sceaux.
Elle écrit `comparison.json`, `report.md` et `comparison.svg`.

11. Lire le bilan fictif conservé.

```powershell
Get-Content 'local/atelier-temoin/comparison/comparison.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 20
Get-Content 'local/atelier-temoin/comparison/report.md'
```

**À vérifier.** Les mêmes groupes et décalages sont appariés ; une paire absente reste inconnue, sans zéro de remplacement.

12. Si elles sont disponibles, examiner les données des vues fictives.

```powershell
if (Test-Path 'local/atelier-temoin/witness-zero/fixed-views.json') {
    Get-Content 'local/atelier-temoin/witness-zero/fixed-views.json' -Raw | ConvertFrom-Json | ConvertTo-Json -Depth 12
}
```

**À vérifier.** `fixed-views.json` et `fixed-views.svg` décrivent les quatre références dans le dossier du zéro témoin.
Leur rendu ne relit pas le FITS et ne lance aucun nouvel ajustement.

### 4. Lire les vues sans confondre affichage et calcul

Les données sont les valeurs retenues dans l’image.
Le modèle fixe est une prédiction calculée avec les paramètres initiaux, sans les réajuster.
Le résidu montre l’écart entre données et modèle ; le calcul conserve sa pondération historique.
Une évaluation PRF calcule la lumière prédite par le modèle ; elle n’est pas un nouvel ajustement.
Les vues utilisent au maximum quatre évaluations PRF fixes supplémentaires, sans changer les pixels analysés.
Les mêmes échelles d’affichage déterministes servent entre cas comparés, avec masque et parité indiqués.
Une échelle d’affichage transforme les valeurs en niveaux visibles, sans remplacer les données du calcul.
Une échelle commune peut masquer de faibles contrastes ; une figure ne permet pas d’estimer une précision.
La parité indique le groupe des pixels dans la trame native.
Aucune interpolation, valeur intermédiaire fabriquée, ne change ces pixels d’analyse.

Les coûts absolus ne sont pas comparables comme si luminosités, fonds et bruits étaient identiques.
Chaque référence garde son propre `Q0`, ses poids et le bloc marginal de covariance `Cc`.
Une covariance est un tableau décrivant les variations liées des paramètres.
La prédiction locale Gauss–Newton est utilisée seulement si ses prérequis existent ; sinon elle reste inconnue.
Aucune nouvelle covariance, précision en pixels, probabilité ou identité n’est calculée.

### 5. Garder les différences de l’essai réel explicites

Le rôle `reference` relit seulement les résultats S21 déjà conservés, sans rejouer leurs ajustements.
Sur données réelles, les commandes `zero` et `profile` avec ce rôle sont refusées avant pixels.
Sa synthèse exige l’ancien dossier `zero` S21 et vérifie aussi l’ancien `profile` si cette option est fournie.
Seul le rôle `witness` lance les nouveaux calculs limités après la sélection et la preuve de provenance.
Une preuve de provenance vérifie les sources et bibliothèques réellement chargées.
Le seul écart de littéral de version est expliqué en mémoire ; les octets normalisés ne sont jamais écrits ou exécutés.
Les anciens reçus gardent leur date et leur portée, sans requalification.

Les données réelles proviennent de la même copie locale déjà sélectionnée, sans USB, catalogue ou réseau astronomique.
Les vues réelles, chemins, horaires, coordonnées et nouveaux nombres restent privés.
Ce guide ne publie que des exemples fictifs ; seul l’état général et les limites de la comparaison réelle peuvent être annoncés.
Un comportement partagé ou différent aide à orienter les vérifications ; il ne désigne pas une cause unique.
Aucun refus ancien n’est réadmis et aucun objet n’est identifié par cette comparaison.

### 6. Traiter une difficulté

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un dossier existe déjà | Choisir un dossier neuf ; conserver les anciens journaux |
| Une empreinte, un rôle ou une provenance diffère | Garder la raison ; aucun pixel ne doit précéder ces portes |
| Le coût zéro diffère trop, même vers le bas | Conserver la frontière ; ne pas remplacer sa référence |
| Un diagnostic ou une paire manque | Garder l’état inconnu ; ne pas inventer zéro |
| Un incident de source, données, cache ou ressources survient | Arrêter la phase ; conserver les états restants et leurs raisons |
| Une image paraît différente à l’écran | Vérifier unités et échelles conservées, sans changer les pixels analysés |

Une porte échouée ferme cet essai sans autre pas, nouveau départ, source de secours ou répétition des ajustements.
Un registre complet peut décrire des états bloqués ; cela ne rend pas leur exécution complète.
Le code `2` signale une frontière ou sortie incomplète ; le code `0` ne certifie pas une réussite scientifique.
Les résultats ne prouvent ni une position vraie, un minimum global, une cause unique ou une performance générale.
Les commandes expérimentales restent séparées de `gar` ; le manuel DITA conserve sa portée existante.

**Petite vérification.** Une ancienne acceptation ne signifie pas position vraie.
Les deux rôles gardent leurs références propres ; une absence de résultat ne devient pas zéro.

### 7. Bilan du 22 décembre 2026

**Tests et démonstration fictive.** La copie propre passe `28` tests.
Les premières passes ont révélé des données d’exemple incomplètes dans les doubles de test.
Ces exemples ont été corrigés avant le gel ; le code scientifique est resté inchangé pendant ces corrections.
Les erreurs initiales ne sont pas présentées comme des réussites.
Le plan `461981e4b4e00a7d4397d26141089fbd67fd50e6` et les sources `ac17aee44a5a0ab256499b540348b3e56efa6d52` sont publiés avant les essais sélectionnés.

| Objet observé dans la démonstration fictive | Nombre |
|---|---:|
| Références initiales réellement calculées | `4` |
| Cellules calculées, deux rôles réunis | `100` |
| Paires par groupe et décalage | `50` |
| Portes zéro passées | `4` |
| Différences non nulles positives par rapport au Q0 propre | `96` |
| Bornes actives | `0` |

Les quatre références fictives sont acceptées par le calcul, sans décision forcée.
La démonstration ne reproduit donc pas les refus réels ; elle vérifie ce parcours sur deux zones inventées.
Les quatre vues fixes sont conservées en JSON et SVG ; elles n’ajoutent aucun ajustement.
Les calculs initiaux des références restent séparés des cent cellules de profil.
Aucun minimum global, précision instrumentale ou position vraie n’est certifié par ces états calculés.

**Incident fictif de collecte conservé.** Une synthèse a été lancée avant la collecte finale du résultat du profil précédent.
Les deux processus rendent ensuite `0` et les produits scellés sont revérifiés.
L’incident reste journalisé ; aucun ajustement ou décodage n’est ajouté ou répété, et aucune source n’est modifiée.
La fin d’une phase doit toujours être collectée avant de lancer la phase dépendante.

**Statut de la comparaison réelle privée : complète.** Les revues internes ne signalent aucun blocage sur ce périmètre limité.
Les résultats et vues restent privés ; aucun nouveau nombre, chemin, horaire, coordonnée ou média réel n’est publié ici.
Les anciens refus S21 restent inchangés, sans répétition de leurs ajustements.
Les sources historiques et seuils sont conservés ; aucune nouvelle mesure n’est réadmise.
Ce statut fourni par le coordinateur ne qualifie ni covariance, position, précision, minimum global, identité ou performance générale.
La comparaison aide à préparer les vérifications suivantes ; elle ne démontre pas une cause physique unique.
La grande fouille garde ses critères ; cette expérience limitée ne l’autorise pas automatiquement.

## 92. Décrire l’échelle des déplacements depuis les rapports conservés

**But.** Décrire les mêmes déplacements de plusieurs façons, sans relire une image ou refaire un ajustement.
Ce guide accompagne `0.17.0-alpha.27`, équivalent de paquet `0.17.0a27`.
Le [plan S23](../ROADMAP.md#t1-s2d-23--décrire-léchelle-des-déplacements-depuis-les-rapports) fixe les entrées, descripteurs et limites avant les calculs.
**État : analyses fictive et réelle limitées complètes.** Leur exécution reste distincte de la qualification scientifique des mesures.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Un même pas, plusieurs descriptions

Un déplacement indique combien le centre imposé s’écarte de sa référence initiale.
Un pixel est une case de l’image ; ici, aucune nouvelle image n’est ouverte.
`dx` indique le décalage horizontal ; `dy`, le décalage vertical.
Une référence initiale est le résultat conservé avant les déplacements de la grille.
La grille reste celle de S22, avec les mêmes états ; aucune nouvelle position n’est cherchée.

Un même pas en pixels peut occuper une part différente d’une source plus large.
Une largeur décrit l’étalement du modèle de lumière, sans garantir la précision de son centre.
Le fichier garde les largeurs par axe sous les noms `sigma_x` et `sigma_y`.
Ces valeurs ne deviennent pas de nouvelles erreurs instrumentales mesurées.

![Schéma conceptuel : les mêmes décalages sont décrits en pixels, relativement aux largeurs et par une distance formelle enregistrée](images/echelles-locales-t1.svg)

**Lire sans image.** Le même état conservé fournit trois descriptions, sans changer son déplacement.
La distance native utilise les pixels ; les rapports par axe utilisent les largeurs propres de la référence.
La distance formelle reprend une prédiction locale et un facteur déjà enregistrés.
Une information absente reste inconnue avec sa raison ; le dessin ne montre pas de mesure réelle ou de nouvelle image.

### 2. Lire les trois descripteurs

Un descripteur est un nombre qui décrit une propriété, sans décider si le résultat est accepté.
Les unités indiquent comment lire ce nombre.
La racine carrée transforme un carré de distance en distance ; elle est notée `sqrt` dans les formules.

| Description | Formule conservée | Unité et limite |
|---|---|---|
| Distance native | `sqrt(dx²+dy²)` | Pixels natifs ; aucune transformation de l’image |
| Déplacements par largeur | `dx/sigma_x`, `dy/sigma_y` | Sans unité ; signes conservés, largeurs propres à la référence |
| Distance relative aux largeurs | `sqrt((dx/sigma_x)²+(dy/sigma_y)²)` | Sans unité ; ce résumé ne devient pas une incertitude de position |
| Distance formelle | `sqrt(prediction_GN/I)` | Sans unité ; utilise seulement les valeurs déjà conservées |

La norme par axe ne corrige pas `rho`, un paramètre de forme du modèle.
La distance native au carré est `dx²+dy²`.
Les six valeurs de classement descriptif sont fixées : `0`, `0.0625`, `0.125`, `0.25`, `0.3125`, `0.5` pixels carrés.
Elles viennent de la grille ; aucune valeur n’est choisie après lecture pour fabriquer un seuil de localité.
Un pixel carré est ici l’unité du carré d’une distance, pas une nouvelle surface mesurée dans une image.

`prediction_GN` est la variation de coût prévue par l’approximation locale Gauss–Newton déjà enregistrée.
`I` est le facteur historique d’inflation conservé avec cette prédiction.
La nouvelle analyse ne recalcule ni ce facteur ni une covariance.
Une covariance est un tableau décrivant les variations liées des paramètres ; aucune matrice n’est inversée dans ce lot.
Une distance formelle ne devient ni une probabilité ni une incertitude instrumentale validée.

Le coût `Q` additionne les carrés des écarts pondérés entre modèle et données.
Pondérer signifie appliquer à chaque écart un poids conservé.
`Q0` est le coût de la référence initiale ; `deltaQ` est la différence avec ce coût.
Le changement relatif propre utilise `deltaQ/max(1,abs(Q0))`, où `abs` prend la valeur sans son signe.
Normaliser par `Q0` n’efface pas les différences de fond, de bruit ou de luminosité entre sources.
Le rapport observé/prédit reste inconnu au centre, si la prédiction n’est pas positive ou si un prérequis manque.
Une absence ne devient jamais zéro pour compléter un tableau.

### 3. Préparer les rapports fictifs sans relancer S22

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
L’analyse S23 utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum déclaré du projet, `3.12`, ne remplace pas cette recette observée ; aucune autre version n’est certifiée.
L’interpréteur `.venv` exécute le code Python de la copie S23.

Le [parcours fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) doit déjà avoir créé son plan, sa comparaison et les JSON cités.
Ces artefacts proviennent de la version `0.17.0-alpha.26` ; leurs métadonnées sont lues, sans réexécuter une ancienne porte de version.
Sous la version actuelle, ne pas relancer les commandes S22 pour recréer ces résultats.
Si l’atelier manque, le créer dans une copie distincte des sources S22 de version `0.17.0-alpha.26`, selon son guide.
Conserver l’arborescence et les fichiers référencés ; déplacer seulement le plan et la comparaison ne suffit pas.
Les résumés et preuves JSON doivent rester accessibles avec les mêmes chemins relatifs et empreintes.

La base est le dossier qui contient cet atelier conservé.
Par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` indique cette base de données locales, sans choisir un ancien moteur.
Si l’atelier vient d’une autre copie sur C:, remplacer la première ligne de l’étape 1 par son chemin absolu.
Le pilote S23 reste dans ses propres sources ; les entrées, références et sorties restent sous `local/` de la base choisie.
Les chemins de commande ci-dessous concernent uniquement l’atelier fictif.

Choisir un dossier de sortie neuf, sans lien symbolique ou point de réanalyse.
Garder la base sur C:, sans accès USB, D:, catalogue ou réseau d’analyse.
Surveiller le vrai processus : `600` secondes, pic inférieur à `4` Gio, RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C:.
Gio est une unité de taille pour la mémoire ou les fichiers.
Collecter la fin de l’analyse avant d’utiliser sa sortie ; les commandes ne remplacent pas cette surveillance.

1. Fixer la base fictive, les chemins et les empreintes.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$planS22 = Join-Path $baseAtelier 'local/atelier-temoin/prepare/plan.json'
$comparaisonS22 = Join-Path $baseAtelier 'local/atelier-temoin/comparison/comparison.json'
$sortie = Join-Path $baseAtelier 'local/echelles-t1'
$empreintePlan = (Get-FileHash $planS22 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS22 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** `$baseAtelier` doit désigner la base conservée sur C:.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.
Dans une autre copie conservée, remplacer la première ligne par son chemin absolu, sans modifier les JSON.

2. Analyser les deux fichiers JSON vérifiés.

```powershell
.\.venv\Scripts\python.exe examples/describe_stellar_locality.py analyze $planS22 --expected-plan-sha $empreintePlan --comparison $comparaisonS22 --expected-comparison-sha $empreinteComparaison --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le code `0` signifie registre complet et vérifié, pas réussite scientifique.
Le code `2` conserve une erreur ou une sortie incomplète ; ne pas l’interpréter comme qualification.
Le pilote écrit `analysis.json`, `report.md` et `scales.svg` dans le dossier neuf.

3. Lire le statut de la sortie conservée.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code | ConvertTo-Json
```

**À vérifier.** Les champs de statut doivent confirmer la fin de publication et l’absence de modification tardive.
Une vérification échouée conserve sa raison ; ne pas remplacer une donnée absente par zéro.

4. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Le rapport conserve les groupes descriptifs et les inconnues, sans seuil automatique de localité.

5. Ouvrir la figure dans un lecteur local.

```powershell
Invoke-Item (Join-Path $sortie 'scales.svg')
```

**À vérifier.** La figure accompagne le texte ; elle ne montre ni une nouvelle image ni une ellipse de confiance validée.

### 4. Garder les inconnues et les limites

| Situation | État à conserver |
|---|---|
| Largeur absente, non finie ou non positive | Descripteur relatif inconnu, avec sa raison |
| Prédiction ou facteur historique invalide | Distance formelle inconnue ; aucune nouvelle covariance |
| Centre de grille ou prédiction non positive | Rapport observé/prédit inconnu, sans division forcée |
| Prérequis historique absent | Information inconnue ; aucune validation inventée |
| Source ou entrée modifiée après publication | Sortie invalidée ; conserver la preuve de l’incident |

Le registre garde les cinquante paires et cent états d’origine, sans classement favorable ou nouvelle sélection.
Les bornes, diagnostics et prérequis sont décrits, sans calculer un nouveau gradient ou ajustement.
Les largeurs restent propres à chaque référence ; le regroupement par distance native ne les rend pas identiques.
La localité signifie ici l’examen d’un voisinage du centre, sans frontière d’acceptation nouvellement fixée.
Un motif descriptif ne démontre pas une cause des refus ou une performance générale.
Aucune covariance, probabilité, position exacte, identification ou réadmission n’est adoptée.

Le pilote utilise seulement des métadonnées JSON et la bibliothèque standard.
Il ne charge aucun ancien moteur ou pilote, ne lit aucun FITS et ne produit aucune nouvelle évaluation du modèle lumineux.
Les résultats réels restent privés ; seul l’état général et ses limites peuvent être publiés.
Cette préparation n’autorise pas une nouvelle analyse d’image ou la grande fouille.
La commande expérimentale reste distincte de `gar` ; le manuel DITA conserve sa portée.

**Petite vérification.** Trois descriptions du même pas ne sont pas trois nouvelles observations.
Une distance formelle n’est pas une incertitude instrumentale validée ; une absence ne devient pas zéro.

### 5. Bilan du 23 décembre 2026

**Tests et analyse fictive.** Les `43` tests de la copie propre passent dès leur première exécution.
Le plan et les sources sont publiés avant les analyses sélectionnées.
Le gel de sources et tests est `d4e573d8586342f9793a7ef5b9bdf6624dfffbc4`.
L’analyse fictive se termine avec le code `0`, sans incident de garde.
Elle conserve `analysis.json`, le rapport bilingue `report.md` et la figure décrite `scales.svg`.

| Objet conservé dans l’analyse fictive | Nombre |
|---|---:|
| États d’origine | `100` |
| Paires | `50` |
| Classes par rôle, groupe et rayon carré | `24` |
| Rapports observé/prédit non centraux disponibles | `96` |
| Rapports observé/prédit centraux inconnus | `4` |
| Nouveaux ajustements / lectures d’image | `0 / 0` |

Les quatre rapports centraux restent inconnus, avec leur raison ; ils ne deviennent pas des zéros.
La comparaison conserve les mêmes états, bornes, diagnostics et références, sans nouvelle sélection.
Aucune ancienne porte de version n’est exécutée et aucune bibliothèque numérique externe n’est importée par l’analyse.
Aucun gradient, modèle lumineux ou nouvelle covariance n’est calculé ; aucune matrice de covariance n’est inversée.
Les opérations arithmétiques décrites proviennent exclusivement des valeurs JSON déjà conservées.

**Statut de l’analyse réelle privée : complète.** Les revues internes JSON ne signalent aucun blocage dans ce périmètre.
Les valeurs et rapports réels restent privés ; aucun nouveau chiffre, chemin, horaire, coordonnée ou média réel n’est publié ici.
Ce statut est fourni par le coordinateur, sans lecture des produits réels par l’agent documentaire.

**Portée.** Le registre décrit des échelles ; il n’établit aucun seuil nouveau de localité ou d’acceptation.
Une distance formelle n’est pas une incertitude instrumentale validée, et un motif descriptif n’explique pas une cause unique.
Les moteurs, paramètres, refus, mesures et covariances historiques restent conservés.
Aucune position, identité, précision, réadmission ou performance générale n’est certifiée.
Cette analyse de rapports n’autorise pas une nouvelle analyse d’image ou la grande fouille.

## 93. Préparer des déplacements plus petits sans exécuter l’essai

**But.** Préparer les fiches d’un futur essai depuis les rapports conservés, sans ouvrir une image ou calculer de nouveaux ajustements.
Ce guide accompagne `0.17.0-alpha.28`, équivalent de paquet `0.17.0a28`.
Le [plan S24](../ROADMAP.md#t1-s2d-24--préparer-un-essai-à-déplacements-plus-petits) fixe les grilles et limites avant de nouveaux coûts.
**État : protocoles fictif et privé complets, sans essai d’image exécuté dans ce lot.** L’exécution future reste non autorisée.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Une préparation n’est pas une mesure

Un décalage indique combien le centre imposé s’écarte de sa référence initiale.
`dx` est le décalage horizontal ; `dy`, le décalage vertical.
Un pixel est une case de l’image ; aucune image n’est ouverte dans cette préparation.
Le [lot S23](DECRIRE-ECHELLES-T1.md) décrit déjà ces décalages depuis des rapports.
Ici, les mêmes quatre problèmes gardent leurs références, groupes et centres ; seuls les décalages proposés diminuent.

Le protocole est un ensemble de fiches indiquant ce qui pourrait être essayé plus tard.
Il n’autorise pas à lancer ces calculs : `execution_authorized` reste faux.
Les nouvelles observations et les rapports observé/prédit restent inconnus, avec la raison `not_executed`, qui signifie « non exécuté ».
Même un zéro proposé ne devient pas une nouvelle mesure du centre.

![Schéma conceptuel : quatre grilles proposées deviennent plus petites, sans aucun calcul d’image autorisé](images/petits-deplacements-t1.svg)

**Lire sans image.** Quatre grilles gardent cinq positions par axe, avec des facteurs fixés avant les nouveaux coûts.
Leurs pas diminuent ; chaque niveau conserve les signes des décalages et ses zéros.
Les mêmes coordonnées de décalage peuvent revenir entre niveaux ; ces répétitions restent signalées.
Le dessin représente les propositions d’un seul problème, pas des positions célestes ou des images observées.

### 2. Lire les facteurs et les répétitions

Un facteur multiplie un décalage conservé pour obtenir un décalage proposé.
`alpha` est le nom de ce facteur dans les formules ci-dessous.
Multiplier par une moitié divise le décalage par deux, sans chercher une meilleure direction.

| Niveau | Facteur `alpha` | Pas proposé, en pixel |
|---|---|---:|
| Premier | `1/2` | `0.125` |
| Deuxième | `1/4` | `0.0625` |
| Troisième | `1/8` | `0.03125` |
| Quatrième | `1/16` | `0.015625` |

Chaque niveau garde cinq positions par axe, donc vingt-cinq cases par problème.
Les deux rôles et les deux groupes forment quatre problèmes ; leurs références ne sont pas mélangées.
Chaque niveau compte cent propositions ; les quatre niveaux totalisent quatre cents propositions futures.
Les seize zéros sont inclus dans ce total ; les trois cent quatre-vingt-quatre autres propositions sont non nulles.
Aucun de ces ajustements n’est exécuté maintenant.

Une clé est l’étiquette complète `(rôle,groupe,dx,dy)` qui distingue une proposition dans un problème donné.
Les niveaux produisent `73` couples de décalages distincts par problème, soit `292` clés distinctes sur quatre problèmes.
Les `108` autres occurrences sont des répétitions explicitement conservées.
Chaque répétition renvoie à la première proposition par `first_proposal_id`.
Ce ne sont pas `292` positions célestes ou observations indépendantes.
Garder ces répétitions aide à vérifier un futur déroulement ; cela ne crée pas de nouvelle information mesurée.

### 3. Séparer prévision et observation

Les distances et les décalages par axe hérités sont multipliés par `alpha`, en conservant les inconnues et leurs raisons.
Les carrés de distance suivent le carré de ce facteur.
La prédiction Gauss–Newton locale est une approximation du changement de coût déjà enregistrée dans S23.
Sa prévision pour un décalage réduit utilise `prediction_GN × alpha²`.
Le carré `alpha²` signifie multiplier le facteur par lui-même.
Cette prévision est algébrique : elle vient d’une formule, pas d’un nouveau calcul du modèle ou d’une nouvelle image.

Une référence initiale est le résultat conservé avant les décalages de la grille.
Le coût décrit les écarts pondérés entre modèle et données ; pondérer signifie conserver un poids pour chaque écart.
Le bloc `inherited_state` garde l’ancien état, qui peut contenir ses coûts déjà calculés.
Ces valeurs historiques ne sont pas de nouvelles observations.
Le bloc `preview` décrit les prévisions, sans produire les observations futures.
La préparation ne mesure aucun nouveau coût observé, même si une prévision est disponible.
Un rapport compare le changement observé à la prédiction ; sans nouvelle observation, ce rapport reste inconnu.
Un prérequis historique manquant reste une raison d’inconnue, sans remplacement par zéro.

Les prévisions ne prouvent pas que le futur profil suivra la courbe locale.
Elles n’établissent ni une covariance correcte, une précision en pixels ou une cause des refus.
Une covariance est un tableau décrivant les variations liées des paramètres ; aucune nouvelle covariance n’est calculée ou inversée ici.
Aucun seuil nouveau de localité ou d’admission n’est fixé.

### 4. Préparer le protocole fictif depuis S23

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette observée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum déclaré du projet, `3.12`, ne remplace pas cette recette ; aucune autre version n’est certifiée.
L’interpréteur `.venv` exécute le pilote actuel ; il ne charge aucun ancien moteur ou lecteur d’image.

Le [parcours fictif S23](DECRIRE-ECHELLES-T1.md) doit déjà avoir conservé `analysis.json` et tous les JSON cités.
Ces artefacts proviennent de la version `0.17.0-alpha.27` ; leurs métadonnées sont lues sans charger un ancien pilote ou exécuter une ancienne porte.
Si l’atelier manque, le produire dans une copie distincte de sources de version `0.17.0-alpha.27`, selon son guide.
Ne pas relancer un ancien pilote à version figée sous la version actuelle.
Conserver tous les chemins relatifs et empreintes de la filiation ; déplacer seulement l’analyse ne suffit pas.

La base est le dossier contenant l’atelier conservé ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base de données locales, sans choisir un ancien moteur.
Pour une autre copie conservée sur C:, remplacer la première ligne de l’étape 1 par son chemin absolu.
Les entrées, références et sorties restent sous `local/` de cette base ; les sources du nouveau pilote restent celles de la version actuelle.
Les commandes ci-dessous concernent uniquement l’atelier fictif.

Choisir un dossier neuf, sans lien symbolique ou point de réanalyse, puis préparer son parent avant le processus surveillé.
Garder la base sur C:, sans USB, D:, catalogue ou réseau d’analyse.
Surveiller le vrai processus : `600` secondes, pic inférieur à `4` Gio et RAM libre supérieure à `1` Gio.
Garder plus de `3` Gio libres sur C:.
Gio est une unité de taille pour la mémoire ou les fichiers.
Collecter chaque fin avant d’utiliser sa sortie ; les commandes ne remplacent pas cette surveillance.

1. Fixer la base fictive, l’entrée et son empreinte.

```powershell
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$analyseS23 = Join-Path $baseAtelier 'local/echelles-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/petits-deplacements-t1'
$empreinteAnalyse = (Get-FileHash $analyseS23 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** L’analyse et tous ses JSON cités doivent rester accessibles dans la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Préparer le protocole depuis les JSON vérifiés.

```powershell
.\.venv\Scripts\python.exe examples/prepare_small_displacement_trial.py prepare $analyseS23 --expected-analysis-sha $empreinteAnalyse --output $sortie
$LASTEXITCODE
```

**À vérifier.** La commande garde `protocol.json`, `report.md` bilingue et `grids.svg` dans le dossier neuf.
Le code `0` indique un protocole complet et vérifié, sans autorisation d’exécuter l’essai futur.
Le code `2` signale une erreur ou sortie incomplète ; conserver le message, même avant création du dossier.

3. Lire le statut du protocole.

```powershell
Get-Content (Join-Path $sortie 'protocol.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, execution_authorized | ConvertTo-Json
```

**À vérifier.** `execution_authorized` doit rester faux ; tous les ajustements, décodages, évaluations PRF et gradients nouveaux restent à zéro.
Une PRF décrit le modèle de lumière ; aucune nouvelle évaluation de ce modèle n’est réalisée ici.

4. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les nouvelles observations et rapports observé/prédit restent inconnus, avec la raison `not_executed`.
Les prévisions et les répétitions sont décrites séparément ; aucun coût nouveau n’est annoncé.

5. Ouvrir les grilles proposées dans un lecteur local.

```powershell
Invoke-Item (Join-Path $sortie 'grids.svg')
```

**À vérifier.** La figure décrit des décalages prévus ; elle ne montre ni images observées, résultats mesurés ou domaine quadratique validé.

### 5. Ce qu’un futur essai devrait encore respecter

Les quatre références restent historiques, avec les mêmes centres, fonds, poids, masques, bornes et décisions.
Chaque cellule future repartirait de ses nuisances originales, paramètres de forme et de fond ajustés avec un centre imposé.
Aucun départ voisin, zéro réoptimisé ou meilleure cellule ne serait choisi.
Les portes zéro resteraient bilatérales au repère historique `1e-6`, égalité incluse ; une baisse hors repère bloquerait aussi la suite.

Le contrat prévoit au maximum `400` nouveaux ajustements et `16` décodages natifs pour un futur essai distinct.
Un décodage lit les valeurs d’un fichier image ; aucun décodage n’a lieu dans cette préparation.
Ce budget conserve les répétitions ; il ne décrit pas quatre cents positions indépendantes.
Un autre mandat et un plan d’exécuteur publié avant code restent nécessaires avant tout essai d’image.
S24 ne fournit aucune commande autorisant ces futurs calculs et ne modifie pas les restrictions des anciens pilotes.

| Situation | Action et résultat à vérifier |
|---|---|
| Un rapport cité manque ou son empreinte diffère | Garder le refus et la raison, sans substituer un autre rapport |
| Un descripteur historique est inconnu | Conserver l’inconnue et son prérequis, sans inventer zéro |
| La même clé réapparaît | Conserver sa répétition ; ne pas l’appeler nouvelle observation indépendante |
| Une observation future vaut `null` | Lire la raison `not_executed`, pas une valeur mesurée nulle |
| Une entrée change après publication | Invalider la sortie et garder la preuve de l’incident |
| Une prévision semble favorable | Garder tous les niveaux prévus, sans sélection selon leur concordance |

`null` est l’écriture JSON d’une absence de valeur.
Les résultats et protocoles réels restent privés ; seul leur état général et leurs limites peuvent être publiés.
Aucune précision instrumentale, position, identité, réadmission ou performance générale n’est certifiée.
La préparation ne lance aucune nouvelle analyse d’image ou grande fouille.
La commande reste expérimentale et distincte de `gar` ; le manuel DITA conserve sa portée.

**Petite vérification.** Un protocole complet n’est pas un essai exécuté.
Une clé répétée n’est pas une observation indépendante ; une prévision n’est pas un nouveau coût mesuré.

### 6. Bilan du 23 décembre 2026

**Tests et préparation fictive.** La copie propre passe `36` tests.
La couverture a été enrichie avant publication, depuis `33`, puis `34`, jusqu’à ces `36` cas.
Les contrôles des chemins et de la mémoire, ainsi que des libellés, ont été renforcés avant les préparations sélectionnées.
Les anciens moteurs et mesures ne sont pas modifiés ; les résultats ne sont pas ajustés après préparation.
Les sources `bf079a784fea597ee2d338619297fc2aa3baa771` sont publiées et vérifiées avant ces opérations.
La préparation fictive termine avec le code `0` et conserve `protocol.json`, `report.md` et `grids.svg`.

| Objet conservé dans le protocole fictif | Nombre |
|---|---:|
| Propositions futures | `400` |
| Zéros futurs inclus / autres propositions | `16 / 384` |
| Clés distinctes `(rôle,groupe,dx,dy)` sur quatre problèmes | `292` |
| Couples de décalages distincts par problème | `73` |
| Occurrences répétées signalées | `108` |
| Propositions exécutées dans ce lot | `0` |
| Nouveaux ajustements / décodages / évaluations PRF / gradients | `0 / 0 / 0 / 0` |

Pour les `400` propositions, les nouveaux coûts observés, différences, coûts relatifs et rapports restent inconnus avec `not_executed`.
Le champ `execution_authorized` reste faux ; aucune nouvelle covariance n’est calculée ou inversée.
Les anciens états dans `inherited_state` restent conservés ; leurs valeurs ne deviennent pas des mesures nouvelles.
Les prévisions dans `preview` restent algébriques, sans nouveau modèle ajusté, seuil de localité ou réussite future annoncée.
Les répétitions restent identifiées ; les clés ne sont pas des positions célestes ou observations indépendantes.

**Statut de la préparation réelle privée : complète.** Les protocoles et toutes les nouvelles descriptions réelles restent privés.
Aucun nouveau chiffre, chemin, horaire, coordonnée ou média réel n’est publié ici.
Ce statut est fourni par le coordinateur, sans lecture des produits réels par l’agent documentaire.
Les revues sont internes ; aucune validation scientifique externe n’est annoncée.

**Portée.** Les préparations complètes ne sont pas des essais d’image exécutés.
Le budget futur de `400` ajustements et `16` décodages n’est pas utilisé dans ce lot.
Un autre mandat et un plan d’exécuteur publié avant code restent nécessaires pour lancer cet essai distinct.
Les hypothèses de précision, covariance, localité, cause des refus et réussite future restent à vérifier.
Aucune ancienne mesure n’est réadmise et aucune nouvelle qualification instrumentale ou autorisation de grande fouille n’est donnée.

## 94. Vérifier l’exécuteur sur une image fictive conservée

**But.** Vérifier le parcours de calcul sur l’image fictive déjà conservée, sans utiliser les photos privées.
Ce guide accompagne `0.17.0-alpha.29`, équivalent de paquet `0.17.0a29`.
Le [plan S25](../ROADMAP.md#t1-s2d-25--préparer-lexécuteur-sur-une-image-fictive) fixe le mandat avant code et les essais sélectionnés.
**État : exécuteur bloqué sur l’image fictive, pas prêt pour les photos.** Le parcours de quatre cents calculs n’est pas validé.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre ce qui sera vérifié

Un exécuteur est le programme qui applique les fiches d’un protocole.
Le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) décrit des décalages proposés, sans les exécuter.
Un décalage déplace le centre imposé d’un modèle, une représentation calculée de la lumière.
Un ajustement cherche les autres paramètres du modèle, avec ce centre imposé.
Un pixel est une case de l’image ; un décodage lit les valeurs conservées dans le fichier image.

Le protocole garde `execution_authorized=false`, qui signifie « exécution non autorisée » dans son mandat de préparation.
S25 ajoute un reçu distinct : `fictional_execution_authorized=true` et `real_execution_authorized=false`.
Ce reçu décrit seulement l’autorisation du parcours fictif ; il ne transforme pas le protocole S24.
Tout protocole réel est refusé avant empreinte d’image, en-tête, lecture des pixels ou import numérique.
L’en-tête est la partie du fichier qui décrit l’image.
Un import numérique charge un outil de calcul ; cette barrière précède même ce chargement.

![Schéma conceptuel : protocole conservé, mandat fictif séparé, deux portes zéro avant chaque profil, arrêt au premier échec](images/executeur-petits-pas-t1.svg)

**Lire sans image.** L’image fictive conservée et le protocole inchangé passent d’abord les contrôles de provenance.
Un reçu séparé limite l’autorisation aux données fictives.
Pour chaque niveau et rôle, deux contrôles zéro doivent réussir avant les quarante-huit autres calculs.
L’ordre reste fixé ; le premier échec arrête la suite et conserve les inconnues.
Le dessin décrit un parcours et ses plafonds, pas une capture d’application ou des résultats mesurés.

### 2. Garder les mêmes problèmes et les mêmes règles

Un rôle distingue `reference` de `witness`, le témoin déjà accepté dans l’étude précédente.
Un groupe distingue les références `00` et `01` de chaque rôle.
Une porte zéro vérifie un calcul sans déplacement par rapport à sa référence historique.
Les contrôles restent bilatéraux : une hausse ou une baisse excessive du coût bloque la suite.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
La comparaison garde le repère historique `1e-6`, égalité incluse.

Chaque cellule repart des paramètres originaux de sa référence, jamais d’une cellule voisine ou d’un zéro réoptimisé.
Les paramètres ajustés avec un centre imposé sont appelés paramètres de nuisance ; ils décrivent notamment la forme et le fond.
Fonds, poids, masques, centres, bornes, tolérances et décisions historiques restent inchangés.
Une covariance décrit des variations liées entre paramètres ; aucune nouvelle covariance n’est calculée ou inversée.

| Élément fixé avant les nouveaux coûts | Contrat fictif |
|---|---|
| Niveaux, dans cet ordre | `1 / 2 / 3 / 4` |
| Rôles par niveau | `reference`, puis `witness` |
| Groupes par rôle | `00`, puis `01` |
| Pas par niveau, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16`, un par phase |
| Clés distinctes et répétitions conservées | `292 / 108` |

Une clé est l’étiquette `(rôle,groupe,dx,dy)` ; `dx` et `dy` indiquent les décalages horizontal et vertical.
Les clés répétées restent des répétitions ; elles ne deviennent pas des observations indépendantes.
L’ordre utilise `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
Le lecteur natif conserve les pixels, sans interpolation, dématriçage ou retournement.
L’interpolation calcule des valeurs entre cases ; le dématriçage reconstruit des couleurs depuis le motif du capteur.
Aucune meilleure cellule ou nouvelle limite d’admission n’est choisie après les résultats.

### 3. Retrouver les entrées fictives et l’environnement

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette observée emploie les versions ci-dessous ; le minimum Python `3.12` ne remplace pas cette recette précise.

| Outil | Version observée |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, pour les tests | `7.4.4` |

Ces outils lisent les images, calculent les modèles ou vérifient le programme.
Une autre version n’est pas présumée compatible ; conserver un refus de provenance différente.
La provenance relie un fichier à ses sources, versions et empreintes vérifiées.

L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le protocole S24 doivent déjà exister avec toute leur filiation.
La filiation est la chaîne des rapports cités, avec leurs chemins relatifs et empreintes.
Ne pas recréer l’image, déplacer seulement le protocole ou relancer une ancienne commande à version figée.
Les métadonnées anciennes sont relues ; les anciennes portes applicatives ne sont pas exécutées ou contournées.
Le contrôle explique un littéral de version `26 → 29` uniquement en mémoire, pour vérifier la source fonctionnelle.
Les octets ainsi comparés ne sont ni écrits ni exécutés ; les chemins des modules effectivement chargés sont contrôlés.
Une normalisation en mémoire est une comparaison temporaire, pas une autorisation de modifier un ancien pilote.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base, avec entrées, références et sorties sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau pilote et son environnement restent ceux de la version actuelle.
Ne pas utiliser USB, D:, catalogue ou réseau d’analyse.

Les commandes suivantes attendent chaque processus et arrêtent la boucle au premier code d’échec.
Avec cette version, elles reproduisent un diagnostic bloqué au premier profil, pas un parcours complet réussi.
Elles ne mesurent pas seules la mémoire, le disque ou la durée.
Faire surveiller chaque vrai processus avant de lancer ce parcours avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C:.
Gio est une unité de taille des fichiers ou de la mémoire.
Au premier incident, conserver les sorties et ne lancer aucune phase suivante.

### 4. Exécuter les phases dans leur ordre fixé

Si une sortie existe déjà, choisir un autre dossier neuf ; ne pas écraser ou supprimer l’essai précédent.
Les dossiers restent sans lien symbolique ou point de réanalyse, des renvois vers d’autres emplacements.

1. Fixer les chemins fictifs et l’empreinte du protocole conservé.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/executeur-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole, les rapports cités et l’unique image fictive restent accessibles sous la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Lire l’autorisation historique sans modifier le protocole.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**À vérifier.** `execution_authorized` reste faux ; l’autorisation fictive S25 sera décrite dans les nouveaux reçus.
La lecture d’un protocole complet ne prouve pas que ses propositions ont été calculées.

3. Exécuter les zéros puis les profils, sous surveillance des ressources.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Chaque commande `zero` termine avant sa commande `profile` ; les deux portes doivent passer.
Les deux rôles terminent avant le niveau suivant ; aucun calcul de référence initiale supplémentaire n’est demandé.
Chaque dossier `zero` garde `zero.json`, `zero-seal.json` et `progress.jsonl`.
Chaque dossier `profile` garde `profile.json`, `profile-seal.json` et `progress.jsonl`.
Un sceau relie les octets d’un produit à ses entrées ; `progress.jsonl` garde les événements ligne par ligne.
Si une phase échoue, conserver `failure.json` et les compteurs partiels ; aucun sceau valide ne remplace cet incident.
Ne pas relancer un ajustement pour obtenir une réussite ou changer les sources après le début du parcours sélectionné.

4. Résumer les états conservés, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** `summary.json` et `report.md` décrivent les états présents, sans image, nouveau modèle ou paquet numérique.
Le code `0` indique une sortie complète et vérifiée ; le code `2` signale une frontière ou sortie incomplète.
Ce code ne qualifie aucune précision scientifique.
La synthèse conserve les quatre cents états prévus, même si le parcours s’arrête.
Après un échec, lancer seulement cette synthèse documentaire, sans poursuivre les calculs.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Les états `computed`, `blocked`, `interrupted` et `unprocessed` distinguent calcul, blocage, interruption et absence de traitement.
Chaque état non calculé conserve sa raison ; une valeur inconnue n’est jamais remplacée par zéro.
Une sortie devient invalide si une entrée ou source change après le parcours.

### 5. Résoudre un problème sans modifier l’expérience

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le protocole décrit des données réelles | Conserver le refus ; ne lire aucune image réelle |
| Un rapport manque ou son empreinte diffère | Conserver le refus de provenance, sans substituer un autre rapport |
| Une porte zéro échoue | Arrêter ; les cellules suivantes restent bloquées avec leur raison |
| Une limite de ressource est franchie | Arrêter ; conserver événements, compteurs et sortie partielle |
| Une valeur est inconnue | Lire sa raison ; ne pas la transformer en résultat nul |
| Le résultat semble prometteur | Garder toutes les cellules ; ne pas choisir une meilleure référence |
| Une bibliothèque diffère | Garder le refus de provenance ; ne pas retirer le contrôle |
| La grille historique refuse un petit pas | Conserver l’arrêt ; ne pas modifier la grille ou relancer le profil |

**Petite vérification.** Le protocole reste non autorisant ; le reçu S25 autorise uniquement l’image fictive conservée.
Une porte passée vérifie un prérequis local ; elle ne prouve ni minimum global, covariance correcte ou précision instrumentale.

### 6. Situer ce travail dans la recherche de mobiles

S21 et S22 ont déjà utilisé des copies locales de vraies photos ; leurs nouveaux détails restent privés.
S23 et S24 ont décrit des rapports et préparé un protocole, sans produire de nouveaux candidats.
S25 vérifie un exécuteur fictif ; cette étape ne lance pas une fouille des archives.
Le [journal public](../JOURNAL-CANDIDATS.md) conserve trois associations plausibles avec des satellites connus, sans identité confirmée ou nouvelle découverte.
Le [README](../README.md) présente les parcours déjà disponibles et leurs limites.
Trouver un nouvel astéroïde, une comète ou un satellite n’est pas garanti.
L’essai sur photos privées demandera encore son mandat, son contrat et des contrôles distincts.
La commande reste expérimentale hors `gar` ; son manuel DITA n’est pas modifié par ce parcours.

### 7. Bilan négatif vérifié du 23 décembre 2026

**Exécuteur bloqué.** Le premier profil fictif rencontre une limite d’intégration ; cet exécuteur n’est pas prêt pour les photos.
La sélection reste arrêtée ; aucun niveau ou rôle suivant n’est lancé.
Aucun ajustement n’est relancé.
Ce blocage logiciel ne démontre pas un échec physique du Seestar S50.

**Portée des tests.** La suite de `44` tests passe ; la copie propre passe les mêmes `44` tests.
Ces tests emploient des doubles d’entrées-sorties, sans ajustement natif de l’image sélectionnée.
Un double remplace une fonction réelle par un comportement contrôlé pour vérifier une partie du programme.
Ces doubles n’ont pas reproduit la garde de grille historique ; leur réussite ne valide donc pas cette intégration native.

**Cause observée.** Les deux portes zéro du premier niveau, rôle `reference`, passent avec le code `0`.
Le profil correspondant s’arrête avec le code `2` : `Cellule non prévue. / Unregistered profile cell.`
La fonction S16 conservée accepte seulement la grille `[-0.5,-0.25,0,0.25,0.5]`.
Elle refuse le décalage `[-0.25,-0.125]` avant l’optimiseur, le calcul qui cherche les paramètres du modèle.
Les petits déplacements préparés ne respectent donc pas le contrat de cette ancienne fonction.
Aucune garde n’est contournée et aucune source n’est modifiée après ce constat.

Les sources `b0a404fba7d63e1f233f1715d09f526889e27b87` ont été publiées avant la sélection et restent gelées pendant celle-ci.
Le protocole S24 garde `execution_authorized=false` ; le reçu S25 conserve `real_execution_authorized=false`.
La synthèse termine avec le code `2`, en gardant un registre valide de tous les états prévus.
`complete=true` décrit ce registre ; `execution_complete=false` indique que les calculs prévus ne sont pas terminés.

| Registre fictif observé | Nombre ou état |
|---|---:|
| États prévus et enregistrés | `400` |
| Calculés : `computed` | `3` |
| Interrompu : `interrupted` | `1` |
| Non traités : `unprocessed` | `46` |
| Bloqués : `blocked` | `350` |
| Tentatives enregistrées, dont une refusée avant l’optimiseur | `4` |
| Ajustements revenus avec un résultat calculé | `3` |
| Décodages natifs | `2` |
| Appels de résidus connus / total | `62 / inconnu` |
| Nouveaux candidats | `0` |

Un résidu est un écart entre données et modèle ; le total d’appels reste inconnu pour la tentative interrompue.
Les tentatives enregistrées ne sont pas toutes des optimisations exécutées.
Les inconnues ne sont pas des coûts nuls ; les plafonds ne sont pas des calculs réalisés.
Le bilan conserve les seuils, moteurs, références et refus historiques, sans nouvelle admission ou qualification de précision.
Les trois associations plausibles du journal restent inchangées, avec des satellites connus et aucune identité confirmée.
Aucune photo réelle n’est lue ; aucune détection supplémentaire ou fouille des archives n’est réalisée.

**Suite à planifier.** Un nouveau contrat de fonction doit accepter les déplacements préparés sans modifier la grille historique.
Cette suite demandera un plan publié avant code, puis des tests qui exercent réellement la garde rencontrée.
Ni cette fonction nouvelle, ni un essai sur photos privées ne sont implémentés ou autorisés par ce bilan.

## 95. Essayer une fonction distincte pour les petits déplacements

**But.** Vérifier un nouveau contrat de décalage sur l’image fictive conservée, sans modifier les anciennes fonctions.
Ce guide accompagne `0.17.0-alpha.30`, équivalent de paquet `0.17.0a30`.
Le [plan S26](../ROADMAP.md#t1-s2d-26--ajouter-une-fonction-distincte-pour-les-petits-déplacements) fixe le domaine et les limites avant code.
**État : parcours fictif complet et relu ; essais sur photos privées non autorisés.** Aucune qualification instrumentale n’est déduite.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre le blocage et le nouveau contrat

Un décalage indique un déplacement du centre imposé à un modèle, une représentation calculée de la lumière.
`dx` désigne le décalage horizontal ; `dy`, le décalage vertical.
Un pixel est une case de l’image ; un ajustement cherche les autres paramètres du modèle avec ce centre imposé.
Le domaine d’une fonction est l’ensemble des valeurs qu’elle accepte.

Le [bilan S25](VERIFIER-EXECUTEUR-PETITS-PAS-T1.md) reste bloqué et conservé, avec ses sources, erreurs et résultats.
Sa fonction historique refuse les petits décalages hors de son ancienne grille avant de chercher les paramètres.
S26 crée une fonction séparée : `small_displacement_profile.fit_profile_cell`.
Son domaine accepte exactement les vingt-cinq couples de chaque niveau S24, sans valeur arbitraire.
Le nouvel exécuteur `run_small_displacement_trial_v2.py` appelle cette fonction ; il ne relance pas le parcours S25 bloqué.
La grille `GRID`, la garde et les résultats S16 restent inchangés.
Une garde est un contrôle qui refuse une entrée hors du contrat prévu.

![Schéma conceptuel : ancien blocage conservé, nouveau domaine exact, opérations numériques vérifiées séparément, portes avant profils fictifs](images/fonction-petits-pas-t1.svg)

**Lire sans image.** L’ancien parcours bloqué reste historique et inchangé.
Une nouvelle fonction reçoit seulement les couples de décalages prévus pour chaque niveau.
Son corps numérique est comparé séparément au corps historique, après la validation du domaine.
Les portes zéro précèdent les profils ; le premier incident arrête le parcours.
Le schéma décrit le contrat et les plafonds, pas une capture d’application ou des résultats mesurés.

### 2. Distinguer domaine nouveau et calcul conservé

Le contrat conserve les opérations numériques historiques après la validation du domaine.
Le contrôle compare leur AST, une structure représentant les instructions du programme.
Une identité AST du corps ne vérifie pas le domaine ; les anciennes et nouvelles gardes doivent aussi être testées réellement.
Ce contrôle ne prouve ni précision instrumentale, minimum global ou covariance correcte.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est calculée ou inversée.

Les noms des fonctions historiques sont repris localement dans le nouveau module, sans remplacer leurs variables globales.
Le résidu, l’adaptateur rho, les méthodes TRF/BVLS, les tolérances, bornes et départs restent ceux du contrat conservé.
Un résidu est un écart entre données et modèle.
L’adaptateur fixe le pas numérique du paramètre rho, qui décrit une partie de la forme du profil.
Ce pas absolu vaut `0.0001` pour calculer une dérivée, le changement local d’une fonction.
Ce calcul n’est pas une nouvelle mesure du centre.
TRF et BVLS sont les méthodes conservées pour chercher les paramètres avec leurs bornes.
Chaque cellule repart des paramètres originaux, jamais d’une voisine ou d’un zéro réoptimisé.
Fonds, poids, masques, centres, guides et décisions historiques restent inchangés.

| Élément fixé avant les coûts | Contrat fictif |
|---|---|
| Niveaux, dans cet ordre | `1 / 2 / 3 / 4` |
| Facteurs correspondants | `1/2 / 1/4 / 1/8 / 1/16` |
| Pas correspondants, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Couples admis par niveau | `25` |
| Rôles par niveau | `reference`, puis `witness` |
| Groupes par rôle | `00`, puis `01` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16`, un par phase |
| Clés distinctes et occurrences répétées | `292 / 108` |

Un rôle distingue la référence de son témoin ; les groupes distinguent les deux références de chaque rôle.
Une clé identifie `(rôle,groupe,dx,dy)` ; une répétition n’est pas une observation indépendante.
Les décalages suivent `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
Une porte zéro compare un calcul sans déplacement à son coût historique, qui résume les écarts pondérés.
Les poids conservés donnent leur importance aux écarts.
La porte reste bilatérale au repère `1e-6`, égalité incluse ; une baisse excessive bloque aussi les profils.
Aucune meilleure cellule, nouvelle admission ou limite de localité n’est choisie après résultat.

### 3. Retrouver l’atelier fictif sans refaire les anciens parcours

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise les versions ci-dessous ; leur provenance doit être vérifiée pour ce nouveau parcours.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.

| Outil | Version consignée |
|---|---|
| Python | `3.13.6` |
| NumPy | `2.4.1` |
| SciPy | `1.18.1` |
| Astropy | `7.2.0` |
| Photutils | `3.1.1` |
| Pillow | `13.0.0` |
| pytest, pour les tests | `7.4.4` |

La provenance relie les fichiers à leurs sources, versions et empreintes vérifiées.
L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) doivent déjà exister.
Conserver toute leur filiation : rapports cités, chemins relatifs et empreintes.
Ne pas créer une nouvelle image, de nouvelles références initiales ou une ancienne réussite artificielle.
Déplacer seulement le protocole ne conserve pas sa filiation.
Les anciennes métadonnées sont relues sans exécuter une ancienne commande à version figée ou contourner sa porte.
Seule la version `26 → 30` peut être expliquée en mémoire pour comparer la source fonctionnelle.
Aucun octet normalisé n’est écrit ou exécuté ; les chemins des modules chargés sont contrôlés.

Le protocole S24 garde `execution_authorized=false` ; les nouveaux reçus autorisent uniquement le fictif.
Ils conservent `real_execution_authorized=false` et ne transforment pas l’ancien protocole.
Tout protocole réel est refusé avant empreinte ou en-tête FITS, lecture des pixels ou import numérique.
Un en-tête décrit l’image ; un import numérique charge un outil de calcul.
Aucune photo réelle, recherche de candidats ou requête de catalogue n’appartient à ce mandat.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base, avec entrées, références et sorties sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Les sources du nouvel exécuteur et son environnement restent ceux de la version actuelle.
Garder les sorties neuves, sans USB, D:, lien symbolique ou point de réanalyse.
Un lien symbolique ou point de réanalyse redirige vers un autre emplacement.

### 4. Exécuter le nouveau parcours dans des dossiers neufs

Les commandes attendent chaque fin et arrêtent la boucle au premier code d’échec.
Elles ne mesurent pas seules les ressources ; faire surveiller les vrais processus avant de commencer avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Choisir une sortie distincte de S25, sans écraser ses erreurs ou résultats.

1. Fixer les chemins fictifs et l’empreinte du protocole conservé.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$runs = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/runs'
$synthese = Join-Path $baseAtelier 'local/fonction-petits-pas-t1/summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** L’unique image fictive et tous les JSON cités restent accessibles sous la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Lire l’autorisation historique sans modifier le protocole.

```powershell
Get-Content $protocoleS24 -Raw | ConvertFrom-Json | Select-Object schema, complete, execution_authorized | ConvertTo-Json
```

**À vérifier.** `execution_authorized` reste faux ; l’autorisation fictive du nouveau mandat est séparée.
Un protocole complet ne prouve pas que ses calculs sont exécutés.

3. Exécuter les zéros puis les profils du nouveau contrat.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Chaque `zero` termine avant `profile` ; ses deux portes doivent passer avant les autres cellules.
Chaque rôle termine avant le suivant ; chaque niveau termine avant le suivant.
Les dossiers gardent `zero.json`, `zero-seal.json`, puis `profile.json` et `profile-seal.json`.
Un sceau relie les octets du produit à ses sources, entrées et prédécesseurs exacts.
Au premier incident, conserver les compteurs et sorties partielles ; ne pas relancer ou modifier la recette.

4. Résumer les états conservés, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_small_displacement_trial_v2.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** `summary.json` et `report.md` décrivent tous les quatre cents états, sans image, modèle ou import numérique supplémentaire.
Les schémas `gar-small-displacement-v2-*` distinguent ces produits des anciens reçus.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale un parcours incomplet ou un incident.
Aucun code ne qualifie une découverte ou une précision instrumentale.
Après un échec, seule cette synthèse documentaire peut suivre ; aucun calcul supplémentaire n’est lancé.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Chaque état calculé, interrompu, non traité ou bloqué garde son statut et sa raison.
Une inconnue n’est jamais remplacée par zéro ; les compteurs partiels restent distingués des totaux connus.
Une entrée ou source modifiée tardivement invalide la sortie.

### 5. Dépanner sans changer les règles

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un décalage sort du domaine exact de son niveau | Conserver le refus ; ne pas élargir les grilles |
| Une porte zéro échoue | Arrêter ; ne lancer aucun profil suivant |
| Un protocole réel est proposé | Conserver le refus avant toute lecture d’image |
| Une empreinte ou bibliothèque diffère | Garder le refus de provenance ; ne pas retirer son contrôle |
| Une ressource manque | Arrêter ; conserver événements et compteurs partiels |
| Une cellule reste inconnue | Garder sa raison, sans inventer un coût nul |
| Un résultat semble favorable | Conserver toutes les cellules et leurs limites, sans choisir une nouvelle référence |

**Petite vérification.** Changer un contrat dans une fonction séparée ne modifie pas le domaine de la fonction historique.
Le domaine et le corps numérique demandent des contrôles distincts ; aucun ne remplace un essai natif complet.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette étape n’ajoute aucun candidat et n’autorise pas encore un essai sur photos privées ou une grande fouille.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

### 6. Bilan du parcours fictif du 29 décembre 2026

**Parcours complet.** Les seize phases fictives et leur synthèse terminent avec le code `0`.
Le registre conserve `complete=true` et `execution_complete=true`, avec toutes les cellules prévues calculées.
Les revues internes des reçus par deux agents sont terminées, sans blocage signalé.
Elles ne constituent pas une validation scientifique externe.

**Tests et contrat.** La copie propre passe `65` tests.
La couverture comprenait d’abord `64` cas ; un test de raccordement a porté ce total à `65` avant le gel.
Un raccordement est le lien entre l’exécuteur et la fonction réellement appelée.
Le contrôle confirme l’identité AST du corps numérique S16 après la validation du domaine.
Les domaines des anciennes et nouvelles fonctions sont testés séparément ; une identité du corps ne remplace pas ce contrôle.
La grille historique `GRID`, ses gardes, les sources S25 et son arrêt restent conservés.
Le succès de cette nouvelle fonction ne corrige pas rétroactivement le bilan S25.

Les sources `2d44b1ef4d5f8dc124b2480b9b8e9deadeadb772` sont publiées avant le parcours sélectionné.
Elles restent gelées pendant les calculs, sans retouche ou reprise pour obtenir une réussite.
Les nouveaux reçus distinguent la fonction S26 de l’ancien exécuteur bloqué.

| Résultat du parcours fictif | Nombre |
|---|---:|
| Phases terminées avec le code zéro | `16` |
| Cellules prévues et calculées : `computed` | `400` |
| Portes zéro réussies | `16` |
| Autres cellules calculées | `384` |
| Décodages natifs de l’image fictive | `16` |
| États bloqués / interrompus / non traités | `0 / 0 / 0` |
| Nouveaux candidats | `0` |

Ces nombres décrivent cette image fictive et ce contrat fixé, sans annoncer une performance générale.
Les quatre références initiales fictives étaient déjà acceptées, y compris celles du rôle `reference`.
Ce jeu ne reproduit pas les références réelles refusées.
Les répétitions restent identifiées ; elles ne deviennent pas des observations indépendantes.
Les `384` changements de coût hors zéro sont positifs ; aucune borne n’est active dans ce cas fictif.
Un changement positif indique un coût supérieur à celui de sa propre référence, sans prouver un minimum global.

**Accord local observé.** Un rapport compare le changement de coût observé à sa prévision locale Gauss–Newton.
Cette prévision est une approximation mathématique, pas une nouvelle mesure indépendante.
Un rapport proche de `1` indique ici un accord entre ces deux valeurs.

| Niveau fictif | Plus petit / plus grand rapport hors zéro |
|---|---|
| `1` | `0.95368049 / 1.01569080` |
| `2` | `0.98294930 / 1.01131369` |
| `3` | `0.99253207 / 1.00641030` |
| `4` | `0.99637515 / 1.00336245` |

Sur ces quatre références fictives, les intervalles se resserrent vers `1` lorsque les pas diminuent.
Ce constat reste descriptif ; aucun seuil, limite de localité ou précision physique n’en est déduit.
Les mesures d’optimalité restent au-dessus du critère `gtol=1e-8`.
L’optimalité décrit ici la pente locale du coût ; un arrêt numérique ne prouve pas une pente nulle.
Un code zéro vérifie le parcours et ses produits, sans prouver une précision instrumentale ou un minimum global.
Aucune covariance nouvelle, meilleure cellule, admission ou limite de localité n’est choisie.
Les références, seuils, méthodes et refus historiques restent inchangés.

**Portée.** Aucun FITS réel, support USB ou catalogue n’est utilisé par cet essai.
Le protocole S24 garde `execution_authorized=false` ; les reçus S26 gardent `real_execution_authorized=false`.
Les trois associations plausibles de satellites connus restent non confirmées, sans nouveau candidat ou nouvelle découverte.
Un essai sur photos privées exige encore un mandat, un contrat et des contrôles distincts.
Ce parcours fictif ne lance pas une fouille des archives et ne garantit pas de trouver de nouveaux objets.

## 96. Préparer un essai limité sur une copie Seestar conservée

**But.** Expliquer un essai autorisé sur une seule copie locale, avec une reproduction publique entièrement fictive.
Ce guide accompagne `0.17.0-alpha.31`, équivalent de paquet `0.17.0a31`.
Le [plan S27](../ROADMAP.md#t1-s2d-27--essai-limité-sur-une-copie-seestar) fixe le périmètre avant code et les essais sélectionnés.
**État : témoin fictif et essai réel borné terminés.** Les nouveaux détails réels restent privés.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre ce que le nouveau mandat autorise

Un protocole décrit les calculs prévus ; un reçu décrit leur autorisation et les fichiers exactement concernés.
Le protocole S24 garde `execution_authorized=false`, même lorsque le nouveau reçu autorise un parcours distinct.
Les refus réels de S25 et S26 restent inchangés ; aucune ancienne porte n’est contournée.
Le nouvel exécuteur est `run_real_small_displacement_trial.py`.
Il réutilise la [fonction S26](ESSAYER-FONCTION-PETITS-PAS-T1.md), sans changer son domaine ou son corps numérique.
Un domaine est l’ensemble des entrées admises par une fonction.

Le mandat réel concerne seulement la copie Seestar déjà locale, son protocole S24 et ses quatre références conservées.
Il ne crée aucune image, référence initiale, injection, covariance ou association nouvelle.
Une référence est un résultat conservé avant les déplacements ; une covariance décrit des variations liées entre paramètres.
Avant le réel, le témoin utilise l’unique image fictive conservée, avec son propre reçu et ses propres plafonds.
Le témoin fictif doit terminer avant l’essai réel limité.

![Schéma conceptuel : protocole inchangé, reçu distinct lié aux fichiers, témoin fictif préalable, portes avant profils et résultats réels privés](images/essai-seestar-petits-pas-t1.svg)

**Lire sans image.** Le protocole historique conserve son autorisation fausse.
Un reçu séparé relie son empreinte, le chemin exact de la copie et l’empreinte de cette copie.
Le témoin fictif précède l’essai réel limité ; chacun garde son budget distinct.
Les portes zéro précèdent les profils et le premier incident arrête les phases suivantes.
Les nouveaux rapports et médias réels restent privés ; le dessin ne représente aucun résultat ou écran réel.

### 2. Garder les mêmes calculs et les mêmes limites

Un pixel est une case de l’image ; un décalage déplace le centre imposé au modèle de lumière.
Un ajustement cherche les autres paramètres du modèle avec ce centre imposé.
Un décodage lit les valeurs du fichier image ; les pixels ne sont ni interpolés ni retournés.
Chaque cellule repart des paramètres originaux, jamais d’une voisine ou d’un zéro réoptimisé.
Les centres, fonds, poids, masques, guides, tolérances et méthodes restent conservés.

| Élément fixé | Contrat de chaque parcours |
|---|---|
| Niveaux | `1 / 2 / 3 / 4` |
| Pas correspondants, en pixel | `0.125 / 0.0625 / 0.03125 / 0.015625` |
| Rôles dans chaque niveau | `reference`, puis `witness` |
| Groupes dans chaque rôle | `00`, puis `01` |
| Chaque niveau et rôle | `2` zéros, puis `48` cellules si les portes passent |
| Plafond des ajustements | `400`, dont `16` zéros et `384` autres cellules |
| Plafond des décodages natifs | `16` |
| Repère bilatéral historique | `1e-6`, égalité et baisse incluses |

Une porte zéro vérifie un calcul sans déplacement contre sa propre référence historique.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
Une hausse ou baisse excessive du coût bloque la suite ; aucun seuil n’est modifié après résultat.
Les rôles distinguent référence et témoin ; les groupes distinguent leurs deux références.
Les décalages suivent `dx` à l’extérieur et `dy` à l’intérieur, tous deux croissants.
`dx` est horizontal ; `dy` est vertical.
Les répétitions restent identifiées ; elles ne deviennent pas des observations indépendantes.
Aucune meilleure cellule, nouvelle admission ou précision instrumentale n’est déduite d’un code de sortie.

### 3. Retrouver l’atelier fictif et préparer son reçu

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` et Pillow `13.0.0`.
Les tests utilisent pytest `7.4.4` ; vérifier la provenance de ces outils pour ce parcours.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
La provenance relie les fichiers à leurs sources, versions et empreintes vérifiées.

L’[atelier fictif S22](COMPARER-TEMOIN-ACCEPTE-T1.md) et le [protocole S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) doivent déjà exister.
Conserver leur filiation complète : rapports cités, chemins relatifs et empreintes.
Déplacer seulement le protocole ne conserve pas cette chaîne de preuves.
Ne pas relancer les anciennes commandes à version figée ou créer une nouvelle image pour obtenir une réussite.
Les contrôles du reçu, des sources et des JSON précèdent l’empreinte FITS, son en-tête et ses pixels.
Un en-tête est la partie du fichier qui décrit l’image.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouvel exécuteur et son environnement restent ceux de la version actuelle.
Les commandes publiques ci-dessous concernent seulement le fictif ; elles ne sélectionnent aucune photo privée.

1. Fixer les chemins fictifs et l’empreinte du protocole.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$atelierS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1'
$autorisation = Join-Path $atelierS27 'authorization.json'
$runs = Join-Path $atelierS27 'runs'
$synthese = Join-Path $atelierS27 'summary'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et tous ses rapports restent accessibles ; le dossier de sortie doit être neuf.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Écrire le reçu fictif depuis les métadonnées conservées.

```powershell
$metadata = Get-Content $protocoleS24 -Raw | ConvertFrom-Json
if ($metadata.input_kind -ne 'synthetic') { throw 'Fictional protocol required' }
if ($metadata.execution_authorized -ne $false) { throw 'S24 authorization must stay false' }
New-Item -ItemType Directory -Path $atelierS27 -ErrorAction Stop | Out-Null
$recu = [ordered]@{
    schema = 'gar-real-small-displacement-authorization-1'
    input_kind = 'synthetic'
    protocol_sha256 = $empreinteProtocole
    frame = [ordered]@{
        local_copy = $metadata.source_manifest.frame.local_copy
        sha256 = $metadata.source_manifest.frame.sha256
    }
    scope = 'S27_fixed_400_cell_trial'
    execution_authorized = $true
    maximum_new_fits = 400
    maximum_native_decodes = 16
    protocol_execution_authorized = $false
}
[IO.File]::WriteAllText($autorisation, ($recu | ConvertTo-Json -Depth 5) + "`n", [Text.UTF8Encoding]::new($false))
$empreinteAutorisation = (Get-FileHash $autorisation -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le reçu contient uniquement les clés du contrat ; `frame` reprend exactement le chemin relatif et l’empreinte conservés.
Le code lit seulement des JSON et écrit un nouveau reçu ; il ne calcule pas une empreinte FITS.
`input_kind=synthetic` décrit les données fictives ; le type réel distinct reste réservé au mandat local exact.
Un reçu ne donne aucune autorisation générale sur les archives ou d’autres images.
Le protocole S24 reste inchangé, avec son autorisation fausse.

### 4. Exécuter le témoin fictif sous surveillance

Les commandes attendent chaque fin et arrêtent la boucle au premier code d’échec.
Elles ne mesurent pas seules les ressources ; faire surveiller les vrais processus avant de commencer avec un accompagnateur.
Chaque phase garde `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Utiliser des sorties neuves, sans USB, D:, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements ; aucune copie supplémentaire ou requête astronomique n’est nécessaire.

3. Exécuter les zéros puis les profils autorisés du témoin fictif.

```powershell
New-Item -ItemType Directory -Path $runs -ErrorAction Stop | Out-Null
foreach ($niveau in 1..4) {
    foreach ($role in @('reference', 'witness')) {
        $parentPhase = Join-Path $runs "level-$niveau/$role"
        New-Item -ItemType Directory -Path $parentPhase -ErrorAction Stop | Out-Null
        $zero = Join-Path $parentPhase 'zero'
        $profil = Join-Path $parentPhase 'profile'
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py zero $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --output $zero
        if ($LASTEXITCODE -ne 0) { throw "zero: level=$niveau role=$role code=$LASTEXITCODE" }
        & .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py profile $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --level $niveau --role $role --zero $zero --output $profil
        if ($LASTEXITCODE -ne 0) { throw "profile: level=$niveau role=$role code=$LASTEXITCODE" }
    }
}
```

**À vérifier.** Les deux portes de chaque `zero` doivent passer avant `profile`.
Chaque rôle termine avant le suivant ; chaque niveau termine avant le suivant.
Les dossiers gardent `zero.json`, `zero-seal.json`, puis `profile.json` et `profile-seal.json`.
Un sceau relie les octets du produit à ses sources, entrées et autorisation exactes.
Au premier incident, conserver les compteurs et sorties partielles ; ne pas reprendre ou modifier la recette.
Une réussite fictive ne qualifie pas automatiquement les références réelles.

4. Résumer les états, y compris après un arrêt.

```powershell
& .\.venv\Scripts\python.exe examples/run_real_small_displacement_trial.py summarize $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisation --expected-authorization-sha $empreinteAutorisation --runs $runs --output $synthese
$LASTEXITCODE
```

**À vérifier.** La synthèse conserve les quatre cents états et leurs raisons, sans image, nouveau modèle ou import numérique.
`summary.json` et `report.md` gardent ce bilan ; leurs schémas `gar-real-small-displacement-*` distinguent le nouvel exécuteur.
Le code `0` indique une sortie complète vérifiée ; le code `2` signale un incident ou parcours incomplet.
Après un échec, seule cette synthèse documentaire peut suivre ; aucun profil suivant n’est lancé.
Une valeur inconnue n’est jamais remplacée par zéro ; les compteurs partiels ne deviennent pas des totaux connus.

5. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $synthese 'report.md')
```

**À vérifier.** Le rapport décrit le parcours fictif et ses limites ; il ne reproduit aucun rapport privé.
Une source, entrée ou autorisation modifiée tardivement invalide la sortie.

### 5. Dépanner et préserver le périmètre

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le reçu manque ou son empreinte diffère | Garder le refus avant toute lecture d’image |
| Le chemin, type ou SHA de copie ne correspond pas | Garder le refus ; ne pas substituer une autre image |
| Une porte zéro échoue | Arrêter les phases dépendantes et conserver la raison |
| Une ressource manque | Arrêter ; conserver les événements et compteurs partiels |
| Une valeur reste inconnue | Garder sa raison, sans inventer un coût nul |
| Un résultat semble favorable | Conserver toutes les cellules ; ne pas réadmettre une mesure historique |

**Petite vérification.** Un mandat distinct ne modifie ni le protocole S24, ni les refus S25/S26.
L’essai réel utilise seulement la copie explicitement sélectionnée ; ses reçus, rapports et médias restent privés.
Seul son statut général peut être publié, sans nouvelle valeur, position, date d’observation ou figure réelle.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette étape ne cherche pas de nouveaux candidats et ne lance pas une fouille des archives.
La commande expérimentale reste hors `gar` ; le manuel DITA conserve sa portée.

### 6. Bilan du témoin fictif

**Parcours fictif complet.** La copie propre passe `87` tests.
Les seize phases du témoin et leur synthèse terminent avec le code `0`.
Deux revues internes des reçus sont terminées sans blocage signalé ; ce n’est pas une validation scientifique externe.

| Résultat observé sur le témoin fictif | Nombre |
|---|---:|
| Cellules calculées : `computed` | `400` |
| Portes zéro réussies | `16` |
| Décodages natifs de l’image fictive | `16` |
| Diagnostics complets | `400` |
| Appels de résidus | `10888` |
| Jacobiennes conservées | `1439` |

Un résidu est un écart entre données et modèle ; une Jacobienne décrit les changements locaux de ces écarts.
Le diagnostic garde les contrôles du calcul ; il ne confirme pas l’identité d’un objet.
Les produits S26 et S27 sont comparés sur les mêmes données fictives conservées.
Les `400` résultats, `400` diagnostics et `400` ensembles de relevés de l’adaptateur sont exactement identiques, avec `0` différence.
Cette comparaison vérifie ce témoin fixé ; elle ne prouve pas une identité générale pour toutes les images.
Le nouveau reçu change l’autorisation explicite, sans changer ici les résultats du calcul conservé.

Les quatre références initiales fictives étaient déjà acceptées, même pour le rôle `reference`.
Elles ne reproduisent pas les références réelles refusées.
Les [limites du bilan S26](ESSAYER-FONCTION-PETITS-PAS-T1.md) restent applicables : aucune précision instrumentale ou stationnarité n’est qualifiée.
La stationnarité signifie ici une pente locale du coût nulle ; un arrêt numérique ne la prouve pas.
Aucune covariance nouvelle, meilleure cellule ou nouvelle admission n’est déduite de ce témoin.

**Statut réel public : essai borné terminé.** Les anciens refus, décisions et seuils restent préservés.
Aucune qualification instrumentale ou nouvelle candidature n’est déduite de ce statut.
Les nouveaux reçus, rapports, nombres et médias réels restent privés ; ils ne sont pas ouverts pour rédiger ce guide.
Les anciens refus, seuils et résultats restent inchangés ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.

## 97. Examiner les deux côtés des coûts conservés

**But.** Comparer des coûts déjà enregistrés pour des déplacements opposés, sans ouvrir une image ou relancer un ajustement.
Ce guide accompagne `0.17.0-alpha.32`, équivalent de paquet `0.17.0a32`.
Le [plan S28](../ROADMAP.md#t1-s2d-28--examiner-lasymétrie-des-coûts-enregistrés) fixe les calculs avant l’analyse sélectionnée.
**État : analyse fictive bloquée avant les formules ; essai réel non lancé.** Aucun coût opposé nouveau n’est analysé.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre ce qui est comparé

Un modèle représente la lumière par un calcul ; son coût résume les écarts pondérés avec les données.
Les poids conservés donnent leur importance aux écarts.
Un décalage déplace le centre imposé du modèle ; ses autres paramètres ont déjà été ajustés dans S27.
S28 lit seulement ces résultats enregistrés, sans nouveau modèle ou ajustement.

`h=(dx,dy)` désigne un déplacement ; `-h=(-dx,-dy)` est son déplacement exactement opposé.
`dx` est horizontal ; `dy` est vertical ; un pixel est une case de l’image.
Les deux côtés doivent appartenir au même niveau, rôle et groupe, avec leur propre référence initiale `Qref`.
Un rôle distingue référence et témoin ; un groupe distingue leurs références conservées.
Les variations brutes sont `ΔQ(+h)=Q(+h)-Qref` et `ΔQ(-h)=Q(-h)-Qref`.
Le symbole `Δ` indique un changement ; ces valeurs viennent des rapports, sans correction nouvelle.
On ne soustrait jamais les coûts absolus de références différentes.

![Schéma conceptuel : demi-différence impaire, demi-somme paire, zéros séparés et quotients conditionnels, sans coût mesuré inventé](images/asymetrie-couts-t1.svg)

**Lire sans image.** Les deux variations opposées partagent leur propre référence.
Leur demi-différence donne `O`, qui change de signe quand on échange les côtés.
Leur demi-somme donne `E`, inchangée par cet échange.
Les zéros restent séparés, sans soustraction ou recentrage ; une division impossible reste inconnue.
Le schéma explique des formules, pas une image observée ou des valeurs de coût mesurées.

### 2. Lire les composantes impaire et paire

Les mots « impaire » et « paire » décrivent ici un changement de signe, pas des nombres d’objets.

| Nom | Formule | Lecture simple |
|---|---|---|
| Composante impaire | `O=(ΔQ(+h)-ΔQ(-h))/2` | Moitié de la différence entre les côtés |
| Composante paire | `E=(ΔQ(+h)+ΔQ(-h))/2` | Moitié de la somme des côtés |
| Longueur du déplacement | `r=sqrt(dx²+dy²)` | Distance au centre imposé, en pixels |
| Quotient directionnel | `D=O/r` | Composante impaire divisée par la longueur |
| Rapport d’asymétrie | `abs(O)/abs(E)`, si `E` est non nul | Taille impaire comparée à la taille paire |

`sqrt` signifie racine carrée ; `abs` indique une valeur absolue, une taille sans son signe.
Le quotient `D` n’est pas un gradient mesuré ; aucune pente n’est ajustée à plusieurs points.
Un gradient décrit les variations locales selon les directions ; ce quotient fini ne fournit pas cette qualification.
Une composante impaire peut motiver une hypothèse ; elle ne démontre pas une cause physique ou numérique.

La composante paire est comparée à la prévision Gauss–Newton conservée seulement si cette prévision est disponible et symétrique.
Cette prévision est une approximation mathématique du changement de coût, pas une nouvelle mesure indépendante.
Le rapport `E/GN` reste conditionnel ; un prérequis absent ou dénominateur nul garde sa raison d’inconnue.
Un rapport inconnu n’est jamais remplacé par zéro.
Aucun seuil d’asymétrie, domaine de localité ou meilleur déplacement n’est choisi après les résultats.

### 3. Garder les zéros et les répétitions séparés

Le côté appelé positif est fixé par `dx>0`, ou par `dx=0` et `dy>0`.
Ce choix range les paires ; il ne choisit pas une meilleure direction physique.
Les douze paires d’un problème couvrent ses vingt-quatre cellules non nulles.

| Objet conservé dans le contrat | Nombre |
|---|---:|
| Cellules source | `400` |
| Paires opposées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Paires par problème | `12` |
| Problèmes niveau/rôle/groupe | `16` |

Les coûts des zéros restent présents ; ils ne sont ni soustraits ni utilisés pour recentrer les variations.
Les positions répétées entre niveaux gardent leur filiation ; elles ne deviennent pas des observations indépendantes.
La filiation relie chaque résultat à ses sources, chemins et empreintes conservés.
La tolérance relative `1e-10` vérifie seulement la cohérence numérique des preuves.
Elle ne devient pas un seuil d’admission scientifique ou une précision instrumentale.
Sources, références, coûts, paramètres, statuts et anciens refus restent inchangés.

### 4. Analyser les rapports fictifs conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau pilote ne charge aucun ancien module ou paquet numérique.
Il n’ouvre aucun FITS, pixel ou modèle et ne calcule aucun gradient ou covariance.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est produite.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) doit déjà être conservé avec tous ses JSON cités.
Ces produits proviennent de `0.17.0-alpha.31` ; ils sont relus sans exécuter une ancienne commande à version figée.
Si l’atelier manque, suivre ce guide dans une copie distincte de cette version, avec son environnement propre.
Déplacer seulement la synthèse ne conserve pas sa filiation complète.
Le protocole et son reçu restent inchangés ; aucun nouveau mandat d’image n’est créé.
Le chemin d’image peut rester une métadonnée, sans que l’image soit ouverte.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau pilote et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, garder la raison et les produits partiels, sans retouche ou nouvelle analyse pour obtenir une réussite.

1. Fixer les trois entrées fictives et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-couts-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** La synthèse, le protocole, le reçu et tous les JSON cités restent accessibles dans la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Analyser les coûts opposés depuis les JSON vérifiés.

Avec cette version, la commande reproduit un refus de métadonnées avant les formules et la création du rapport.
Après ce refus, conserver le message ; ne pas relancer l’analyse ou modifier la source.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `analysis.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une analyse complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut survenir avant la création du dossier ; conserver son message.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-cost-asymmetry-analysis-1` ; les compteurs distinguent les cellules, paires et zéros.
Un code de réussite ne qualifie ni l’instrument, un minimum global ou l’identité d’un objet.

4. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les composantes, quotients, inconnues et zéros séparés restent décrits sans nouvelle mesure ou correction de coût.
Aucun nouveau SVG scientifique n’est produit ; le schéma de ce guide reste conceptuel.

### 5. Dépanner sans réinterpréter un refus

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une paire manque ou apparaît deux fois | Conserver le refus ; ne pas chercher un autre voisin |
| Une empreinte diffère | Conserver le refus ; ne pas substituer une autre preuve |
| Un type numérique de métadonnée est refusé | Garder l’arrêt ; ne pas convertir le journal ou retirer la garde |
| Une valeur est non finie | Garder le refus et sa raison, sans inventer zéro |
| `E` est nul | Garder le rapport d’asymétrie inconnu |
| La prévision manque ou n’est pas symétrique | Garder la raison ; ne pas calculer un rapport forcé |
| Une composante impaire semble importante | Garder les deux côtés ; ne pas déduire une cause ou meilleure direction |

**Petite vérification.** La composante paire reste inchangée quand les côtés sont échangés ; la composante impaire change de signe.
Un zéro conservé n’est pas une correction ; un quotient directionnel n’est pas un gradient mesuré.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

### 6. Bilan bloqué du 29 décembre 2026

**Analyse fictive bloquée.** Le parcours sélectionné s’arrête avec le code `2` avant tout calcul de paire, de `O` ou de `E`.
Le fichier `analysis.json` n’est pas créé ; aucun rapport d’analyse réussi n’est disponible.
Les `192` paires et `16` zéros du contrat restent attendus, sans analyse effectuée dans ce lot.
L’essai réel n’est pas lancé.

**Tests et limite de couverture.** La copie propre passe `26` tests.
Le prototype comportait `24` cas ; deux contrôles supplémentaires ont renforcé la petite prévision Gauss–Newton et la validation relative stricte.
Ces ajouts précèdent le gel ; ils ne couvrent pas le type numérique qui bloque le journal natif.
Les sources `40c199616792996d5b5dcd52b688cf6f0e99307b` sont publiées avant l’essai sélectionné.
Elles restent conservées avec l’erreur, sans correction après sélection ou nouvelle tentative.

**Cause observée sur les métadonnées fictives.** Les journaux natifs S27 contiennent des flottants, comme `0.0`, dans `linear_active_bounds`.
Un flottant est ici un type numérique différent de l’entier `0`, même lorsque leurs valeurs sont égales.
Le nouveau validateur exige des entiers ; les jeux de tests utilisaient seulement quatre zéros entiers.
Ils n’exerçaient donc pas la représentation native qui provoque ce refus.
Ce blocage de format ne fournit aucun résultat sur l’asymétrie des coûts ou le comportement physique du Seestar.

Aucun FITS, modèle, paquet numérique, nouvel ajustement ou quotient n’est utilisé dans cet essai interrompu.
Les archives, seuils, références, coûts et sources historiques restent inchangés.
Le code d’échec préserve la frontière ; il ne constitue pas une analyse partielle réussie.
Il ne faut ni convertir les anciens journaux, ni contourner la garde pour relancer la sélection.

**Suite à planifier.** Un nouveau fichier distinct pourra traiter ce contrat de métadonnées dans une étape future.
Cette correction exige son propre plan avant code, des tests du type natif et une nouvelle sélection explicitement autorisée.
Elle n’est pas réalisée ici ; aucune régression, nouvelle pente, covariance, direction ou candidature n’est produite.
Les trois associations plausibles du journal restent non confirmées ; aucun détail réel nouveau n’est publié.

## 98. Lire les indicateurs natifs sans changer les coûts

**But.** Accepter les représentations numériques natives prévues, puis examiner les coûts conservés sans convertir les anciens journaux.
Ce guide accompagne `0.17.0-alpha.33`, équivalent de paquet `0.17.0a33`.
Le [plan S29](../ROADMAP.md#t1-s2d-29--compatibilité-des-indicateurs-numériques-natifs) fixe ce contrat distinct avant code.
**État : analyses JSON fictive et réelle terminées.** Les nouveaux détails réels restent privés ; aucune qualification instrumentale n’est déduite.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Comprendre le changement de représentation

Le [bilan S28](ASYMETRIE-COUTS-T1.md) reste bloqué et conservé, avec son lecteur, ses tests, son erreur et son arrêt.
Son validateur exigeait des entiers là où les journaux natifs fictifs contenaient aussi des flottants.
Un entier comme `0` et un flottant comme `0.0` ont la même valeur, avec des types numériques différents.
Le nouveau lecteur `inspect_cost_asymmetry_v2.py` accepte les deux représentations prévues, sans réécrire ces journaux.
Il ne relance pas l’ancien lecteur bloqué et ne modifie aucune garde historique.

Un indicateur de borne est une valeur conservée décrivant l’état des limites du calcul précédent.
Le nouveau contrat concerne seulement sa représentation numérique, pas les bornes physiques ou les résultats.
Il garde les longueurs historiques des listes d’indicateurs.
Il n’autorise aucune valeur proche, conversion, arrondi ou correction d’un ancien relevé.

![Schéma conceptuel : entiers et flottants exacts admis, autres types refusés, journaux préservés et formules inchangées](images/asymetrie-native-t1.svg)

**Lire sans image.** Les entiers et flottants finis exactement égaux aux valeurs prévues sont acceptés.
Zéro entier et zéro flottant ont la même valeur, sans imposer de conversion.
Les booléens, textes, valeurs non finies ou seulement proches sont refusés.
Aucun indicateur ou journal n’est converti, arrondi ou réécrit ; les formules et les zéros séparés restent conservés.
Le dessin représente le contrat, pas des résultats calculés ou une capture d’application.

### 2. Lire le domaine numérique exact

Un domaine est l’ensemble des entrées admises par une fonction.
Une valeur finie n’est ni une infinité ni une valeur indéfinie.
Un booléen représente vrai ou faux ; il reste distinct d’un indicateur numérique.

| Représentation de l’indicateur | Décision du nouveau contrat |
|---|---|
| Entiers `-1`, `0`, `1` | Admis exactement |
| Flottants `-1.0`, `0.0`, `1.0` | Admis exactement, sans conversion |
| Booléens `true` ou `false` | Refusés dans les listes d’indicateurs |
| Textes comme `"0"` | Refusés |
| Valeurs non finies comme `NaN` ou une infinité | Refusées |
| Valeur seulement proche d’une valeur admise | Refusée, sans arrondi |

Ce tableau ne change pas les booléens légitimes du reçu d’autorisation ; il concerne les indicateurs de bornes seulement.
Une égalité de valeur ne suffit pas pour admettre un texte ou un booléen.
Les trois valeurs autorisées restent identiques ; aucune tolérance n’élargit leur domaine.
La correction appartient au nouveau lecteur, pas aux fichiers historiques.

### 3. Garder les mêmes paires et les mêmes formules

Un coût résume les écarts pondérés entre modèle et données ; les poids conservés donnent leur importance aux écarts.
Un décalage déplace le centre imposé au modèle ; ses autres paramètres sont déjà ajustés dans S27.
`h=(dx,dy)` est un déplacement ; `-h` est son opposé exact.
`dx` est horizontal ; `dy` est vertical ; un pixel est une case de l’image.
Les deux côtés partagent le même niveau, rôle, groupe et leur propre référence `Qref`.
Le rôle distingue référence et témoin ; le groupe distingue leurs références conservées.
Les variations brutes restent `ΔQ(+h)=Q(+h)-Qref` et `ΔQ(-h)=Q(-h)-Qref`.
Les coûts absolus de références différentes ne sont jamais soustraits.

| Composante | Formule conservée | Sens simple |
|---|---|---|
| Impaire | `O=(ΔQ(+h)-ΔQ(-h))/2` | Demi-différence, change de signe quand les côtés sont échangés |
| Paire | `E=(ΔQ(+h)+ΔQ(-h))/2` | Demi-somme, inchangée quand les côtés sont échangés |
| Quotient directionnel | `D=O/r`, avec `r=sqrt(dx²+dy²)` | Composante impaire divisée par la longueur du déplacement |

`sqrt` signifie racine carrée ; « impaire » et « paire » décrivent un changement de signe, pas un nombre d’objets.
Le quotient directionnel n’est pas un gradient mesuré ; aucune pente n’est ajustée.
Un gradient décrit les variations locales selon les directions ; ce quotient fini ne fournit pas cette qualification.
Les rapports `abs(O)/abs(E)` et `E/GN` restent conditionnels ; `abs` indique une taille sans son signe.
`GN` désigne la prévision Gauss–Newton conservée, une approximation mathématique et non une nouvelle mesure indépendante.
Une division impossible ou un prérequis manquant reste inconnu avec sa raison, jamais remplacé par zéro.

Les `192` paires attendues couvrent les `384` cellules non nulles ; les `16` zéros restent séparés.
Ces objets proviennent des `400` cellules S27 ; aucun nouvel ajustement n’est demandé.
Les zéros ne sont ni soustraits ni utilisés pour recentrer les variations.
Les répétitions gardent leur filiation et ne deviennent pas des observations indépendantes.
La filiation relie les résultats à leurs sources, chemins et empreintes conservés.
La cohérence numérique relative `1e-10` ne devient pas une admission scientifique ou une précision instrumentale.
L’identité AST des formules et de l’association des paires est vérifiée séparément.
Une AST est une structure représentant les instructions du programme.
Aucun seuil, meilleur déplacement, covariance, domaine de localité ou cause physique n’est choisi ou démontré.

### 4. Analyser les mêmes JSON fictifs avec le nouveau lecteur

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur ne charge aucun ancien module, paquet numérique ou modèle.
Il n’ouvre aucun FITS ou pixel et ne calcule aucun nouveau gradient, ajustement ou covariance.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est produite.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) doit déjà exister avec tous ses JSON cités.
Ces produits viennent de `0.17.0-alpha.31` ; ils sont relus sans exécuter une ancienne commande à version figée.
Si l’atelier manque, le produire dans une copie distincte de cette version, selon son guide et avec son environnement propre.
Conserver synthèse, protocole, reçu, chemins relatifs et empreintes ; déplacer seulement la synthèse ne suffit pas.
Ne pas convertir les journaux pour satisfaire l’ancien lecteur S28.
Le chemin d’image peut rester une métadonnée ; il n’est pas inspecté ou ouvert par ce lecteur.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau lecteur et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, distincte de S28, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison et les produits partiels, sans retouche ou nouvelle tentative pour obtenir une réussite.

1. Fixer les trois entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-native-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Les mêmes JSON S27 et leur filiation complète restent accessibles ; aucun ancien résultat n’est modifié.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Analyser les coûts opposés avec le lecteur distinct.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry_v2.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `analysis.json` et `report.md` bilingue si l’analyse termine.
Le code `0` indique une analyse complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans lancer l’ancien lecteur.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-cost-asymmetry-v2-analysis-1` ; les compteurs distinguent cellules, paires et zéros.
Une réussite du lecteur ne qualifie pas l’instrument, un minimum global ou l’identité d’un objet.

4. Lire le rapport bilingue et ses inconnues.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les formules, quotients conditionnels, zéros séparés et raisons d’inconnue sont conservés sans réécriture des entrées.
Le schéma de ce guide reste conceptuel ; aucun nouveau média réel n’est publié.

### 5. Dépanner sans élargir le contrat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un indicateur est seulement proche d’une valeur admise | Garder le refus ; ne pas arrondir |
| Un texte ou booléen apparaît dans un masque | Garder le refus ; ne pas convertir |
| La taille d’une liste est différente | Conserver l’erreur ; ne pas reconstruire le masque |
| Une paire manque ou une empreinte diffère | Garder le refus ; ne pas substituer une autre preuve |
| Un quotient reste inconnu | Conserver sa raison ; ne pas inventer zéro |
| Une composante impaire semble importante | Garder les deux côtés ; ne pas déduire une cause ou meilleure direction |

**Petite vérification.** Accepter `0` et `0.0` ne demande pas de transformer l’un dans l’autre.
Le lecteur S28 et son échec restent conservés ; seul le nouveau lecteur applique ce contrat distinct.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

### 6. Bilan du 29 décembre 2026

**Analyse fictive complète.** La copie propre passe `52` tests.
La couverture comprenait d’abord `51` cas ; un contrôle des catégories mixtes porte le total à `52` avant le gel.
Les représentations natives sont acceptées sans conversion, arrondi ou réécriture des journaux.
Deux revues internes fictives sont terminées sans blocage signalé ; ce n’est pas une validation scientifique externe.
Les sources `ac7b97e6cec098557c0dd3684264ef439e39029e` sont publiées avant les analyses sélectionnées et restent gelées pendant celles-ci.

| Résultat observé sur les JSON fictifs | Nombre ou état |
|---|---:|
| Code de sortie de l’analyse | `0` |
| Paires opposées analysées | `192` |
| Zéros gardés séparément | `16` |
| Nouveaux ajustements | `0` |
| Nouveaux décodages de pixels | `0` |
| Empreintes liées contrôlées et inchangées | `143` |

L’identité AST confirme les mêmes formules et la même association des paires que S28.
Les variations restent brutes, avec leur propre référence ; les zéros ne sont ni soustraits ni recentrés.
Les quotients restent conditionnels et les raisons d’inconnue sont conservées.
Cette réussite concerne la lecture du contrat natif et l’arithmétique prévue, sans nouveau modèle ou gradient mesuré.
Elle ne démontre ni cause physique, minimum global, covariance correcte ou précision instrumentale.
L’ancien lecteur S28, son erreur et son arrêt restent conservés, sans nouvelle tentative historique.

**Statut réel public : analyse des JSON terminée.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Les anciennes décisions, références et seuils restent inchangés ; aucune mesure n’est réadmise ou qualifiée par ce statut.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.

## 99. Suivre les directions nominales et les paramètres conservés

**But.** Comparer les paramètres déjà enregistrés aux quatre niveaux, sans recalculer un modèle ou choisir une meilleure direction.
Ce guide accompagne `0.17.0-alpha.34`, équivalent de paquet `0.17.0a34`.
Le [plan S30](../ROADMAP.md#t1-s2d-30--suivre-les-directions-et-les-paramètres-conservés) fixe le contrat avant code.
**État : suivis JSON fictifs et réels terminés.** Les nouveaux détails réels restent privés ; aucune qualification instrumentale n’est déduite.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Distinguer suivi nominal et trajectoire céleste

Un modèle représente la lumière par un calcul ; ses paramètres décrivent sa forme et le fond de l’image.
S30 lit seulement les paramètres déjà enregistrés dans S27 et les comparaisons S29.
Ces suivis ne sont pas des trajectoires d’objets célestes et ne créent pas de nouveaux candidats.

`h=(dx,dy)` est un déplacement du centre imposé ; `dx` est horizontal et `dy` vertical.
Un pixel est une case de l’image ; aucun pixel n’est lu ici.
Le facteur S24, appelé `alpha`, réduit les déplacements à chacun des quatre niveaux.
L’identifiant nominal est `n=h/alpha`, calculé avec le côté positif conservé et le facteur exact.
« Nominal » désigne ici une étiquette du déplacement de départ, pas une direction de longueur un.
Diviser par le facteur ne normalise pas la longueur du vecteur.

![Schéma conceptuel : identifiants colinéaires distincts, quatre niveaux, paramètres conservés, différences signées et occurrences répétées](images/suivre-directions-t1.svg)

**Lire sans image.** Les identifiants nominaux `(0.5,0.5)` et `(0.25,0.25)` ont la même orientation mais restent distincts.
Chaque suivi garde ses quatre niveaux, ses deux côtés et les paramètres enregistrés.
Les différences sont signées, sans nouveau score ou seuil.
Les occurrences répétées restent présentes et sont comparées sans rejet.
Le dessin représente le contrat, pas une trajectoire céleste, une capture d’application ou des paramètres mesurés inventés.

### 2. Garder les identifiants et les occurrences

Deux vecteurs sont colinéaires lorsqu’ils suivent la même ligne ; leurs longueurs peuvent être différentes.
Le lecteur ne fusionne donc pas les identifiants colinéaires.
Ils peuvent atteindre un même déplacement à des niveaux différents ; leurs occurrences restent conservées.
Une répétition ne devient pas une observation indépendante.

| Élément du contrat | Nombre ou ordre |
|---|---|
| Niveaux | `1 / 2 / 3 / 4` |
| Facteurs correspondants | `1/2 / 1/4 / 1/8 / 1/16` |
| Directions nominales positives par rôle/groupe | `12` |
| Suivis rôle/groupe/identifiant nominal | `48` |
| Niveaux par suivi | `4` |
| Paires conservées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Occurrences de positions, zéros compris | `400` |
| Clés distinctes rôle/groupe/déplacement | `292` |
| Occurrences répétées conservées | `108` |

Un rôle distingue référence et témoin ; un groupe distingue leurs références conservées.
Le côté positif reste fixé par `dx>0`, ou par `dx=0` et `dy>0`.
Ce choix range les paires ; il ne choisit pas une meilleure direction physique.
Chaque côté est associé à son opposé exact au même niveau, rôle et groupe.
Les coûts des zéros restent bruts, sans soustraction, correction ou recentrage.

### 3. Lire les paramètres sans les transformer en mesures nouvelles

| Paramètres conservés | Lecture simple et limite |
|---|---|
| `sigma_x`, `sigma_y` | Paramètres de largeur du profil selon ses axes |
| `rho` | Paramètre décrivant une liaison entre les axes de la forme |
| Premier coefficient | Multiplie le profil PRF, sans flux ou magnitude calibré |
| Trois autres coefficients | Correction constante et deux pentes du fond |
| Indicateurs de contraintes | État des limites conservé, sans nouvelle borne |
| Arrêt, optimalité et compteurs | Diagnostics du calcul précédent, sans nouvelle qualification |

Une PRF décrit le profil de lumière du modèle ; elle n’est pas recalculée ici.
Les trois termes du fond multiplient `1`, `x-xguide` et `y-yguide` ; la médiane historique est ajoutée séparément.
Le guide est la position de référence du calcul ; il reste conservé.
L’amplitude du profil et les termes du fond restent des paramètres du modèle, sans photométrie calibrée.
La photométrie calibrée relie des valeurs à une mesure de luminosité vérifiée ; cette analyse ne la fournit pas.
Une magnitude est une mesure astronomique de luminosité ; aucune magnitude nouvelle n’est calculée.

Les valeurs finales et les valeurs initiales propres sont toutes conservées.
Une différence signée garde l’ordre de soustraction ; son signe ne classe pas une cause.
Les comparaisons portent sur les côtés opposés, leur référence propre et les niveaux d’un même suivi.

| Comparaison enregistrée | Ordre de soustraction |
|---|---|
| `differences_plus_minus` | Côté positif moins côté négatif |
| `differences_from_baseline` | Chaque côté moins sa référence propre |
| `differences_previous_level` | Niveau courant moins précédent, même côté et même suivi |

Au premier niveau, aucune comparaison précédente n’existe ; l’absence garde sa raison et ne devient pas zéro.
Les différences ne deviennent ni un score de saut, ni un seuil ou une classification de changement de branche.
Une comparaison peut orienter une hypothèse ; elle ne démontre pas une cause physique ou numérique.

Le lecteur reprend les composantes `O`, `E`, le quotient directionnel `D` et les rapports conditionnels [décrits dans S29](ASYMETRIE-NATIVE-T1.md).
`O` est la demi-différence des variations opposées ; `E` est leur demi-somme.
`D` divise `O` par la longueur du déplacement ; ce n’est pas un gradient mesuré.
Aucune pente, covariance ou meilleure direction n’est ajustée.
Une covariance décrit des variations liées entre paramètres ; aucune covariance nouvelle n’est calculée.
Les champs absents et divisions impossibles gardent leur raison, sans zéro inventé ou remplacement d’une donnée.

Pour les positions répétées, les valeurs enregistrées sont comparées exactement dans leur propre problème.
Une différence entre occurrences reste un constat, pas un motif de rejet.
Les seuils, références, sources, erreurs et anciens refus restent inchangés.

### 4. Analyser les rapports fictifs déjà conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur n’exécute aucun ancien module, paquet numérique ou modèle.
Il n’inspecte aucun FITS ou chemin d’image et ne calcule aucun ajustement ou gradient nouveau.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) et l’[analyse S29](ASYMETRIE-NATIVE-T1.md) doivent déjà exister.
Conserver leurs JSON, protocoles, reçus, chemins relatifs et empreintes ; déplacer un seul rapport ne suffit pas.
La filiation relie les résultats à toutes leurs sources conservées.
Ces produits viennent des versions `0.17.0-alpha.31` et `0.17.0-alpha.33`.
Ils sont relus sans exécuter une ancienne commande à version figée.
Si un atelier manque, suivre son guide dans une copie distincte de sa version, avec son environnement propre.
Ne pas relancer le lecteur S28 bloqué ou convertir un ancien journal.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau lecteur et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison et les produits partiels, sans retouche ou nouvelle tentative pour obtenir une réussite.

1. Fixer les quatre entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/suivre-directions-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Synthèse, protocole, reçu, analyse S29 et tous les JSON cités restent accessibles sans modifier les anciens résultats.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Suivre les paramètres enregistrés avec le nouveau lecteur.

```powershell
& .\.venv\Scripts\python.exe examples/trace_recorded_directions.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `tracks.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans chercher une autre sélection.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'tracks.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-recorded-direction-traces-1` ; les compteurs distinguent suivis, niveaux, paires et zéros.
Une sortie complète ne qualifie ni l’instrument, la photométrie ou l’identité d’un objet.

4. Lire le rapport bilingue et ses inconnues.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les paramètres, différences signées, diagnostics et répétitions restent décrits sans nouveau score, cause ou décision.
Le schéma du guide reste conceptuel ; aucun média réel nouveau n’est publié.

### 5. Dépanner sans choisir un résultat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Deux identifiants sont colinéaires | Garder les deux suivis ; ne pas les fusionner |
| Un champ est absent | Garder sa raison ; ne pas remplacer par zéro |
| Une empreinte diffère | Conserver le refus ; ne pas substituer une autre preuve |
| Deux occurrences répétées diffèrent | Conserver les valeurs et le constat, sans rejet ou classement causal |
| Une différence semble grande | Garder tous les côtés ; ne pas fixer un seuil après lecture |
| Un coefficient semble lumineux | Garder le paramètre du modèle ; ne pas annoncer une magnitude calibrée |

**Petite vérification.** Un identifiant nominal n’est ni une direction unitaire ni une trajectoire céleste.
Une différence conservée n’est pas un score ou une cause démontrée.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

### 6. Bilan du 29 décembre 2026

**Suivis fictifs complets.** La copie propre passe `69` tests.
Les contrôles de tests concernant l’inspection des chemins sont renforcés avant le gel.
Les sources `fe944f7ff401dd64a6133292c3120df7933ed700` sont publiées avant les analyses sélectionnées et restent gelées pendant celles-ci.
L’analyse fictive termine avec le code `0` ; deux revues internes fictives sont terminées sans blocage signalé.
Ces revues ne constituent pas une validation scientifique externe.

| Résultat observé sur les JSON fictifs | Nombre |
|---|---:|
| Suivis nominaux conservés | `48` |
| Niveaux par suivi | `4` |
| Paires comparées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Clés distinctes rôle/groupe/déplacement | `292` |
| Occurrences conservées, zéros compris | `400` |
| Occurrences répétées | `108` |
| Différences entre champs fictifs répétés comparés | `0` |
| Empreintes liées contrôlées et inchangées | `145` |

Ces résultats décrivent les champs effectivement comparés sur ce jeu fictif, pas une identité générale pour toutes les données.
Les identifiants colinéaires restent distincts ; aucune occurrence répétée ne devient une observation indépendante.
Les formes, coefficients, contraintes et diagnostics sont relus depuis les rapports, sans nouveau modèle ou ajustement.
Les différences signées restent descriptives, sans score de saut, changement de branche classé ou cause démontrée.
Les coefficients ne deviennent pas une photométrie calibrée ; aucun gradient ou covariance nouvelle n’est calculé.
Les zéros restent bruts et séparés ; aucun seuil, meilleur déplacement ou nouvelle admission n’est choisi.
Les sources, erreurs, résultats et anciens refus S27/S28/S29 restent conservés.

**Statut réel public : suivis des JSON terminés.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Aucune précision instrumentale, trajectoire céleste ou identité d’objet n’est qualifiée par ce statut.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.

## 100. Auditer les preuves des conditions d’incertitude

**But.** Relier les conditions déclarées à leurs preuves JSON conservées, sans recalculer une incertitude ou certifier une covariance.
Ce guide accompagne `0.17.0-alpha.35`, équivalent de paquet `0.17.0a35`.
Le [plan S31](../ROADMAP.md#t1-s2d-31--auditer-les-preuves-des-conditions-dincertitude) fixe le contrat avant code.
**État : audits JSON fictif et réel terminés.** Les nouveaux détails réels restent privés ; aucune covariance n’est certifiée.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

### 1. Distinguer une déclaration d’une preuve

Une incertitude décrit une marge de doute associée à une mesure ; cet audit n’en produit aucune nouvelle.
Une covariance est un tableau de variations liées entre paramètres ; sa présence ne suffit pas à établir sa validité.
Un modèle représente la lumière par un calcul ; ses paramètres et diagnostics sont déjà conservés dans les rapports.
S31 lit ces JSON, sans ouvrir une image ou relancer le modèle.

Une déclaration historique, comme `met`, `not_met`, `unknown` ou `success=true`, décrit ce qu’un ancien rapport a enregistré.
Elle reste séparée des preuves effectivement disponibles aujourd’hui.
Chaque valeur citée doit garder son fichier JSON, son empreinte SHA-256 et un pointeur de champ.
Une empreinte identifie les octets du fichier ; le pointeur indique où retrouver la valeur dans ce document.
La raison explique le constat ; la portée indique ce qu’il permet réellement d’affirmer.
Une valeur brute cite un champ JSON ; une valeur dérivée cite aussi sa formule et les sources utilisées.
Une distance calculée ou une comparaison numérique n’est donc pas présentée comme un ancien champ brut.

![Schéma conceptuel : source et pointeur, états de preuve, bornes converties explicitement, diagnostics conservés et covariance non certifiée](images/auditer-incertitudes-t1.svg)

**Lire sans image.** Une valeur reste liée à son fichier, son empreinte et son champ.
Les états gardent une raison et une portée, avec les déclarations historiques séparées.
Les distances aux bornes sont décrites dans leurs coordonnées ; les diagnostics d’arrêt sont lus, sans gradient nouveau.
Les matrices anciennes restent conservées, sans inversion ou réestimation.
Le dessin représente un contrat de preuve, pas une certification ou une capture d’application.

### 2. Lire les états sans certifier une covariance

| État de preuve | Lecture accompagnée |
|---|---|
| `documented` — documenté | Une valeur ou un constat peut être relié à sa source, avec sa portée |
| `not_established` — non établi | La condition n’est pas établie par les preuves disponibles |
| `unknown` — inconnu | Une information, un critère ou une justification nécessaire manque |

Lire chaque état avec sa valeur, sa raison et ses sources ; son nom seul ne suffit pas.
Une valeur peut être documentée sans que sa validité scientifique soit établie.
Un constat défavorable peut aussi être documenté ; cela ne transforme pas sa condition en réussite.
Le drapeau historique `met` ne devient pas une preuve nouvelle de stationnarité ou de précision.
La stationnarité signifie ici une pente locale du coût nulle ; aucun gradient n’est recalculé pour la vérifier.
Un gradient décrit les variations locales selon les directions.
Le champ `covariance_validated` reste faux ; aucun état de cet audit ne certifie une covariance.
Ces états ne déclarent une covariance ni mathématiquement valide ni mathématiquement invalide.

Les champs absents gardent leur raison ; ils ne sont pas remplacés par zéro ou une hypothèse favorable.
Si un critère de conditionnement ou sa justification manque, ne pas inventer un seuil pour conclure.
Le conditionnement décrit la sensibilité d’un calcul à de petites variations.
Une matrice est un tableau de nombres ; recopier un ancien tableau ne le vérifie pas à nouveau.
Le rang et le nombre de paramètres restent ceux du rapport ; leur égalité n’est pas une nouvelle estimation de rang.
Le rang décrit combien de directions indépendantes un calcul de matrice distingue.
Les matrices, échelles et déclarations anciennes sont conservées, sans décomposition, inversion ou nouvelle covariance.

### 3. Lire les distances aux bornes dans les bonnes coordonnées

Une borne est une limite imposée au calcul ; aucune nouvelle borne n’est choisie ici.
Les bornes et tolérances viennent de `adapter_records[0].original_options`.
Les paramètres originaux et finaux restent conservés, avec leurs masques natifs.
Les masques originaux à `5` paramètres restent bruts ; ils ne sont pas remappés sur les `3` paramètres auxiliaires à centre fixe.
Un masque actif indique ce que le calcul a déclaré sur une limite ; il ne remplace pas une distance.
Un indicateur sans borne active ne démontre pas que le paramètre est loin des bornes.

Pour une coordonnée `t`, une borne basse `L` et une borne haute `U`, les distances signées sont `t-L` et `U-t`.
Le signe situe la valeur par rapport à la limite ; aucun seuil de proximité n’est ajouté.
Une distance numérique et la validité d’une interprétation intérieure régulière restent des questions distinctes.
Cette interprétation demande ses propres justifications ; l’audit ne la certifie pas.

| Coordonnée conservée | Conversion explicitée | Limite de lecture |
|---|---|---|
| Largeur en coordonnée logarithmique | `sigma=exp(log_sigma)` | Les bornes logarithmiques sont aussi converties avec `exp` |
| Paramètre de forme `rho` | Coordonnée propre conservée | Aucune conversion exponentielle de `rho` |

Une largeur décrit la forme du profil de lumière ; `rho` décrit une liaison entre ses axes.
`log` désigne ici le logarithme naturel ; `exp` est son opération inverse.
Convertir les bornes des largeurs rend explicite le passage de la coordonnée d’optimisation à la largeur du modèle.
Les coordonnées natives restent présentes ; les distances converties ne remplacent pas les anciennes valeurs.
Les largeurs originales et finales viennent des formes enregistrées ; seules leurs bornes utilisent ici la conversion exponentielle.
Pour des bornes logarithmiques `L` et `U`, les distances converties sont `sigma-exp(L)` et `exp(U)-sigma`.
Les largeurs restent en pixels du modèle ; `rho` reste sans unité.
Ces largeurs ne deviennent pas une taille astronomique ou une précision calibrée.
Les distances sont données pour les paramètres originaux et finaux, sans nouveau test d’admission.

### 4. Lire les arrêts sans recalculer un gradient

L’optimalité est un indicateur local conservé du calcul précédent ; `gtol` est sa tolérance d’arrêt enregistrée.
L’audit compare ces deux valeurs stockées, sans produire un gradient nouveau.
Cette comparaison du réajustement à centre fixe concerne les paramètres auxiliaires, qui décrivent ici la forme et le fond.
Elle ne prouve ni le gradient du centre, ni la stationnarité de l’ajustement initial.
Ne pas attribuer aux références initiales une tolérance ou une optimalité prise dans un réajustement ultérieur.
Un arrêt `ftol` concerne le changement du coût, pas une preuve indépendante de pente nulle.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
`success=true` garde sa portée historique ; il ne qualifie pas une incertitude instrumentale.
Si la tolérance ou l’indicateur manque, garder cette absence avec sa raison.

La couverture attendue conserve `400` cellules, dont `384` cellules signées et `16` zéros séparés.
Elle reste liée aux `4` références et aux `48` suivis de `4` niveaux, sans choisir un cas favorable.
Les zéros restent bruts ; aucun coût n’est corrigé, soustrait ou recentré.
Leur ordre suit S30 ; pour comparer avec S27, utiliser les identifiants et valeurs, pas seulement les positions dans la liste.
Une table logicielle complète ne démontre ni cause, minimum global, précision instrumentale ou nouvelle admission.

### 5. Auditer les rapports fictifs déjà conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur n’exécute aucun ancien module, paquet numérique ou modèle.
Il n’inspecte aucun FITS ou chemin d’image ; aucun pixel, ajustement, gradient ou matrice n’est recalculé.

Le [parcours S27](ESSAI-SEESTAR-PETITS-PAS-T1.md), l’[analyse S29](ASYMETRIE-NATIVE-T1.md) et les [suivis S30](SUIVRE-DIRECTIONS-T1.md) fictifs doivent déjà exister.
Conserver leurs JSON, protocoles, reçus, chemins relatifs et empreintes ; déplacer un seul rapport ne suffit pas.
La filiation relie chaque résultat à toutes ses sources conservées.
Ces produits viennent des versions `0.17.0-alpha.31`, `0.17.0-alpha.33` et `0.17.0-alpha.34`.
Ils sont relus sans exécuter une ancienne commande à version figée.
Si un atelier manque, suivre son guide dans une copie distincte de sa version, avec son environnement propre.
Ne pas relancer le lecteur S28 bloqué ou convertir un ancien journal.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau lecteur et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison et les produits partiels, sans retouche ou nouvelle tentative pour obtenir une réussite.

1. Fixer les cinq entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$suivisS30 = Join-Path $baseAtelier 'local/suivre-directions-t1/tracks.json'
$sortie = Join-Path $baseAtelier 'local/auditer-incertitudes-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteSuivis = (Get-FileHash $suivisS30 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Synthèse, protocole, reçu, asymétrie, suivis et tous les JSON cités restent accessibles sans modifier les anciens résultats.

2. Auditer les preuves conservées avec le nouveau lecteur.

```powershell
& .\.venv\Scripts\python.exe examples/audit_uncertainty_evidence.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --tracks $suivisS30 --expected-tracks-sha $empreinteSuivis --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `audit.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans chercher une autre sélection.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'audit.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-uncertainty-evidence-audit-1` ; aucune covariance n’est validée par ce schéma.
Les quatre références, toutes les cellules et tous les suivis restent présents, sans sélectionner un extrême favorable.

4. Lire le rapport bilingue et les raisons des états.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat conserve ses sources et sa portée ; déclarations historiques et preuves restent distinctes.
Le schéma du guide reste conceptuel ; aucun média réel nouveau n’est publié.

### 6. Dépanner sans inventer une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une source ou son empreinte diffère | Garder le refus ; ne pas substituer une autre preuve |
| Un critère manque | Garder l’inconnue ou la condition non établie avec sa raison |
| Le drapeau historique indique `met` | Lire séparément les preuves et leur portée |
| Aucune borne n’est déclarée active | Lire aussi les distances ; ne pas conclure une marge suffisante |
| Un arrêt indique `success` ou `ftol` | Conserver le constat ; ne pas annoncer une pente nulle |
| Une ancienne matrice existe | Garder sa provenance ; ne pas la déclarer certifiée |

**Petite vérification.** Une valeur documentée n’est pas automatiquement une condition scientifique établie.
Une borne inactive et une distance à la borne ne sont pas la même information.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cet audit ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

### 7. Bilan fictif du 29 décembre 2026

**Audit fictif complet.** La copie propre passe `90` tests.
La passe préliminaire comptait `88` réussites et une erreur de jeu de test.
Ce jeu est corrigé et un contrôle des très petites valeurs est ajouté avant le gel.
Les sources `89e0eb358f632c9d188a165bed804f18c41b9ac4` sont publiées avant les audits sélectionnés et restent gelées pendant ceux-ci.
L’audit fictif termine avec le code `0` ; deux revues internes fictives sont terminées sans blocage signalé.
Ces revues ne constituent pas une validation scientifique externe.

| Résultat observé sur les JSON fictifs | Nombre |
|---|---:|
| Références auditées | `4` |
| Cellules auditées, zéros compris | `400` |
| Entrées d’index des suivis conservés | `48` |
| Zéros gardés séparément | `16` |
| Empreintes liées contrôlées et inchangées | `147` |

Les valeurs brutes sont reliées aux champs cités ; les valeurs dérivées gardent leurs formules, sources et portées.
Les zéros sont conservés avec leurs identifiants et valeurs ; leur ordre suit S30.
Les déclarations historiques restent séparées des preuves ; le champ `covariance_validated` reste faux.
Un audit complet n’établit pas la stationnarité, une covariance correcte ou une précision instrumentale.
Les matrices, échelles et rangs historiques restent conservés sans nouvelle décomposition, inversion ou estimation.
Aucun nouveau modèle, ajustement, gradient ou seuil de proximité n’est produit.
Les anciens résultats, sources, erreurs, références et décisions restent inchangés.

**Statut réel public : audit des JSON terminé.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.


## 101. Retrouver le calcul original et ses règles

[English version](en/RETROUVER-CALCUL-ORIGINAL-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.36`, équivalent de paquet `0.17.0a36`.
Le [plan S32](../ROADMAP.md#t1-s2d-32--retrouver-les-rapports-originaux-et-les-règles-historiques) fixe le périmètre avant code.
**État : lecture fictive bloquée avant le rapport de récupération.** La lecture réelle n’a pas été lancée.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer trois sortes de preuve

Un rapport est un document conservé par le programme après son calcul.
Une source est le texte qui décrit le programme ; la lire ne signifie pas l’exécuter.
Un carnet peut noter un résultat ; un plan peut décrire une règle.
Le plan ne prouve pas, à lui seul, quel réglage a servi.

| Catégorie | Ce que le lecteur peut affirmer |
|---|---|
| `execution_recorded` | Une valeur est enregistrée dans le cas original identifié |
| `historical_code_rule` | Une règle ou une valeur par défaut figure dans une source historique identifiée |
| `not_found_in_scope` | L’information n’est pas retrouvée dans les documents effectivement examinés |

Une valeur par défaut est le réglage prévu si aucun autre argument n’est fourni.
Elle ne prouve pas quel argument a réellement servi pendant le calcul.
Une information non retrouvée n’est pas déclarée absente de toutes les archives.
Chaque constat garde sa raison et sa portée, donc la limite de ce qu’il permet d’affirmer.

![Schéma conceptuel : filiation explicite, résultat enregistré, règle historique et information non retrouvée dans le périmètre](images/retrouver-calcul-original-t1.svg)

**Lire sans image.** Le lecteur suit seulement les liens déclarés entre documents.
Une preuve enregistrée cite son JSON et son champ ; une règle cite une source identifiée et ses lignes.
Un constat manquant garde son périmètre, sans devenir une hypothèse favorable.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Suivre la filiation sans choisir une mesure voisine

La filiation relie un résultat à ses documents parents.
Un chemin indique le fichier ; une empreinte SHA-256 identifie ses octets.
Un pointeur JSON indique où retrouver un champ dans ce document.
Les lignes de source indiquent où lire la règle dans le texte Python.

Le protocole S24 conserve un lien `source_manifest.history`, avec chemin et empreinte.
La recherche suit ce rapport parent et les autres liens JSON explicitement déclarés.
Les identifiants d’époque, d’étiquette, de groupe et du cas `primary` permettent de retrouver les références.
Le lecteur ne choisit jamais une mesure parce que ses nombres paraissent proches.
Si plusieurs cas correspondent, il refuse l’ambiguïté plutôt que choisir un résultat favorable.

Les valeurs extraites sont comparées à leur propre enregistrement original.
Le statut, le message d’arrêt, les paramètres et les compteurs restent ceux du document.
Les tolérances, bornes ou indicateurs manquants ne sont pas inventés.
Un diagnostic ultérieur à centre fixé ne remplace pas le diagnostic original complet.

## 3. Lire la règle historique sans lancer le moteur

Un instantané est une copie exacte d’une version de fichier.
L’index liste les instantanés autorisés, leur chemin d’origine et leur empreinte.
Le préparateur utilise seulement les chemins Python et empreintes déclarés dans la filiation.
Il peut consulter les objets Git locaux pour retrouver les octets exacts.
Git conserve ici les versions du projet ; cette préparation ne télécharge aucune source.
La recherche Git examine au plus `512` versions locales par chemin déclaré.
Le journal précise ce qui a été examiné ; les liens hors périmètre sont consignés sans inspection de leur emplacement.
Une source actuelle différente ne remplace pas silencieusement la version recherchée.
Une version non retrouvée reste signalée avec sa raison.

Le lecteur d’analyse lit les instantanés comme du texte et comme une structure de syntaxe, appelée AST.
Il ne lance ni ancien module, Git, processus secondaire, `exec` ou `eval`.
Il recherche notamment `centre_uncertainty_exceeded`, le motif historique de refus lié à l’incertitude du centre.
Il conserve les règles, constantes, défauts et arguments explicites présents dans le texte identifié.
Une expression non résolue reste limitée à ce que le texte montre ; aucune règle n’est exécutée pour la compléter.
Le seuil n’est jamais déduit des quatre valeurs de mesure.

Un succès enregistré ou une règle retrouvée ne démontre ni stationnarité, covariance valide ou précision instrumentale.
La stationnarité signifie ici une pente locale nulle ; aucun gradient n’est calculé pour l’établir.
Une covariance est un tableau décrivant des variations liées ; aucune matrice n’est reconstruite ou inversée.
Les décisions, paramètres et seuils historiques restent inchangés.

## 4. Refaire la lecture sur l’atelier fictif conservé

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, sa bibliothèque standard et Git local pour la préparation.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
L’analyse n’a pas besoin de Git pour lire l’index préparé.

Le [protocole fictif S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) et tous ses documents parents doivent déjà exister.
Ils restent conservés avec leurs chemins et empreintes, sans relancer une ancienne commande de calcul.
Si un atelier manque, suivre son guide dans une copie distincte de sa version et de son environnement.
La nouvelle préparation et le nouveau lecteur restent ceux de la version actuelle.

La base contient l’atelier sur C: ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base ; les nouvelles sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la définition de `$baseAtelier` par son chemin absolu.
Choisir deux dossiers neufs, sans lien symbolique, point de réanalyse, USB ou D:.
Ces liens peuvent rediriger vers d’autres emplacements.
La lecture reste limitée aux références déclarées ; aucun disque ou dossier d’images n’est parcouru.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur.
Les commandes seules ne mesurent pas toutes les ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison, sans modifier ou relancer la recette pour obtenir une réussite.

**Arrêt conservé.** Cette recette documente les commandes du parcours S32 bloqué.
Le témoin sélectionné retourne le code `2` avant toute sortie de récupération.
Ne pas relancer cette version ou modifier les anciens journaux pour contourner cet arrêt.
Un lecteur distinct devra suivre son propre plan publié et ses vérifications.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/retrouver-calcul-original-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et ses parents restent accessibles ; les dossiers de préparation et de résultat n’existent pas encore.

2. Préparer l’index des seules sources historiques déclarées.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le dossier contient `index.json`, les instantanés disponibles sous `snapshots/` et le journal `preparation.json`.
L’index utilise `gar-original-fit-source-index-1` et garde le lien `history` du protocole.
Chaque entrée conserve `original_path`, `sha256`, `snapshot_path`, `status` et `reason`.
Une source disponible doit correspondre exactement à l’empreinte déclarée.
Une source non retrouvée ne reçoit pas une copie actuelle différente.
Cette préparation peut lire Git local ; elle ne lance aucune source historique.

3. Lire les rapports originaux et les sources indexées.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `recovery.json` et le rapport bilingue `report.md` si la lecture termine.
Le code `0` décrit une couverture complète vérifiée, qui peut contenir des informations non retrouvées.
Le code `2` signale une preuve invalide, incohérente ou ambiguë ; conserver son message.
Un refus peut précéder la création du dossier.

4. Lire les compteurs conservés.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-1` ; quatre références sont recherchées avec leur identité explicite.
Les appariements exacts et les raisons d’absence restent distingués.

5. Lire les preuves et leurs limites.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat cite son origine ; résultats enregistrés, règles statiques et informations non retrouvées restent séparés.
Le code retrouvé ne devient pas une preuve d’options réellement utilisées.

## 5. Dépanner sans reconstruire une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une empreinte diffère | Conserver le refus ; ne pas remplacer la source |
| Un fichier Python historique manque | Garder la raison de non-récupération dans le périmètre |
| Plusieurs cas correspondent | Conserver l’ambiguïté ; ne pas choisir selon les nombres |
| Un champ original manque | Garder l’absence ; ne pas copier un diagnostic ultérieur |
| Un défaut de fonction existe | Le lire comme règle statique, sans preuve automatique de l’appel réel |
| Un seuil paraît déductible | Retrouver sa source explicite ; ne pas l’estimer depuis les résultats |

**Petite vérification.** Une règle présente dans un plan n’est pas le journal de ce qui s’est réellement passé.
Le [bilan S31](AUDITER-INCERTITUDES-T1.md) conserve ses limites ; cette lecture ne réadmet aucune mesure.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Ce travail ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan fictif du 30 décembre 2026

**Lecture fictive bloquée.** La copie propre passe `39` tests ; le parcours sélectionné retourne ensuite le code `2`.
Le message conservé est `Rapport original invalide. / Invalid original report.`
Les sources `60d4e2f4525c543e1b09fce473a45d4bcab43fab` sont publiées avant la lecture et restent gelées pendant celle-ci.

Le lecteur attendait un format inadapté au reçu fictif natif `gar-accepted-witness-synthetic-receipt-1`.
Les jeux de test avaient repris cette mauvaise hypothèse de format.
Les tests réussis ne couvraient donc pas cette différence du document natif sélectionné.
Le refus intervient avant la création de `recovery.json` ou `report.md`.
Les `4` références restent des références recherchées, sans résultat de récupération produit par ce parcours.
Aucune nouvelle classification de règle ou preuve d’exécution n’est obtenue.

Ce blocage concerne le contrat logiciel de lecture ; il ne constitue pas un échec instrumental ou une donnée invalide.
Le source, l’erreur et les preuves sont conservés, sans correctif ou nouvelle tentative après sélection.
Une étape distincte de compatibilité reste à planifier ; elle n’est pas exécutée par ce guide.

**Statut réel public : lecture non lancée.** Aucun FITS, chemin d’image, USB ou nouveau calcul d’ajustement n’est utilisé.
Les décisions, seuils et résultats historiques restent inchangés ; aucune référence n’est réadmise ou qualifiée.
Les nouveaux rapports et détails réels restent privés.


## 102. Lire les historiques natifs sans les confondre

[English version](en/HISTORIQUES-NATIFS-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.37`, équivalent de paquet `0.17.0a37`.
Le [plan S33](../ROADMAP.md#t1-s2d-33--compatibilité-des-deux-historiques-natifs) fixe le périmètre avant code.
**État : lecture fictive terminée ; lecture réelle bloquée au contrôle d’identité.** Aucun résultat réel de récupération n’est produit.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer les formats et trois sortes de preuve

Un format décrit les champs attendus dans un document.
Un schéma donne ici le nom exact de ce format.
Un reçu fictif décrit un exercice ; un rapport réel conserve le résultat d’un calcul sur des copies locales.
Le lecteur distingue ces deux documents, sans réécrire leur contenu.

| Type déclaré | Schéma natif attendu | Portée |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Exercice fictif seulement |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Rapport réel local, sous les limites de ses enregistrements |

Chaque type exige son propre schéma ; un couple croisé ou inconnu est refusé.
Les champs du reçu fictif ne deviennent jamais une preuve d’exécution historique réelle.
Le [blocage S32](RETROUVER-CALCUL-ORIGINAL-T1.md) reste conservé, sans correction ou nouvelle tentative de cet ancien lecteur.
Ce guide décrit un lecteur distinct, préparé après publication de son propre plan.

### Reconnaître les sortes de preuve

Un rapport est un document conservé par le programme après son calcul.
Une source est le texte qui décrit le programme ; la lire ne signifie pas l’exécuter.
Un carnet peut noter un résultat ; un plan peut décrire une règle.
Le plan ne prouve pas, à lui seul, quel réglage a servi.

| Catégorie | Ce que le lecteur peut affirmer |
|---|---|
| `execution_recorded` | Une valeur est enregistrée dans le cas original identifié |
| `historical_code_rule` | Une règle ou une valeur par défaut figure dans une source historique identifiée |
| `not_found_in_scope` | L’information n’est pas retrouvée dans les documents effectivement examinés |

Une valeur par défaut est le réglage prévu si aucun autre argument n’est fourni.
Elle ne prouve pas quel argument a réellement servi pendant le calcul.
Une information non retrouvée n’est pas déclarée absente de toutes les archives.
Chaque constat garde sa raison et sa portée, donc la limite de ce qu’il permet d’affirmer.

![Schéma conceptuel : deux formats stricts, sources figées et trois sortes de preuve](images/historiques-natifs-t1.svg)

**Lire sans image.** Le premier bloc sépare le reçu fictif et le rapport réel.
Le second associe strictement chaque type à son schéma.
Le troisième conserve la source et son empreinte, sans exécuter cette source.
Les derniers blocs séparent les preuves et rappellent les limites des valeurs par défaut.
Le lecteur suit seulement les liens déclarés entre documents.
Une preuve enregistrée cite son JSON et son champ ; une règle cite une source identifiée et ses lignes.
Un constat manquant garde son périmètre, sans devenir une hypothèse favorable.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Suivre la filiation sans choisir une mesure voisine

La filiation relie un résultat à ses documents parents.
Un chemin indique le fichier ; une empreinte SHA-256 identifie ses octets.
Un pointeur JSON indique où retrouver un champ dans ce document.
Les lignes de source indiquent où lire la règle dans le texte Python.

Le protocole S24 conserve un lien `source_manifest.history`, avec chemin et empreinte.
La recherche suit ce rapport parent et les autres liens JSON explicitement déclarés.
Les identifiants d’époque, d’étiquette, de groupe et du cas `primary` permettent de retrouver les références.
Le lecteur ne choisit jamais une mesure parce que ses nombres paraissent proches.
Si plusieurs cas correspondent, il refuse l’ambiguïté plutôt que choisir un résultat favorable.

Les valeurs extraites sont comparées à leur propre enregistrement original.
Le statut, le message d’arrêt, les paramètres et les compteurs restent ceux du document.
Les tolérances, bornes ou indicateurs manquants ne sont pas inventés.
Un diagnostic ultérieur à centre fixé ne remplace pas le diagnostic original complet.

## 3. Lire la règle historique sans lancer le moteur

Un instantané est une copie exacte d’une version de fichier.
L’index liste les instantanés autorisés, leur chemin d’origine et leur empreinte.
Le préparateur utilise seulement les chemins Python et empreintes déclarés dans la filiation.
Il peut consulter les objets Git locaux pour retrouver les octets exacts.
Git conserve ici les versions du projet ; cette préparation ne télécharge aucune source.
La recherche Git examine au plus `512` versions locales par chemin déclaré.
Le journal précise ce qui a été examiné ; les liens hors périmètre sont consignés sans inspection de leur emplacement.
Une source actuelle différente ne remplace pas silencieusement la version recherchée.
Une version non retrouvée reste signalée avec sa raison.

Le lecteur d’analyse lit les instantanés comme du texte et comme une structure de syntaxe, appelée AST.
Il ne lance ni ancien module, Git, processus secondaire, `exec` ou `eval`.
Il recherche notamment `centre_uncertainty_exceeded`, le motif historique de refus lié à l’incertitude du centre.
Il conserve les règles, constantes, défauts et arguments explicites présents dans le texte identifié.
Une expression non résolue reste limitée à ce que le texte montre ; aucune règle n’est exécutée pour la compléter.
Le seuil n’est jamais déduit des quatre valeurs de mesure.

Un succès enregistré ou une règle retrouvée ne démontre ni stationnarité, covariance valide ou précision instrumentale.
La stationnarité signifie ici une pente locale nulle ; aucun gradient n’est calculé pour l’établir.
Une covariance est un tableau décrivant des variations liées ; aucune matrice n’est reconstruite ou inversée.
Les décisions, paramètres et seuils historiques restent inchangés.

## 4. Refaire la lecture sur l’atelier fictif conservé

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, sa bibliothèque standard et Git local pour la préparation.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
L’analyse n’a pas besoin de Git pour lire l’index préparé.

Le [protocole fictif S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) et tous ses documents parents doivent déjà exister.
Ils restent conservés avec leurs chemins et empreintes, sans relancer une ancienne commande de calcul.
Si un atelier manque, suivre son guide dans une copie distincte de sa version et de son environnement.
La nouvelle préparation et le nouveau lecteur restent ceux de la version actuelle.

La base contient l’atelier sur C: ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base ; les nouvelles sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la définition de `$baseAtelier` par son chemin absolu.
Choisir deux dossiers neufs, sans lien symbolique, point de réanalyse, USB ou D:.
Ces liens peuvent rediriger vers d’autres emplacements.
La lecture reste limitée aux références déclarées ; aucun disque ou dossier d’images n’est parcouru.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur.
Les commandes seules ne mesurent pas toutes les ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison, sans modifier ou relancer la recette pour obtenir une réussite.

**Parcours distinct.** Cette recette emploie le lecteur S33, sans modifier les anciens journaux.
La préparation garde le même contrat que S32 ; ses sorties sont nouvelles.
Les vérifications ci-dessous décrivent les sorties attendues ; le bilan final donne les résultats réellement obtenus.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/historiques-natifs-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/historiques-natifs-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et ses parents restent accessibles ; les dossiers de préparation et de résultat n’existent pas encore.

2. Préparer l’index des seules sources historiques déclarées.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le dossier contient `index.json`, les instantanés disponibles sous `snapshots/` et le journal `preparation.json`.
L’index utilise `gar-original-fit-source-index-1` et garde le lien `history` du protocole.
Chaque entrée conserve `original_path`, `sha256`, `snapshot_path`, `status` et `reason`.
Une source disponible doit correspondre exactement à l’empreinte déclarée.
Une source non retrouvée ne reçoit pas une copie actuelle différente.
Cette préparation peut lire Git local ; elle ne lance aucune source historique.

3. Lire les rapports originaux et les sources indexées.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v2.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `recovery.json` et le rapport bilingue `report.md` si la lecture termine.
Le code `0` décrit une couverture complète vérifiée, qui peut contenir des informations non retrouvées.
Le code `2` signale une preuve invalide, incohérente ou ambiguë ; conserver son message.
Un refus peut précéder la création du dossier.

4. Lire les compteurs conservés.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-v2-1` ; quatre références sont recherchées avec leur identité explicite.
Les appariements exacts et les raisons d’absence restent distingués.

5. Lire les preuves et leurs limites.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat cite son origine ; résultats enregistrés, règles statiques et informations non retrouvées restent séparés.
Le code retrouvé ne devient pas une preuve d’options réellement utilisées.

## 5. Dépanner sans reconstruire une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Le type et le schéma diffèrent | Conserver le refus ; ne pas convertir le rapport |
| Une empreinte diffère | Conserver le refus ; ne pas remplacer la source |
| Un fichier Python historique manque | Garder la raison de non-récupération dans le périmètre |
| Plusieurs cas correspondent | Conserver l’ambiguïté ; ne pas choisir selon les nombres |
| Un champ original manque | Garder l’absence ; ne pas copier un diagnostic ultérieur |
| Un défaut de fonction existe | Le lire comme règle statique, sans preuve automatique de l’appel réel |
| Un seuil paraît déductible | Retrouver sa source explicite ; ne pas l’estimer depuis les résultats |

**Petite vérification.** Une règle présente dans un plan n’est pas le journal de ce qui s’est réellement passé.
Le [bilan S31](AUDITER-INCERTITUDES-T1.md) conserve ses limites ; cette lecture ne réadmet aucune mesure.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Ce travail ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du 30 décembre 2026

**Lecture fictive terminée.** La copie propre passe `46` tests ; la lecture sélectionnée retourne le code `0`.
Les sources publiées au commit `d341593` restent gelées pendant cette lecture.
Les `4` cas correspondent exactement aux références conservées ; les `14` instantanés correspondent aux empreintes déclarées.

| Catégorie | Nombre de constats fictifs | Sens |
|---|---|---|
| `execution_recorded` | `99` | Champs conservés dans les documents de l’exercice |
| `historical_code_rule` | `165` | Règles statiques des sources identifiées |
| `not_found_in_scope` | `24` | Champs non enregistrés dans les cas originaux examinés |

Ces constats ne sont pas des objets célestes, des mesures supplémentaires ou des preuves d’exécution historique réelle.
Les champs manquants restent manquants ; une couverture complète ne remplit pas les données absentes.
Le défaut trouvé dans le code ne prouve toujours pas quel argument a servi.
Aucune stationnarité, covariance valide ou précision instrumentale n’est établie par ce bilan.

**Statut réel public : lecture bloquée.** Le contrôle d’identité retourne le code `2` avant la production du rapport de récupération.
Aucun résultat réel de récupération n’est donc annoncé.
L’erreur et les sources restent conservées, sans correctif ou nouvelle tentative après sélection.
Les nouveaux détails réels restent privés ; ce guide ne les reproduit pas.

Le bilan S32 reste inchangé ; le parcours S33 conserve aussi son propre arrêt.
Les décisions, seuils et résultats historiques restent inchangés ; aucune référence n’est réadmise ou qualifiée.
Aucun FITS, chemin d’image, USB ou nouveau calcul d’ajustement n’est utilisé dans cette lecture.
Une étape distincte devra planifier l’examen du contrôle d’identité avant de poursuivre.


## 103. Distinguer la mesure et sa recette

[English version](en/IDENTIFIANTS-HISTORIQUES-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.38`, équivalent de paquet `0.17.0a38`.
Le [plan S34](../ROADMAP.md#t1-s2d-34--distinguer-clé-de-mesure-et-identifiant-de-recette) fixe le périmètre avant code.
**État : lecture fictive terminée ; lecture réelle interrompue par manque de mémoire libre.** Le bilan reste partiel.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer les formats et trois sortes de preuve

Un format décrit les champs attendus dans un document.
Un schéma donne ici le nom exact de ce format.
Un reçu fictif décrit un exercice ; un rapport réel conserve le résultat d’un calcul sur des copies locales.
Le lecteur distingue ces deux documents, sans réécrire leur contenu.

| Type déclaré | Schéma natif attendu | Portée |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Exercice fictif seulement |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Rapport réel local, sous les limites de ses enregistrements |

Chaque type exige son propre schéma ; un couple croisé ou inconnu est refusé.
Les champs du reçu fictif ne deviennent jamais une preuve d’exécution historique réelle.
Le [blocage S32](RETROUVER-CALCUL-ORIGINAL-T1.md) reste conservé, sans correction ou nouvelle tentative de cet ancien lecteur.
Le [blocage réel S33](HISTORIQUES-NATIFS-T1.md) reste aussi conservé.
Ce guide décrit un lecteur distinct, préparé après publication de son propre plan.

### Reconnaître les sortes de preuve

Un rapport est un document conservé par le programme après son calcul.
Une source est le texte qui décrit le programme ; la lire ne signifie pas l’exécuter.
Un carnet peut noter un résultat ; un plan peut décrire une règle.
Le plan ne prouve pas, à lui seul, quel réglage a servi.

| Catégorie | Ce que le lecteur peut affirmer |
|---|---|
| `execution_recorded` | Une valeur est enregistrée dans le cas original identifié |
| `historical_code_rule` | Une règle ou une valeur par défaut figure dans une source historique identifiée |
| `not_found_in_scope` | L’information n’est pas retrouvée dans les documents effectivement examinés |

Une valeur par défaut est le réglage prévu si aucun autre argument n’est fourni.
Elle ne prouve pas quel argument a réellement servi pendant le calcul.
Une information non retrouvée n’est pas déclarée absente de toutes les archives.
Chaque constat garde sa raison et sa portée, donc la limite de ce qu’il permet d’affirmer.

![Schéma conceptuel : clés de mesures distinctes, recette commune et sélection par identité explicite](images/identifiants-historiques-t1.svg)

**Lire sans image.** Le premier bloc distingue deux clés de mesure.
Le second montre une recette commune, conservée comme métadonnée.
Le troisième rappelle les quatre éléments de l’identité sélectionnée.
Le quatrième conserve les documents et leurs empreintes ; le dernier distingue les trois sortes de preuve.
Le lecteur suit seulement les liens déclarés entre documents.
Une preuve enregistrée cite son JSON et son champ ; une règle cite une source identifiée et ses lignes.
Un constat manquant garde son périmètre, sans devenir une hypothèse favorable.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Distinguer l’étiquette de la mesure et la recette

Deux gâteaux peuvent suivre la même recette.
Leurs étiquettes distinguent les gâteaux ; le nom de recette explique seulement comment ils sont préparés.
Dans cet exemple fictif, `mesure-A` et `mesure-B` peuvent partager `recette-commune`.
Cette analogie explique les identifiants ; elle ne représente pas un résultat de calcul.

La clé est le nom qui repère une entrée dans un document.
Dans `profiles`, la clé distingue la mesure.
Le champ `profile_id` désigne sa recette ; plusieurs mesures peuvent partager cette recette.
Ce champ est une métadonnée : une information qui décrit le résultat sans choisir son identité.

Le lecteur sélectionne exactement l’époque, la clé déclarée, le groupe et le cas `primary`.
Il ne choisit pas une mesure avec `profile_id` ou avec la proximité de ses nombres.
Si `profile_id` existe, sa valeur doit être une chaîne de texte non vide.
Un espace seul reste une chaîne non vide ; il ne devient jamais une clé de mesure.
Le rapport original conserve ses octets exacts, sans normalisation ou réécriture.
Si ce champ manque, aucune valeur n’est inventée.
La présence d’une recette commune ne supprime pas un refus d’ambiguïté sur les mesures.

### Suivre les liens conservés

La filiation relie un résultat à ses documents parents.
Un chemin indique le fichier ; une empreinte SHA-256 identifie ses octets.
Un pointeur JSON indique où retrouver un champ dans ce document.
Les lignes de source indiquent où lire la règle dans le texte Python.

Le protocole S24 conserve un lien `source_manifest.history`, avec chemin et empreinte.
La recherche suit ce rapport parent et les autres liens JSON explicitement déclarés.
Les identifiants d’époque, d’étiquette, de groupe et du cas `primary` permettent de retrouver les références.
Le lecteur ne choisit jamais une mesure parce que ses nombres paraissent proches.
Si plusieurs cas correspondent, il refuse l’ambiguïté plutôt que choisir un résultat favorable.

Les valeurs extraites sont comparées à leur propre enregistrement original.
Le statut, le message d’arrêt, les paramètres et les compteurs restent ceux du document.
Les tolérances, bornes ou indicateurs manquants ne sont pas inventés.
Un diagnostic ultérieur à centre fixé ne remplace pas le diagnostic original complet.

## 3. Lire la règle historique sans lancer le moteur

Un instantané est une copie exacte d’une version de fichier.
L’index liste les instantanés autorisés, leur chemin d’origine et leur empreinte.
Le préparateur utilise seulement les chemins Python et empreintes déclarés dans la filiation.
Il peut consulter les objets Git locaux pour retrouver les octets exacts.
Git conserve ici les versions du projet ; cette préparation ne télécharge aucune source.
La recherche Git examine au plus `512` versions locales par chemin déclaré.
Le journal précise ce qui a été examiné ; les liens hors périmètre sont consignés sans inspection de leur emplacement.
Une source actuelle différente ne remplace pas silencieusement la version recherchée.
Une version non retrouvée reste signalée avec sa raison.

Le lecteur d’analyse lit les instantanés comme du texte et comme une structure de syntaxe, appelée AST.
Il ne lance ni ancien module, Git, processus secondaire, `exec` ou `eval`.
Il recherche notamment `centre_uncertainty_exceeded`, le motif historique de refus lié à l’incertitude du centre.
Il conserve les règles, constantes, défauts et arguments explicites présents dans le texte identifié.
Une expression non résolue reste limitée à ce que le texte montre ; aucune règle n’est exécutée pour la compléter.
Le seuil n’est jamais déduit des quatre valeurs de mesure.

Un succès enregistré ou une règle retrouvée ne démontre ni stationnarité, covariance valide ou précision instrumentale.
La stationnarité signifie ici une pente locale nulle ; aucun gradient n’est calculé pour l’établir.
Une covariance est un tableau décrivant des variations liées ; aucune matrice n’est reconstruite ou inversée.
Les décisions, paramètres et seuils historiques restent inchangés.

## 4. Refaire la lecture sur l’atelier fictif conservé

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, sa bibliothèque standard et Git local pour la préparation.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
L’analyse n’a pas besoin de Git pour lire l’index préparé.

Le [protocole fictif S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) et tous ses documents parents doivent déjà exister.
Ils restent conservés avec leurs chemins et empreintes, sans relancer une ancienne commande de calcul.
Si un atelier manque, suivre son guide dans une copie distincte de sa version et de son environnement.
La nouvelle préparation et le nouveau lecteur restent ceux de la version actuelle.

La base contient l’atelier sur C: ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base ; les nouvelles sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la définition de `$baseAtelier` par son chemin absolu.
Choisir deux dossiers neufs, sans lien symbolique, point de réanalyse, USB ou D:.
Ces liens peuvent rediriger vers d’autres emplacements.
La lecture reste limitée aux références déclarées ; aucun disque ou dossier d’images n’est parcouru.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur.
Les commandes seules ne mesurent pas toutes les ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison, sans modifier ou relancer la recette pour obtenir une réussite.

**Parcours distinct.** Cette recette emploie le lecteur S34, sans modifier les anciens journaux.
La préparation garde le même contrat que S32 ; ses sorties sont nouvelles.
Les vérifications ci-dessous décrivent les sorties attendues ; le bilan final donne les résultats réellement obtenus.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/identifiants-historiques-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/identifiants-historiques-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et ses parents restent accessibles ; les dossiers de préparation et de résultat n’existent pas encore.

2. Préparer l’index des seules sources historiques déclarées.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le dossier contient `index.json`, les instantanés disponibles sous `snapshots/` et le journal `preparation.json`.
L’index utilise `gar-original-fit-source-index-1` et garde le lien `history` du protocole.
Chaque entrée conserve `original_path`, `sha256`, `snapshot_path`, `status` et `reason`.
Une source disponible doit correspondre exactement à l’empreinte déclarée.
Une source non retrouvée ne reçoit pas une copie actuelle différente.
Cette préparation peut lire Git local ; elle ne lance aucune source historique.

3. Lire les rapports originaux et les sources indexées.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v3.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `recovery.json` et le rapport bilingue `report.md` si la lecture termine.
Le code `0` décrit une couverture complète vérifiée, qui peut contenir des informations non retrouvées.
Le code `2` signale une preuve invalide, incohérente ou ambiguë ; conserver son message.
Un refus peut précéder la création du dossier.

4. Lire les compteurs conservés.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-v3-1` ; quatre références sont recherchées avec leur identité explicite.
Les appariements exacts et les raisons d’absence restent distingués.

5. Lire les preuves et leurs limites.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat cite son origine ; résultats enregistrés, règles statiques et informations non retrouvées restent séparés.
Le code retrouvé ne devient pas une preuve d’options réellement utilisées.

## 5. Dépanner sans reconstruire une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Plusieurs mesures partagent une recette | Garder leurs clés distinctes ; vérifier l’identité explicite |
| `profile_id` manque | Conserver cette absence ; ne pas inventer une recette |
| `profile_id` est vide ou mal typé | Conserver le refus de métadonnée invalide |
| Le type et le schéma diffèrent | Conserver le refus ; ne pas convertir le rapport |
| Une empreinte diffère | Conserver le refus ; ne pas remplacer la source |
| Un fichier Python historique manque | Garder la raison de non-récupération dans le périmètre |
| Plusieurs cas correspondent | Conserver l’ambiguïté ; ne pas choisir selon les nombres |
| Un champ original manque | Garder l’absence ; ne pas copier un diagnostic ultérieur |
| Un défaut de fonction existe | Le lire comme règle statique, sans preuve automatique de l’appel réel |
| Un seuil paraît déductible | Retrouver sa source explicite ; ne pas l’estimer depuis les résultats |

**Petite vérification.** Une règle présente dans un plan n’est pas le journal de ce qui s’est réellement passé.
Le [bilan S31](AUDITER-INCERTITUDES-T1.md) conserve ses limites ; cette lecture ne réadmet aucune mesure.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Ce travail ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan partiel du 30 décembre 2026

**Lecture fictive terminée.** La copie propre passe `63` tests ; la lecture sélectionnée retourne le code `0`.
Les sources publiées au commit `b90c5cd` restent gelées pendant cette lecture.
Les `4` cas correspondent exactement aux références conservées ; les `14` instantanés correspondent aux empreintes déclarées.
Une revue interne séparée vérifie ce résultat fictif ; elle ne constitue pas une validation scientifique indépendante.

| Catégorie | Nombre de constats fictifs | Sens |
|---|---|---|
| `execution_recorded` | `99` | Champs conservés dans les documents de l’exercice |
| `historical_code_rule` | `165` | Règles statiques des sources identifiées |
| `not_found_in_scope` | `24` | Champs non enregistrés dans les cas originaux examinés |

Ces constats ne sont pas des objets célestes, des mesures supplémentaires ou des preuves d’exécution historique réelle.
Les champs manquants restent manquants ; une couverture complète ne remplit pas les données absentes.
Le défaut trouvé dans le code ne prouve toujours pas quel argument a servi.
Aucune stationnarité, covariance valide ou précision instrumentale n’est établie par ce bilan.

**Statut réel public : interruption par manque de mémoire libre.** Le moniteur arrête le processus avant un rapport complet de récupération.
La réserve requise reste supérieure à `1` Gio de RAM libre ; elle n’est pas abaissée pour terminer le parcours.
Le code `1` consigné provient du moniteur de ressources.
Les gardes sont les contrôles qui surveillent les opérations autorisées.
Le reçu final des gardes manque, car le processus a été interrompu.
Les étapes internes atteintes restent inconnues ; cet arrêt ne fournit pas une attestation complète du respect des gardes.
Le relevé ne permet pas d’attribuer la baisse mémoire au seul lecteur.
Aucun résultat réel complet de récupération n’est donc annoncé.
La source et la trace d’arrêt restent conservées, sans correctif ou nouvelle tentative après sélection.
Les nouveaux détails réels restent privés ; ce guide ne les reproduit pas.

Les bilans et arrêts S32 et S33 restent inchangés ; le parcours S34 conserve aussi son propre arrêt.
Les décisions, seuils et résultats historiques restent inchangés ; aucune référence n’est réadmise ou qualifiée.
Le contrat de cette lecture exclut FITS, chemins d’image, USB et nouveaux ajustements.
Une reprise distincte devra vérifier les ressources avant toute nouvelle lecture sélectionnée.


## 104. Lire les documents avec moins de mémoire

[English version](en/LECTURE-MEMOIRE-T1.md).

**But.** Retrouver les résultats originaux et les règles historiques, sans relancer le calcul ou ouvrir une image.
Ce guide accompagne `0.17.0-alpha.39`, équivalent de paquet `0.17.0a39`.
Le [plan S35](../ROADMAP.md#t1-s2d-35--lire-un-document-historique-à-la-fois) fixe le périmètre avant code.
**État : lectures fictive et réelle terminées et revues.** Les résultats de lecture ne créent aucun candidat.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer les formats et trois sortes de preuve

Un format décrit les champs attendus dans un document.
Un schéma donne ici le nom exact de ce format.
Un reçu fictif décrit un exercice ; un rapport réel conserve le résultat d’un calcul sur des copies locales.
Le lecteur distingue ces deux documents, sans réécrire leur contenu.

| Type déclaré | Schéma natif attendu | Portée |
|---|---|---|
| `synthetic` | `gar-accepted-witness-synthetic-receipt-1` | Exercice fictif seulement |
| `private_local_copy` | `gar-stellar-parity-fits-measurement-1` | Rapport réel local, sous les limites de ses enregistrements |

Chaque type exige son propre schéma ; un couple croisé ou inconnu est refusé.
Les champs du reçu fictif ne deviennent jamais une preuve d’exécution historique réelle.
Le [blocage S32](RETROUVER-CALCUL-ORIGINAL-T1.md) reste conservé, sans correction ou nouvelle tentative de cet ancien lecteur.
Le [blocage réel S33](HISTORIQUES-NATIFS-T1.md) et l’[arrêt mémoire S34](IDENTIFIANTS-HISTORIQUES-T1.md) restent aussi conservés.
Ce guide décrit un lecteur distinct, préparé après publication de son propre plan.

### Reconnaître les sortes de preuve

Un rapport est un document conservé par le programme après son calcul.
Une source est le texte qui décrit le programme ; la lire ne signifie pas l’exécuter.
Un carnet peut noter un résultat ; un plan peut décrire une règle.
Le plan ne prouve pas, à lui seul, quel réglage a servi.

| Catégorie | Ce que le lecteur peut affirmer |
|---|---|
| `execution_recorded` | Une valeur est enregistrée dans le cas original identifié |
| `historical_code_rule` | Une règle ou une valeur par défaut figure dans une source historique identifiée |
| `not_found_in_scope` | L’information n’est pas retrouvée dans les documents effectivement examinés |

Une valeur par défaut est le réglage prévu si aucun autre argument n’est fourni.
Elle ne prouve pas quel argument a réellement servi pendant le calcul.
Une information non retrouvée n’est pas déclarée absente de toutes les archives.
Chaque constat garde sa raison et sa portée, donc la limite de ce qu’il permet d’affirmer.

![Schéma conceptuel : pile de fiches de liens, lecture d’un document et limites de la mémoire](images/lecture-memoire-t1.svg)

**Lire sans image.** Le premier bloc remplace une pile de documents ouverts par des fiches de liens.
Le second ouvre un document et en extrait les liens avant de libérer son contenu.
Le troisième rappelle que le parseur conserve un document entier.
Le quatrième distingue les allocations Python de la surveillance Windows ; le dernier garde les trois sortes de preuve.
Les documents restent identifiés par empreinte ; les moteurs historiques ne sont pas exécutés.
Le dessin représente le contrat de lecture, pas une capture d’application ou un résultat astronomique.

## 2. Ouvrir un livre à la fois

JSON est un format texte qui range des données par champs.

Imagine une table où tous les livres restent ouverts en même temps.
La table se remplit, même si tu lis une seule page.
Une autre méthode garde une pile de fiches indiquant quels livres ouvrir ensuite.
Chaque fiche décrit un lien ; elle ne contient pas le livre entier.
Cette analogie représente les documents JSON, sans montrer une image du ciel.

Le lecteur garde les chemins et empreintes des documents déclarés dans des descriptions compactes.
Il ouvre un document lié, relève ses liens et ses déclarations de sources, puis libère son contenu.
Il libère aussi les rapports initiaux après extraction des quatre cas et des descriptions utiles.
Une pile de descriptions de liens remplace ainsi la pile de documents complets.
Les documents d’origine et les critères de sélection restent inchangés.
Le dernier bloc de liens ajouté est examiné en premier.
À l’extraction, un lien invalide peut être refusé plus tôt que dans v3.
Cette différence concerne l’ordre du contrôle ; l’équivalence des résultats valides doit être vérifiée avant sélection.

Le parseur transforme le texte JSON en données que le programme peut lire.
Le parseur standard conserve encore un document entier en mémoire.
Le plus grand fichier reste donc une limite ; le rapport final et les descriptions occupent aussi de la mémoire.
Cette méthode ne garantit pas une mémoire constante pour tout fichier JSON.
Le calcul des empreintes lit des blocs, sans ajouter une copie brute complète du JSON.
L’empreinte est contrôlée à nouveau après sa lecture.

### Mesurer deux choses différentes

Une allocation est une place en mémoire réservée par Python.
Le pic est la plus grande quantité de mémoire mesurée pendant l’essai.
Le banc fictif compare les allocations Python des lecteurs v3 et v4 avec `tracemalloc`.
Sa cible est un pic v4 au plus égal à `65` % du pic v3, à vérifier avant sélection.
Le lecteur v3 est exécuté seulement comme comparaison sur de petites données fictives.
Les résultats attendus doivent rester identiques, sauf le schéma de sortie et l’empreinte du nouveau lecteur.

Un processus est un programme en cours d’exécution.
La RAM est la mémoire de travail de l’ordinateur.
La mémoire du processus et la RAM libre de Windows sont surveillées séparément.
Une allocation Python mesurée ne garantit pas le respect de la réserve de RAM pendant le vrai parcours.
Une réserve insuffisante au départ interdit le lancement.
Une réserve suffisante au départ ne garantit pas toute l’exécution.
Les budgets ne sont pas abaissés pour obtenir une réussite.
Si le processus est interrompu, un reçu final manquant reste explicitement manquant.

### Garder la bonne identité

La clé dans `profiles` sélectionne la mesure avec son époque, son groupe et son cas `primary`.
Le champ `profile_id` décrit la recette ; il ne remplace jamais la clé de mesure.
Le [guide des identifiants](IDENTIFIANTS-HISTORIQUES-T1.md) explique les métadonnées présentes, absentes et invalides.
Les ambiguïtés, empreintes différentes, clés répétées et nombres non finis restent refusés.
Un nombre non fini, comme une valeur infinie, ne représente pas une mesure ordinaire utilisable ici.

### Suivre les liens conservés

La filiation relie un résultat à ses documents parents.
Un chemin indique le fichier ; une empreinte SHA-256 identifie ses octets.
Un pointeur JSON indique où retrouver un champ dans ce document.
Les lignes de source indiquent où lire la règle dans le texte Python.

Le protocole S24 conserve un lien `source_manifest.history`, avec chemin et empreinte.
La recherche suit ce rapport parent et les autres liens JSON explicitement déclarés.
Les identifiants d’époque, d’étiquette, de groupe et du cas `primary` permettent de retrouver les références.
Le lecteur ne choisit jamais une mesure parce que ses nombres paraissent proches.
Si plusieurs cas correspondent, il refuse l’ambiguïté plutôt que choisir un résultat favorable.

Les valeurs extraites sont comparées à leur propre enregistrement original.
Le statut, le message d’arrêt, les paramètres et les compteurs restent ceux du document.
Les tolérances, bornes ou indicateurs manquants ne sont pas inventés.
Un diagnostic ultérieur à centre fixé ne remplace pas le diagnostic original complet.

## 3. Lire la règle historique sans lancer le moteur

Un instantané est une copie exacte d’une version de fichier.
L’index liste les instantanés autorisés, leur chemin d’origine et leur empreinte.
Le préparateur utilise seulement les chemins Python et empreintes déclarés dans la filiation.
Il peut consulter les objets Git locaux pour retrouver les octets exacts.
Git conserve ici les versions du projet ; cette préparation ne télécharge aucune source.
La recherche Git examine au plus `512` versions locales par chemin déclaré.
Le journal précise ce qui a été examiné ; les liens hors périmètre sont consignés sans inspection de leur emplacement.
Une source actuelle différente ne remplace pas silencieusement la version recherchée.
Une version non retrouvée reste signalée avec sa raison.

Le lecteur d’analyse lit les instantanés comme du texte et comme une structure de syntaxe, appelée AST.
Il ne lance ni ancien module, Git, processus secondaire, `exec` ou `eval`.
Il recherche notamment `centre_uncertainty_exceeded`, le motif historique de refus lié à l’incertitude du centre.
Il conserve les règles, constantes, défauts et arguments explicites présents dans le texte identifié.
Une expression non résolue reste limitée à ce que le texte montre ; aucune règle n’est exécutée pour la compléter.
Le seuil n’est jamais déduit des quatre valeurs de mesure.

Un succès enregistré ou une règle retrouvée ne démontre ni stationnarité, covariance valide ou précision instrumentale.
La stationnarité signifie ici une pente locale nulle ; aucun gradient n’est calculé pour l’établir.
Une covariance est un tableau décrivant des variations liées ; aucune matrice n’est reconstruite ou inversée.
Les décisions, paramètres et seuils historiques restent inchangés.

## 4. Refaire la lecture sur l’atelier fictif conservé

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6`, sa bibliothèque standard et Git local pour la préparation.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
L’analyse n’a pas besoin de Git pour lire l’index préparé.

Le [protocole fictif S24](PREPARER-PETITS-DEPLACEMENTS-T1.md) et tous ses documents parents doivent déjà exister.
Ils restent conservés avec leurs chemins et empreintes, sans relancer une ancienne commande de calcul.
Si un atelier manque, suivre son guide dans une copie distincte de sa version et de son environnement.
La nouvelle préparation et le nouveau lecteur restent ceux de la version actuelle.

La base contient l’atelier sur C: ; par défaut, c’est la racine du dépôt courant.
`GAR_BENCHMARK_BASE` désigne cette base ; les nouvelles sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la définition de `$baseAtelier` par son chemin absolu.
Choisir deux dossiers neufs, sans lien symbolique, point de réanalyse, USB ou D:.
Ces liens peuvent rediriger vers d’autres emplacements.
La lecture reste limitée aux références déclarées ; aucun disque ou dossier d’images n’est parcouru.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur.
Les commandes seules ne mesurent pas toutes les ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison, sans modifier ou relancer la recette pour obtenir une réussite.

**Parcours distinct.** Cette recette emploie le lecteur S35, sans modifier les anciens journaux.
La préparation garde le même contrat que S32 ; ses sorties sont nouvelles.
Les vérifications ci-dessous décrivent les sorties attendues ; le bilan final donne les résultats réellement obtenus.

1. Fixer le protocole fictif conservé et les nouvelles sorties.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$preparation = Join-Path $baseAtelier 'local/lecture-memoire-t1/index'
$indexSources = Join-Path $preparation 'index.json'
$sortie = Join-Path $baseAtelier 'local/lecture-memoire-t1/recovery'
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le protocole et ses parents restent accessibles ; les dossiers de préparation et de résultat n’existent pas encore.

2. Préparer l’index des seules sources historiques déclarées.

```powershell
& .\.venv\Scripts\python.exe scripts/prepare-original-source-index.py $protocoleS24 --expected-protocol-sha $empreinteProtocole --output $preparation
if ($LASTEXITCODE -ne 0) { throw "source index: code=$LASTEXITCODE" }
$empreinteIndex = (Get-FileHash $indexSources -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Le dossier contient `index.json`, les instantanés disponibles sous `snapshots/` et le journal `preparation.json`.
L’index utilise `gar-original-fit-source-index-1` et garde le lien `history` du protocole.
Chaque entrée conserve `original_path`, `sha256`, `snapshot_path`, `status` et `reason`.
Une source disponible doit correspondre exactement à l’empreinte déclarée.
Une source non retrouvée ne reçoit pas une copie actuelle différente.
Cette préparation peut lire Git local ; elle ne lance aucune source historique.

3. Lire les rapports originaux et les sources indexées.

```powershell
& .\.venv\Scripts\python.exe examples/recover_original_fit_evidence_v4.py analyze $protocoleS24 --expected-protocol-sha $empreinteProtocole --source-index $indexSources --expected-source-index-sha $empreinteIndex --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `recovery.json` et le rapport bilingue `report.md` si la lecture termine.
Le code `0` décrit une couverture complète vérifiée, qui peut contenir des informations non retrouvées.
Le code `2` signale une preuve invalide, incohérente ou ambiguë ; conserver son message.
Un refus peut précéder la création du dossier.

4. Lire les compteurs conservés.

```powershell
Get-Content (Join-Path $sortie 'recovery.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-original-fit-evidence-recovery-v4-1` ; quatre références sont recherchées avec leur identité explicite.
Les appariements exacts et les raisons d’absence restent distingués.

5. Lire les preuves et leurs limites.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat cite son origine ; résultats enregistrés, règles statiques et informations non retrouvées restent séparés.
Le code retrouvé ne devient pas une preuve d’options réellement utilisées.

## 5. Dépanner sans reconstruire une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| La RAM libre manque avant le lancement | Conserver le blocage ; garder la réserve prévue |
| Le processus est interrompu | Garder la trace et signaler tout reçu final manquant |
| Le pic Python diminue | Vérifier séparément le processus et la RAM libre sous Windows |
| Plusieurs mesures partagent une recette | Garder leurs clés distinctes ; vérifier l’identité explicite |
| `profile_id` manque | Conserver cette absence ; ne pas inventer une recette |
| `profile_id` est vide ou mal typé | Conserver le refus de métadonnée invalide |
| Le type et le schéma diffèrent | Conserver le refus ; ne pas convertir le rapport |
| Une empreinte diffère | Conserver le refus ; ne pas remplacer la source |
| Un fichier Python historique manque | Garder la raison de non-récupération dans le périmètre |
| Plusieurs cas correspondent | Conserver l’ambiguïté ; ne pas choisir selon les nombres |
| Un champ original manque | Garder l’absence ; ne pas copier un diagnostic ultérieur |
| Un défaut de fonction existe | Le lire comme règle statique, sans preuve automatique de l’appel réel |
| Un seuil paraît déductible | Retrouver sa source explicite ; ne pas l’estimer depuis les résultats |

**Petite vérification.** Une règle présente dans un plan n’est pas le journal de ce qui s’est réellement passé.
Le [bilan S31](AUDITER-INCERTITUDES-T1.md) conserve ses limites ; cette lecture ne réadmet aucune mesure.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) conserve trois associations plausibles avec des satellites connus : KUIPER-00116, STARLINK-1301 et CENTISPACE-1 S13.
Ces associations restent non confirmées ; la trace faible `S04-01` reste non identifiée.
Cette lecture historique retrouve des preuves dans des documents ; elle ne recherche pas de nouveaux objets dans les images.
Elle ne crée aucun candidat, aucune identification ou découverte supplémentaire.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du 30 décembre 2026

**Lecture fictive terminée.** La copie propre passe `88` tests ; la lecture sélectionnée retourne le code `0`.
Les sources publiées au commit `5f205c6` restent gelées pendant cette lecture.
Les `4` cas correspondent exactement aux références conservées ; les `14` instantanés correspondent aux empreintes déclarées.
Une revue interne séparée vérifie ce résultat fictif ; elle ne constitue pas une validation scientifique indépendante.

| Catégorie | Nombre de constats fictifs | Sens |
|---|---|---|
| `execution_recorded` | `99` | Champs conservés dans les documents de l’exercice |
| `historical_code_rule` | `165` | Règles statiques des sources identifiées |
| `not_found_in_scope` | `24` | Champs non enregistrés dans les cas originaux examinés |

Ces constats ne sont pas des objets célestes, des mesures supplémentaires ou des preuves d’exécution historique réelle.
Les champs manquants restent manquants ; une couverture complète ne remplit pas les données absentes.
Les tests d’équivalence passent sur les données fictives examinées, hors schéma de sortie et empreinte du lecteur.

### Résultat du banc de mémoire fictif

Le banc mesure la même structure de documents fictifs liés, avec `tracemalloc`.
L’unité `B` signifie octet ; ces valeurs décrivent des allocations Python.

| Lecteur | Pic d’allocations Python |
|---|---:|
| v3 | `7468174` B |
| v4 | `2213397` B |

Le pic v4 vaut environ `29.64` % du pic v3 ; la cible maximale de `65` % est respectée sur ce banc.
Cette proportion ne décrit pas la mémoire totale de Windows ou un gain garanti sur tout document réel.
Le parseur conserve un document entier ; le plus grand JSON reste une limite.
La surveillance du processus sélectionné reste distincte de ce banc fictif.

### Statut réel général

**Lecture réelle terminée et revue.** Un rapport complet et un reçu final des gardes sont disponibles.
Les gardes sont les contrôles qui surveillent les opérations autorisées.
Le moniteur consigne des ressources respectées et aucun événement interdit ; les revues internes séparées passent.
Les rapports et sources d’origine sont retrouvés avec leurs empreintes exactes.
Pour les grands documents liés sans valeur citée, la revue séparée vérifie les empreintes par blocs.
Elle ne revérifie pas le sens de leurs pointeurs de déclaration ; le lecteur a parcouru ces documents.
Ce bilan publie seulement le statut général ; les nouveaux détails réels restent privés.
Les sources, les sorties et les preuves restent conservées, sans correctif ou nouvelle tentative après sélection.

Les bilans et arrêts S32, S33 et S34 restent inchangés.
Les décisions, seuils et résultats historiques restent inchangés ; aucune mesure refusée n’est réadmise ou qualifiée.
Une règle statique ou un succès enregistré ne prouve pas une covariance valide ou les options réellement utilisées.
Les options d’exécution non enregistrées restent non retrouvées ; les règles statiques ne les remplacent pas.
Cette récupération n’établit ni incertitudes valides ni optimum atteint.
Ce parcours retrouve des documents ; il ne lance aucune fouille des archives ni nouvelle recherche d’objets dans les images.
Les trois associations plausibles du journal restent non confirmées ; aucune nouvelle découverte n’est établie.


## 105. Clore le diagnostic, puis essayer la comète locale

[English version](en/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md).

**But.** Terminer l’examen des deux mesures refusées, puis essayer une recherche automatique sur huit copies locales déjà choisies.
Ce parcours livre une fiche de clôture et un résultat visible, avec les refus éventuels.
Il accompagne `0.17.0-alpha.40`, équivalent de paquet `0.17.0a40`.
Le [plan S36](../ROADMAP.md#t1-s2d-36--clore-les-deux-refus-puis-essayer-la-comète-locale) précède le code.
**État : diagnostic comptable clos ; essai réel achevé avec recherches de points et formes diffuses indisponibles.** Les vues brutes sont conservées.

Le tutoriel vise les débutants dès 10 ans avec accompagnement.
Ce but ne constitue pas un niveau scolaire vérifié ou un essai enfant.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) guident les deux versions, sans annonce de conformité globale.

## 1. Comprendre les deux volets

Imagine un calcul noté dans un carnet, puis huit photos à examiner.
Vérifier l’addition dans le carnet ne démontre pas que la photo représente bien l’objet attendu.
Nous terminons d’abord cette vérification, puis nous la séparons de l’essai sur les images.

| Volet | Résultat attendu | Limite |
|---|---|---|
| A — Clôture | Fiche des quatre cas conservés : deux refus et deux témoins admis | Cohérence arithmétique, sans validation de l’incertitude |
| B — Essai local | Propositions automatiques, comparaison après recherche, planche et GIF ou refus expliqué | Essai exploratoire, sans découverte ou identification confirmée |

Une **pose** est une image prise pendant une exposition.
Une **époque** désigne ici l’une des huit poses choisies.
Un **pixel natif** est une case de l’image d’origine, avant agrandissement ou recalage d’affichage.
Une **empreinte SHA-256** identifie les octets d’un fichier pour contrôler son intégrité.
Un **recalage** place les étoiles de plusieurs images dans un même repère.

![Schéma entièrement fictif : clôture de quatre cas, huit copies, recherche sans région fournie et résultat visible avec ses limites](images/diagnostic-comete-t1.svg)

**Lire sans image.** Le premier bloc termine la vérification arithmétique des quatre cas.
Le second conserve huit copies locales identifiées par empreinte.
Le troisième recherche des points, formes diffuses et traînées sans recevoir la région attendue.
Le quatrième compare les propositions sauvegardées avec cette région.
Le dernier garde les vues et leur statut strict, faible ou refusé.
Le dessin décrit la méthode ; il ne représente ni capture d’écran, photo réelle ou résultat obtenu.

## 2. Préparer l’atelier

Suivre le [guide d’installation](../INSTALL.md) et ouvrir PowerShell à la racine de cette copie du projet.
Les commandes ci-dessous fabriquent uniquement des données fictives dans des dossiers neufs sous `local/`.
`GAR_BENCHMARK_BASE` fixe la base à la copie courante du projet.
Ce dossier conserve les essais et leurs preuves hors de GitHub.
Les scripts restent expérimentaux ; ils ne sont pas des sous-commandes de `gar`.

Garder les anciens essais, moteurs, seuils et paramètres intacts.
Le parcours réel utilise seulement les huit copies T1 déjà désignées, sans USB, autre FITS ou requête astronomique.
Ces poses diffèrent des huit poses de l’[ancien contrôle positif](CONTROLE-POSITIF-REEL.md).
Sa référence Horizons n’est pas substituée à ces nouvelles époques ; ses refus de configuration et de vitesse restent conservés.
Le profil PRF précédemment refusé n’est pas réadmis par ce parcours.

Faire surveiller les ressources du vrai processus avant le lancement, puis pendant son exécution.
Le budget reste `600` secondes, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Le disque C: garde plus de `3` Gio libres, avec une provision de `512` Mio pour les sorties.
`float64` désigne ici un format numérique occupant huit octets par valeur.
L’estimation des huit plans `float64` au total reste au plus `256` Mio avant pixels.
Les liens qui redirigent vers un autre emplacement sont refusés ; aucune archive source n’est parcourue.
Une ressource insuffisante ou inconnue reste un refus, sans abaisser la réserve.
Si le processus est interrompu, conserver les produits partiels et signaler tout reçu final manquant.

## 3. Volet A — terminer la vérification du carnet

La **covariance** est un tableau décrivant des variations liées entre paramètres.
Le bloc du centre est sa petite partie consacrée aux deux coordonnées du centre.
Cette étape relit le tableau déjà enregistré ; elle ne calcule aucune nouvelle covariance.
Elle vérifie dimensions, valeurs finies, correspondance des blocs et symétrie conservée.
Les dimensions indiquent le nombre de lignes et de colonnes.
Une valeur finie représente un nombre ordinaire, sans valeur infinie ou indéfinie.
Un tableau symétrique porte les mêmes nombres de part et d’autre de sa diagonale.

Un scalaire est ici un seul nombre, l’erreur du centre enregistrée.
Le triangle inférieur contient la diagonale et les cases situées dessous.
La formule du scalaire d’erreur suit ce triangle inférieur, comme la routine historique.
Il ne corrige pas silencieusement un tableau incohérent.
La comparaison comptable garde les tolérances relative `1e-10` et absolue `1e-12`.
Ces tolérances vérifient la concordance des nombres ; elles ne changent aucun seuil scientifique.
La règle historique sourcée reste `error > .5` et chaque décision originale reste conservée.

Aucun nouveau profil, ajustement, Jacobien, gradient, inversion ou diagnostic d’arrêt n’est calculé.
Un Jacobien décrit ici les variations du modèle selon ses paramètres ; nous ne le reconstruisons pas.
Les options d’exécution non enregistrées restent non retrouvées.
Une règle statique décrit le code ; elle ne prouve pas les options réellement utilisées.

1. Fabriquer le carnet fictif de clôture.

```powershell
$ErrorActionPreference = 'Stop'
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --make-demo local/demo-cloture-t1
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et `local/demo-cloture-t1/plan.json` existe.
Les cas sont inventés ; ils ne contiennent aucune nouvelle mesure réelle.

2. Vérifier la cohérence des cas fictifs.

```powershell
$planCloture = 'local/demo-cloture-t1/plan.json'
$shaCloture = (Get-FileHash $planCloture -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --plan $planCloture --expected-plan-sha $shaCloture --output local/demo-cloture-t1-resultat
$LASTEXITCODE
```

**Résultat attendu.** La nouvelle sortie contient `closure.json` et le rapport bilingue `report.md`.
Le schéma est `gar-stellar-diagnosis-closure-1`.
Le code `0` indique une livraison complète ; il peut conserver des refus scientifiques.
Le code `2` signale une erreur, une sortie incomplète ou un problème d’intégrité.

## 4. Volet B — chercher avant de comparer

Le moteur reçoit seulement les pixels, les identifiants et les secondes déclarées entre les poses.
Il ne reçoit ni nom de cible, région attendue, éphéméride ou en-tête de cible.
Une **éphéméride** est une table de positions prévues pour des dates choisies.
Les propositions sont sauvegardées avant la comparaison à la région déjà connue.
Les données ayant déjà été vues, cet essai reste exploratoire ; il ne constitue pas une validation aveugle.

Le moteur existant recherche des points mobiles, des formes diffuses et des traînées.
Une traînée peut aussi provenir d’un avion, d’un autre satellite ou d’un artefact.
L’addition décalée des images, appelée *shift-and-stack*, reste désactivée.
Les paramètres sont fixés avant l’essai ; aucun seuil ou profil n’est adapté au résultat.

Le mode exploratoire conserve les critères stricts et sa branche faible déjà existante.
Un recalage faible ne devient pas un contrôle strict réussi ou une précision absolue démontrée.
Les anciens refus stricts de T1-S1 restent inchangés.
Un profil indisponible ne devient jamais une recherche terminée avec zéro proposition.

3. Fabriquer les huit images fictives.

```powershell
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --make-demo local/demo-comete-t1
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et `local/demo-comete-t1/plan.json` existe.
La fabrique crée huit FITS fictifs de `512×512` pixels, avec `48` étoiles et une forme diffuse inventée.
`truth.json` conserve les réponses séparément ; le moteur ne lit pas ce fichier.
Aucune image personnelle ou référence externe n’est utilisée dans cette fabrication.

4. Exécuter l’essai fictif avec son plan identifié.

```powershell
$planComete = 'local/demo-comete-t1/plan.json'
$shaComete = (Get-FileHash $planComete -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --plan $planComete --expected-plan-sha $shaComete --output local/demo-comete-t1-resultat
$LASTEXITCODE
```

**Résultat attendu.** La sortie contient `trial.json`, `blind-result.json`, `region-comparison.json` et `report.md`.
Le schéma du rapport principal est `gar-local-comet-trial-1`.
`blind-result.json` conserve les propositions avant comparaison ; son nom ne rend pas le jeu déjà vu aveugle.
Le code `0` indique une livraison complète, même avec des refus scientifiques ; le code `2` signale une erreur ou sortie incomplète.

### Comprendre la comparaison après recherche

La région historique de la première pose garde un rayon de `160` pixels natifs.
L’exercice fictif utilise son propre rayon de `40` pixels, sans remplacer cette région historique.
Le plan réel exige `post_search_region_source`, lien et empreinte du document historique qui décrit sa région.
Cette preuve doit correspondre à la première copie sélectionnée ; elle ne fournit aucune cible au moteur.
L’exercice fictif peut omettre cette preuve réelle.
La région sert seulement à comparer les propositions après leur sauvegarde ; elle n’est pas donnée au détecteur.
Si un trajet comprend cette pose, la comparaison utilise son centre natif.
Sinon, une position calculée au temps initial est une extrapolation : une prévision hors des mesures disponibles.
Cette prévision ne devient pas une position effectivement mesurée dans la première pose.

Une région compatible peut contenir plusieurs propositions, un artefact ou une confusion.
La compatibilité ne confirme aucune identité, récupération naturelle qualifiée ou nouvelle découverte.
Une seule région ne fournit pas huit vérités de position indépendantes.
Les heures restent déclarées ; aucune vitesse angulaire, qualification UTC ou astrométrie absolue n’est déduite.

## 5. Lire les deux fiches et le résultat visible

5. Lire la fiche de clôture.

```powershell
Get-Content local/demo-cloture-t1-resultat/report.md
```

**À vérifier.** Distinguer « établi », « cohérent », « non retrouvé » et « non démontré ».
Un calcul cohérent ne prouve ni covariance valide, optimum atteint ou cause physique des refus.
Un optimum est ici un point où le modèle ne trouve plus d’amélioration locale selon ses conditions.

6. Lire le bilan de l’essai.

```powershell
Get-Content local/demo-comete-t1-resultat/report.md
```

**À vérifier.** Garder les profils indisponibles, propositions hors région, ambiguïtés et plafonds atteints.
Aucun candidat intéressant n’est garanti.

7. Ouvrir `raw-montage.png` dans la nouvelle sortie fictive.

**À vérifier.** Les huit époques brutes restent représentées, même si leur recalage est refusé.
Le GIF `raw.gif` présente les mêmes vues avec une cadence artificielle de `700` millisecondes.
La planche fixe reste disponible sans animation.

![Planche de huit images entièrement fictives : étoiles inventées et forme diffuse décalée entre les époques](images/comete-fictive-s36.png)

**Exemple entièrement fictif.** Les huit panneaux proviennent de la fabrique S36, sans photo Seestar ou étoile identifiée dans le ciel.
Le PNG est une copie exacte de `raw-montage.png`, sans retouche.
**Lire sans image.** Quatre rangées de deux vues montrent les époques `0` à `7`, dans l’ordre de lecture.
La forme diffuse plus large se décale légèrement vers la droite et le bas ; les points fins restent fixes dans cette fabrication.
Ce changement est inventé ; sa visibilité ne mesure pas les performances sur vos photos.

Les fichiers `aligned-montage.png` et `aligned.gif` existent seulement si tous les modèles permettent cet affichage.
Leur statut strict ou faible reste visible ; un modèle refusé n’est pas remplacé par un alignement forcé.
Chaque pose utilise ses percentiles `5` et `99.5` pour l’affichage.
Un percentile est une limite calculée selon le rang des valeurs triées.
Ce contraste varie par pose pour la lisibilité ; il ne mesure pas une variation physique de luminosité.
Les rendus ne changent pas les pixels fournis au moteur.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Copie modifiée ou empreinte différente | Garder le refus ; ne pas remplacer l’empreinte attendue |
| Tableau incohérent | Conserver l’erreur ; ne pas réparer les valeurs |
| Recalage faible | Lire sa limite ; ne pas l’étiqueter strict |
| Recalage refusé | Garder les vues brutes et la raison |
| Profil indisponible | Conserver cet état ; ne pas annoncer zéro détection |
| Plusieurs propositions dans la région | Garder l’ambiguïté ; ne pas choisir une identité favorable |
| Ressource insuffisante | Garder la trace et tout reçu final manquant |

Les nouveaux rapports et médias réels restent privés dans `local/` ; les illustrations publiques sont fictives.
Le [journal](../JOURNAL-CANDIDATS.md) conserve ses trois associations plausibles non confirmées de satellites connus et sa trace faible non identifiée.
Un essai de comète ne transforme pas ces anciennes hypothèses en découvertes.
Le [bilan S35](LECTURE-MEMOIRE-T1.md) conserve ses preuves ; ce chapitre ne répète pas sa récupération documentaire.

## 6. Bilan du 30 décembre 2026

**Vérifications logicielles terminées.** La copie propre passe `55` tests ; les deux parcours fictifs terminent avec le code `0`.
Les sources publiées au commit `ccb0b3a` restent figées pendant les essais.
Les revues internes séparées passent ; elles ne constituent pas une validation scientifique indépendante.

### Résultats fictifs vérifiés

| Vérification | Résultat conservé |
|---|---|
| Clôture | `4` cas cohérents : `2` refus et `2` admissions d’origine conservés |
| Propositions de recherche | `50` propositions sauvegardées avant comparaison |
| Comparaison régionale | `20` propositions compatibles, avec ambiguïté conservée |
| Comparaison aux réponses séparées | Au moins `1` trajet couvre les `8` centres avec un écart maximal de `3` pixels |
| Médias | `4` fichiers : planches brute et recalée, GIF brut et recalé |

Les réponses fictives sont comparées après le gel des propositions ; elles ne sont pas données au moteur.
Les GIF fictifs gardent `8` vues à `700` millisecondes chacune.
Les compatibilités multiples ne sont pas départagées pour annoncer une identité favorable.
Ces résultats décrivent l’exercice inventé ; ils ne prouvent pas les performances sur les photos réelles.
La planche publique ci-dessus est la copie intacte du résultat fictif, sans image personnelle.

### Clôture réelle : diagnostic comptable clos

Les nombres conservés sont cohérents avec leur règle historique ; les décisions et refus originaux restent conservés.
Cette vérification comptable termine le diagnostic prévu, sans nouvel ajustement.
Les options d’exécution non enregistrées restent non retrouvées.
La validité des incertitudes, l’optimum et la cause physique restent non démontrés.
Le rapport de clôture et ses preuves détaillées restent privés.

### Essai réel : achevé, avec recherches indisponibles

L’essai technique est achevé et revu ; le résultat de recherche reste partiel.
Les recherches de points et de formes diffuses sont indisponibles, faute de modèles de recalage admis par leurs contrôles.
Ces profils n’ont donc pas évalué leur aptitude à retrouver la comète sur ce jeu.
Cette indisponibilité ne prouve ni absence d’objet ni échec de récupération après une recherche exécutée.

Les vues brutes sont conservées pour lecture locale ; les vues recalées restent indisponibles.
Aucun mouvement de la comète n’est mesuré ou qualifié par ces vues.
Les contrôles d’intégrité et les gardes passent ; les nouvelles preuves et les nouveaux médias réels restent privés.
Les revues internes séparées confirment la livraison et ses limites, sans identification astronomique confirmée.

Les seuils, paramètres, moteurs et essais historiques restent inchangés.
Aucun réglage ou nouvel essai n’est effectué après le résultat.
Les refus CP28, PRF et des contrôles stricts restent conservés.
Aucune récupération naturelle qualifiée, nouvelle découverte ou réadmission d’une mesure n’est annoncée.


## 106. Lire la feuille de route et choisir la suite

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


## 107. Construire un recalage, puis le contrôler

[English version](en/RECALAGE-CONTROLE.md).

**But.** Construire un placement des images avec des étoiles d’apprentissage, puis le vérifier avec des témoins séparés.
Ce contrat REG-01 conserve les six critères historiques et fournit un arrêt explicite lorsque les conditions ne suffisent pas.
Il accompagne `0.17.0-alpha.42`, équivalent de paquet `0.17.0a42`.
**État : composant livré ; contrôle réel bloqué avant ajustement.** Aucun nouveau recalage réel ou succès de récupération de comète n’est annoncé.

Ce parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif n’est pas un niveau scolaire vérifié ou un essai enfant.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables, sans annonce de conformité globale.
Le [plan REG-01 du 1er janvier 2027](../ROADMAP.md#reg-01--contrat-de-recalage-contrôlé-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide de projet privé le 1er janvier 2027.
Aucun lien Drive privé ou contenu de ce guide n’est redistribué.

## 1. Comprendre le calque et les témoins

Imagine deux feuilles portant les mêmes points.
Un premier groupe aide à tourner et déplacer un calque pour superposer les feuilles.
Un autre groupe vérifie ensuite le placement, sans déplacer le calque pour améliorer son propre résultat.
Si ces témoins échouent, nous conservons le refus.

Un **recalage** place les étoiles de deux images dans un même repère.
Un **recalage rigide** utilise une rotation et un déplacement, sans étirer le calque.
Une **paire** associe deux positions supposées représenter la même étoile, dans l’image source et l’image de référence.
Un **identifiant** est une étiquette qui distingue une étoile déclarée dans chaque image.
Les paires d’**apprentissage** construisent le modèle ; les **témoins de contrôle** le vérifient ensuite.
Un **pixel natif** est une case de l’image d’origine, avant agrandissement pour regarder.

![Schéma conceptuel : paires fournies, apprentissage et témoins disjoints, modèle rigide puis contrôles et décision conservée](images/recalage-controle.svg)

**Lire sans image.** Les paires fournies sont vérifiées avant l’ajustement, puis séparées en apprentissage et témoins.
Seul l’apprentissage construit la rotation et le déplacement.
Le modèle et les témoins entrent ensuite dans les contrôles ; aucun témoin ne retourne dans l’ajustement.
La décision conserve un modèle contrôlé ou un refus expliqué.
Les nombres indiquent les conditions du contrat, pas un résultat mesuré sur des photos.
Le dessin est conceptuel, sans capture d’écran ou donnée d’observation.

## 2. Lire le contrat avant le calcul

| Champ | Contrat REG-01 |
|---|---|
| Objectif | Empêcher qu’un placement sans contrôles suffisants soit présenté comme utilisable |
| Livrable | Module distinct, tests fictifs, exemple reproductible et bilan des rapports conservés |
| Critère de fin | Six critères satisfaits, ou arrêt expliqué avant ajustement si une condition nécessaire échoue |
| Étapes | Vérifier les paires, séparer les rôles, ajuster, contrôler, conserver la décision |
| Responsable | Coordinateur pour le code, les essais et la publication ; agent documentaire pour ce guide |
| Dépendances | Paires fournies avec provenance et rôles déclarés avant calcul |

Le nouveau module `src/gar/controlled_registration.py` ne détecte pas les étoiles et ne les apparie pas automatiquement.
Il reçoit des paires déjà fournies ; leur identité physique reste une hypothèse à vérifier.
Il ne fabrique pas une vérité de position depuis le modèle qu’il évalue.
Les identifiants source et référence doivent être uniques ; apprentissage et témoins ne partagent aucune étoile déclarée.

Des étiquettes distinctes ne prouvent pas, à elles seules, l’indépendance physique des étoiles ou la justesse des correspondances.
La provenance des paires doit expliquer comment elles ont été obtenues.
Une paire issue du modèle évalué ne devient pas une vérité indépendante par simple changement d’étiquette.
Une image comparée à elle-même ne fournit pas un contrôle indépendant du recalage.

Avant l’ajustement, les positions doivent être finies et situées dans leurs deux images.
Une valeur finie est un nombre ordinaire, sans valeur infinie ou indéfinie.
Les points nécessaires à la géométrie ne doivent pas être tous alignés sur une seule droite.
Les témoins doivent être répartis dans l’image ; un petit groupe serré ne contrôle pas tout le champ.
Aucun témoin n’est retiré après son résultat et aucune variante n’est choisie grâce à ses erreurs.

## 3. Garder les six critères historiques

Un **résidu** est l’écart entre deux positions associées après recalage.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.
Les distances restent en pixels natifs ; elles ne donnent pas une précision absolue sur le ciel.
Une association est comptée si son écart reste dans le rayon historique de `3` pixels.
Les résidus de tous les témoins sont conservés, y compris hors de ce rayon.
Le comptage ne retire pas les mauvais témoins du calcul des erreurs.

| Critère | Limite conservée |
|---|---|
| Associations d’apprentissage dans le rayon historique | Au moins `20` |
| Associations de contrôle dans le rayon historique | Au moins `10` |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cases occupées dans la grille `3×3` | Au moins `6` |
| Quadrants occupés | Les `4` |

Une grille `3×3` partage l’image en neuf cases.
Les quadrants sont ses quatre grandes zones : haut gauche, haut droit, bas gauche et bas droit.
La couverture vérifie la répartition des témoins, sans remplacer les contrôles d’erreur.
Tous les critères restent nécessaires ; un petit résidu ne compense pas un manque de témoins.
Les détecteurs, seuils de luminosité, masques et moteurs historiques restent inchangés.

### Pourquoi compter avant d’ajuster ?

Le producteur est le programme qui enregistre la liste des détections.
Une détection est un point signalé par le détecteur, sans identité d’étoile automatiquement confirmée.
Les deux groupes disjoints demandent au moins `20 + 10 = 30` associations distinctes.
Si le catalogue complet du producteur contient moins de `30` détections, cette partition est impossible avec ses seules positions.
Atteindre `30` ne garantit pas les bonnes correspondances, la géométrie ou les erreurs admissibles.
Cette borne est une condition nécessaire, pas une qualification du modèle.
Le nouveau contrat conserve les minima des groupes, sans imposer l’ancienne fraction de répartition.
Un arrêt avant ajustement ne signifie pas qu’un nouveau modèle a été calculé puis refusé.

## 4. Refaire l’exemple entièrement fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
L’exemple utilise des positions inventées, sans photo Seestar, FITS ou catalogue externe.
Le script reste un exemple ; il ne constitue pas une nouvelle sous-commande de `gar`.
Choisir un dossier de sortie neuf sous `local/`, puis conserver les anciens essais.

1. Exécuter la démonstration fictive.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/controlled_registration_demo.py --output local/reg01-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` lorsque l’exemple est produit.
La sortie contient `result.json`, avec un cas accepté et des témoins perturbés entraînant un refus.
Les positions d’apprentissage restent identiques entre ces cas ; les témoins ne choisissent pas le modèle.
Le rapport global indique `input_kind: synthetic` ; chaque résultat suit le schéma `gar-controlled-registration-1`.
Ses cas sont `accepted` et `perturbed_controls`.
Les témoins du second cas sont décalés de `2` pixels, sans déplacer les positions d’apprentissage.

2. Lire les états et les métriques du rapport.

```powershell
Get-Content -LiteralPath local/reg01-demo/result.json
```


**À vérifier.** L’acceptation exige les six critères ; les témoins perturbés restent conservés avec leurs écarts.
Un refus expliqué est un résultat attendu dans cet exercice.
Le succès fictif ne qualifie pas l’identité des étoiles ou le recalage des photos réelles.
`model_usable` décrit l’acceptation conditionnelle ; `fit_performed` indique si l’ajustement a réellement eu lieu.
`criteria` conserve les limites ; `metrics` conserve les écarts et `gates` les six décisions.
Si l’arrêt précède l’ajustement, des métriques peuvent manquer ; leur absence n’est pas un zéro mesuré.

3. Conserver la sortie avant tout nouvel essai.

**À vérifier.** Une destination existante est refusée ; aucun ancien rapport n’est supprimé ou remplacé.
Utiliser un nouveau nom de dossier pour une autre démonstration autorisée.
Cette règle ne permet pas de répéter les essais réels après leur résultat pour choisir le meilleur cas.

## 5. Lire la portée du volet réel

Le volet réel relit seulement les effectifs des modèles S36 déjà conservés dans leurs rapports JSON.
JSON est un format texte qui organise les données par champs.
Les indices doivent former la partition complète et continue enregistrée par le producteur.
Continue signifie ici sans trou, depuis l’indice `0` jusqu’au dernier enregistrement.
Des listes arbitraires ne prouvent pas cette complétude ; la provenance doit l’établir.
Cette borne porte sur les détections enregistrées, pas sur toutes les étoiles du ciel.
Aucun nouveau FITS, catalogue, détecteur ou ajustement réel n’est nécessaire pour cette borne.
Les empreintes du rapport avant et après lecture vérifient qu’il reste intact.
Une empreinte est un code calculé depuis les octets d’un fichier.

Le bilan sépare borne nécessaire, modèle réellement mesuré et qualification.
Une identité de référence et une métrique manquante ne deviennent pas des contrôles réussis.
Les positions ne sont pas reconstruites depuis les anciens modèles pour inventer des témoins.
Les nouveaux détails réels restent privés ; seul leur statut général peut être publié après revue.
Cette mission ne lance ni COM-01, nouvelle lecture d’image de comète ou fouille d’archives.
Le [bilan S36](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) garde ses recherches indisponibles et ses vues brutes privées.

## 6. Dépanner sans modifier les critères

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Choisir un dossier neuf ; conserver la sortie précédente |
| Identifiant répété ou groupes mélangés | Garder le refus ; vérifier la provenance et les rôles avant un autre contrat |
| Position hors image ou non finie | Conserver l’erreur ; ne pas inventer une position valable |
| Témoins concentrés ou points alignés | Conserver le refus géométrique ; ne pas déclarer le champ contrôlé |
| Pas assez de détections | Garder l’arrêt nécessaire avant ajustement |
| Résidu trop grand | Garder le refus ; ne pas retirer un témoin après résultat |
| Identité de la paire inconnue | Conserver l’hypothèse ; ne pas annoncer une correspondance confirmée |
| Cas fictif accepté | Lire sa portée ; ne pas conclure à une récupération naturelle |

Aucune modification de seuil, nouveau profil faible ou réadmission historique n’est effectuée par ce guide.
Les [règles de la feuille de route](REVISION-ROADMAP.md) distinguent livraison, essai fictif, essai réel et qualification scientifique.
La présence de positions fournies ne prouve pas leur indépendance physique.

## 7. Bilan du 1er janvier 2027

**Composant livré ; contrôle réel bloqué avant ajustement.** Les `50` tests du nouveau composant et du recalage historique passent.
Ce bilan conserve la distinction entre positions fictives connues et identités de paires réelles à établir.

### Exemple fictif reproduit

`result.json` indique `input_kind: synthetic`.
Le cas `accepted` porte le statut `accepted_conditional_on_pairs` ; les six critères passent sous l’hypothèse des paires fournies.
Le cas `perturbed_controls` porte le statut `refused` après le décalage de `2` pixels des témoins.
Les matrices du modèle restent identiques entre les deux cas : les témoins n’ont pas participé à l’ajustement.
Tous leurs écarts restent conservés ; aucun mauvais témoin n’est masqué pour améliorer les statistiques.

Cette réussite vérifie le cas fictif et le refus attendu.
Elle ne prouve pas l’indépendance physique de paires fournies, une précision absolue ou une aptitude sur les photos réelles.

### Bilan réel limité aux effectifs conservés

Sous l’hypothèse de complétude du producteur, les effectifs enregistrés restent sous la borne nécessaire d’une partition `20 + 10`.
Le contrôle réel est donc bloqué avant tout nouvel ajustement ; aucun nouveau modèle réel n’est calculé.
Cette insuffisance d’effectif ne prouve pas une absence d’étoiles dans le ciel.
La référence est distinguée des poses à contrôler ; une comparaison à elle-même ne vaut pas contrôle indépendant.
Les métriques manquantes restent inconnues, sans être remplacées par des zéros.
Les effectifs détaillés, rapports et chemins réels restent privés ; le rapport d’entrée reste intact.

Aucun FITS n’a été relu pour ce bilan et les moteurs et seuils historiques restent inchangés.
COM-01 n’est pas exécuté ; la récupération naturelle de la comète reste bloquée et non qualifiée.
Le critère de livraison du contrat REG-01 est satisfait par le composant et l’arrêt documenté, sans qualification du recalage réel.

### Suite proposée, non exécutée

`REG-02` propose d’obtenir assez d’étoiles réellement mesurées, avec des positions qui ne sont pas fabriquées depuis le modèle évalué.
Son futur contrat conserve les moteurs et seuils historiques.
Cette proposition ne constitue ni nouvelle sélection exécutée, nouveau détecteur ou autorisation implicite de relancer COM-01.
Le [suivi courant](../ROADMAP.md) garde ses conditions et ses dépendances.


## 108. Mesurer des centres avec un fond de ciel local

[English version](en/SELECTION-ETOILES-LOCALES.md).

**But.** Mesurer des centres séparément dans chaque image, puis réserver des témoins avant tout modèle.
Le profil REG-02 utilise un fond et un bruit locaux, avec une comparaison historique conservée.
Il accompagne `0.17.0-alpha.43`, équivalent de paquet `0.17.0a43`.
**État : catalogues mesurés livrés ; référence insuffisante et recalage non qualifié.** Aucun appariement ou mouvement de comète n’est annoncé.

Le [plan REG-02 du 1er janvier 2027](../ROADMAP.md#reg-02--sélection-stellaire-locale-distincte-1er-janvier-2027) précède le code et les pixels réels.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce tutoriel vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) guident les deux langues.

## 1. Comprendre la nouvelle étape

Imagine une feuille dont un côté est plus éclairé que l’autre.
Un petit point se distingue différemment selon la lumière autour de lui.
Nous estimons donc le fond près de chaque région, avant de chercher les points.
Cela ne transforme pas automatiquement un point trouvé en étoile reconnue.

| Mot | Sens dans ce parcours |
|---|---|
| Pose | Image prise pendant une exposition |
| Pixel natif | Case de l’image d’origine, avant réduction ou agrandissement |
| Fond | Valeur estimée autour des sources lumineuses |
| Bruit | Variations utilisées pour mesurer le contraste d’un signal |
| Masque | Liste des cases exclues du calcul |
| Centre détecté | Position estimée pour une forme lumineuse ; son identité reste à établir |
| Catalogue | Liste des centres mesurés dans une image |
| Témoin | Centre réservé pour un futur contrôle, sans construire le futur modèle |

Une **paire** relie deux positions supposées représenter la même étoile dans deux images.
Cette étape produit des catalogues, pas de telles paires.
Un même indice peut désigner des étoiles différentes d’une image à l’autre.
Les positions ne sont pas fabriquées en transformant celles d’un ancien modèle.

![Schéma conceptuel du profil distinct : pixels masqués, fond et bruit locaux, détection au facteur conservé, centres natifs et témoins réservés](images/selection-etoiles-locales.svg)

**Lire sans image.** Chaque image est traitée séparément.
Les blocs de pixels sont réduits ; les cases invalides ou saturées sont exclues.
Le fond local est soustrait, puis le signal est divisé par le bruit local avant la détection.
Les centres reviennent en coordonnées natives ; un quart réparti est réservé avant tout modèle.
Les effectifs et la répartition donnent seulement une porte nécessaire pour la suite.
Le dessin est fictif et conceptuel ; il ne représente ni photo Seestar ou résultat réel.

## 2. Lire le contrat et ses limites

| Champ | Contrat REG-02 |
|---|---|
| Objectif | Mesurer des centres admissibles lorsque le fond varie |
| Livrable | Catalogues, comparaison historique, partition spatiale et bilan reproductible |
| Critère de fin | Positions reproductibles et porte d’effectif/répartition explicite, ou refus documenté |
| Étapes | Masquer, réduire, estimer fond et bruit, détecter, convertir les centres, réserver les témoins |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Copies sélectionnées et vérifiées ; paramètres fixés avant les pixels réels |

Le nouveau module `src/gar/local_star_selection.py` reste séparé du détecteur historique.
L’ancien profil est exécuté comme comparaison, sans modification ou réglage après résultat.
Le facteur de seuil `5` reste conservé.
La statistique du bruit change : ce même facteur ne garantit pas une sensibilité identique.
Une hausse du nombre de centres ne prouve ni de meilleures identités ni des paires utilisables.

Cette étape ne réalise aucun appariement automatique, recalage, trajet ou recherche de comète.
Elle ne qualifie ni l’heure UTC, l’astrométrie ou la photométrie.
L’astrométrie mesure les positions dans le ciel ; la photométrie mesure la luminosité.
Les catalogues et coordonnées réels restent privés.

## 3. Suivre la recette fixée

### Réduire et masquer

La moyenne de chaque bloc natif `2×2` donne une case réduite.
Un bloc est entièrement masqué dès qu’un de ses pixels est non fini ou atteint `65000`.
Le plan doit être `2D`, avec des côtés pairs d’au moins `128` pixels et au plus `20000000` pixels au total.
Une valeur non finie est infinie ou indéfinie ; elle ne devient pas un pixel valable grâce à une correction inventée.
Une case masquée ne compte pas comme une mesure nulle.

### Estimer le fond et le bruit locaux

`Background2D` estime un fond sur des mailles de `64×64` cases réduites.
Une maille est une région de calcul ; elle ne représente pas une nouvelle photo.
L’estimateur médian utilise le milieu des valeurs triées.
Un filtre médian `3×3` lisse les valeurs voisines de cette estimation.
Le sigma-clipping exclut les valeurs extrêmes de l’estimation : facteur `3`, avec au plus `5` passes.
Les mailles ayant plus de `10` % de cases masquées sont exclues selon la recette.
Une estimation non finie ou un bruit non positif reste masqué.
Ces opérations ne réécrivent pas le FITS d’origine.

La normalisation compare le signal au bruit autour de lui.
Cette formule explique le calcul ; elle n’est pas une commande du logiciel.

```text
signal_normalise = (image_reduite - fond_local) / bruit_local
```

Le détecteur DAO utilise ensuite le seuil `5` sur cette image normalisée.
DAO désigne ici le détecteur de sources ponctuelles utilisé par le projet.
Le contraste local ainsi mesuré ne constitue pas une luminosité physique calibrée.

### Garder les autres paramètres

| Paramètre | Valeur conservée |
|---|---|
| Réduction | Moyenne de blocs `2×2` |
| Saturation native | `65000` |
| FWHM initiale DAO | `2` cases réduites |
| Séparation de détection | `4` cases réduites |
| Marge | `10` pixels natifs |
| Isolement | `8` pixels natifs |
| Filtres de forme DAO | Mêmes valeurs par défaut |

La **FWHM** décrit la largeur d’une forme à la moitié de sa hauteur.
La conversion du centre réduit vers le centre natif suit `2×centre + 0.5` pour chaque axe.
Les unités et la réduction restent explicites ; un centre réduit n’est pas directement une coordonnée native.

## 4. Réserver les témoins avant le modèle

Les centres sont triés par flux normalisé, puis parcourus selon une règle déterministe de répartition spatiale.
Déterministe signifie que les mêmes entrées donnent le même choix.
Le flux normalisé sert au classement ; il ne constitue pas une magnitude calibrée.
Une magnitude est une manière d’exprimer la luminosité sur une échelle définie.

Pour un catalogue non vide, la règle réserve un quart des centres, arrondi vers le bas, avec au moins `1` centre.
Arrondir vers le bas garde seulement la partie entière ; un catalogue vide garde `0` témoin.
La réserve est fixée avant tout ajustement.
Elle parcourt les cellules d’une grille `3×3` et les quatre quadrants selon l’ordre fixé.
Les autres centres forment le groupe d’apprentissage potentiel.
Les identifiants et les rôles sont locaux à chaque image.
La sélection de deux catalogues ne prouve aucune correspondance entre leurs centres.

| Porte nécessaire | Limite conservée |
|---|---|
| Centres d’apprentissage | Au moins `20` |
| Centres de contrôle | Au moins `10` |
| Cases de contrôle occupées | Au moins `6` sur la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

La borne totale `20 + 10 = 30` reste nécessaire.
La partition fixe au quart doit aussi atteindre ses propres effectifs d’apprentissage et de contrôle.
Disposer de `30` centres ne garantit donc pas `10` témoins réservés.
Même si ces portes passent, il reste à établir les paires et à contrôler un futur modèle.
Les six critères du [recalage contrôlé](RECALAGE-CONTROLE.md) restent inchangés.
Aucun témoin n’est choisi après les erreurs d’un modèle ou retiré pour améliorer ses résultats.

## 5. Refaire la démonstration fictive

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Les données de cette démonstration sont inventées ; elles ne proviennent pas des photos personnelles.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens dossiers.

1. Fabriquer et mesurer l’exemple fictif.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/local_star_selection_demo.py --output local/reg02-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `report.json`.
Le rapport conserve les catalogues, leurs effectifs et leur partition.
Il permet de comparer le profil historique et la nouvelle méthode locale, sans garantir une hausse du nombre de centres.
Le rapport global indique `input_kind: synthetic`.
Le résultat `local` suit le schéma `gar-local-star-selection-1` ; `historical_selected` conserve la comparaison historique.
`historical_selected: null` signifie comparaison indisponible, pas zéro centre.
Les réponses `injected_truth_native` sont inventées ; elles ne sont pas données au sélecteur pendant la détection.

2. Lire le rapport de démonstration.

```powershell
Get-Content -LiteralPath local/reg02-demo/report.json
```

**À vérifier.** Distinguer centres mesurés, rôles réservés et porte nécessaire.
Une éligibilité ne signifie pas que des paires physiques sont prouvées ou qu’un recalage est déjà réussi.
Les résultats fictifs ne qualifient pas les copies réelles.

| Champ du résultat `local` | Sens |
|---|---|
| `detected` | Centres signalés avant les filtres de finitude, marge et isolement |
| `selected` | Centres conservés après ces filtres |
| `catalogue` | Identifiants locaux, positions natives et flux normalisés |
| `partition` | Indices d’apprentissage, indices de contrôle, couverture et portes |
| `partition.eligible_for_pairing` | Porte nécessaire d’effectif et de répartition |
| `partition.pair_identity_verified` | `false` : aucune identité commune entre images n’est vérifiée |
| `partition.registration_qualified` | `false` : aucun recalage n’est qualifié |


3. Conserver la sortie obtenue.

**À vérifier.** Une destination existante est refusée ; aucune sortie précédente n’est écrasée.
Utiliser un autre nom seulement pour un nouvel exercice autorisé, sans régler la méthode selon le meilleur résultat.

## 6. Comprendre le volet des copies locales

Seules les huit copies S36 déjà sélectionnées peuvent alimenter le volet réel.
Le manifeste conserve les chemins autorisés et les empreintes avant les pixels.
Une empreinte identifie les octets d’un fichier ; elle sert à vérifier son intégrité.
Les empreintes sont recontrôlées après traitement, sans modification des copies.
Aucun USB, autre FITS, parcours d’archives ou catalogue externe n’est utilisé.
Le nom de cible et la région de la comète ne sont pas fournis au détecteur.

Le chargement garde au plus un plan natif à la fois.
Le moniteur conserve le budget : `600` secondes, processus inférieur à `4` Gio et RAM libre supérieure à `1` Gio.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Le disque garde plus de `3` Gio libres, avec une provision de `512` Mio.
Une ressource insuffisante ou inconnue reste un refus ; la réserve n’est pas abaissée pour terminer.
Les sorties restent neuves sous `local/` ; les liens redirigeant vers d’autres emplacements sont refusés.
Si un traitement est interrompu, conserver le résultat partiel et toute preuve finale manquante.

Les catalogues privés sont mesurés indépendamment dans chaque image.
Cela ne démontre pas que leurs identifiants désignent les mêmes étoiles d’une pose à l’autre.
Aucune position n’est obtenue en transformant celle d’un modèle pour fabriquer sa propre vérité.
COM-01 et le traitement de toute l’archive ne sont pas exécutés par ce lot.

## 7. Dépanner sans changer la méthode

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Choisir une destination neuve ; conserver l’ancienne |
| Copie modifiée ou empreinte différente | Garder le refus ; ne pas remplacer l’empreinte attendue |
| Fond ou bruit invalide | Garder le masque ; ne pas inventer une estimation favorable |
| Maille trop masquée | Conserver son exclusion et le motif |
| Peu de témoins ou couverture insuffisante | Garder la porte refusée, même avec un catalogue plus grand |
| Plus de centres détectés | Vérifier la qualité et la portée ; ne pas conclure à une sensibilité identique |
| Identifiants similaires dans deux images | Garder les catalogues distincts ; ne pas inventer leur association |
| Ressource insuffisante | Garder l’arrêt et ses preuves ; ne pas abaisser la réserve |

Le [suivi du projet](../ROADMAP.md) sépare la livraison d’un composant et la qualification scientifique.
Le [bilan REG-01](RECALAGE-CONTROLE.md) conserve sa borne historique, sans la transformer en réussite réelle.
Les illustrations publiques sont fictives ; nouveaux détails et médias réels restent privés.

## 8. Bilan du 1er janvier 2027

**Catalogues mesurés livrés ; recalage non qualifié.** Les `72` tests ciblés passent.
Les moteurs historiques et les paramètres de la méthode restent inchangés pendant l’essai.
Le facteur `5` est conservé ; la statistique locale différente ne garantit pas une sensibilité identique au profil historique.

### Exemple entièrement fictif

`report.json` indique `input_kind: synthetic`.
La démonstration forte conserve `64` centres mesurés sur le fond inventé.
Sa partition contient `48` centres d’apprentissage et `16` témoins, avec `9` cellules et `4` quadrants occupés.
La porte nécessaire passe ; `pair_identity_verified` et `registration_qualified` restent `false`.
Aucune paire entre images ou transformation n’est déduite de cette éligibilité.

Dans ce cas, `historical_selected` vaut `null` parce que le profil global ne fournit pas de sélection admise.
Cette valeur conserve un refus ; elle ne signifie jamais zéro centre effectivement mesuré.
Un test négatif distinct avec des sources fictives plus faibles conserve sa porte insuffisante.
Les paramètres de la méthode réelle ne sont pas réglés pour transformer ce cas faible en réussite.
Ces résultats décrivent des données inventées, sans qualification de sensibilité ou identité sur le ciel réel.

### Bilan réel général

Les catalogues des copies autorisées sont mesurés et livrés en privé.
Le profil local retient davantage de centres dans chaque pose examinée ; la référence demeure insuffisante.
L’ensemble ne satisfait donc pas encore la porte nécessaire prévue pour la suite.
Une hausse des effectifs ne garantit ni de vraies associations ni les contrôles d’un modèle.

L’essai autorisé termine sous garde, avec intégrité des copies conservée.
Une erreur initiale de chemin du lanceur est conservée ; sa correction ne change aucun paramètre de la méthode.
Les effectifs précis, coordonnées, chemins, catalogues et nouvelles preuves réelles restent privés.
Aucun appariement, nouveau modèle de recalage, trajet ou récupération de comète n’est réalisé.
COM-01 n’est pas exécuté ; aucun contrôle positif naturel ou nouvelle découverte n’est annoncé.

Le contrat REG-02 livre la mesure et sa porte explicite, avec l’insuffisance conservée.
Une étape distincte devra établir assez de paires réellement vérifiées et contrôler leur modèle avant une recherche de comète qualifiée.
Cette étape future n’est pas exécutée par ce guide.


## 109. Apparier des catalogues, puis contrôler le modèle

[English version](en/APPARIER-CATALOGUES.md).

**But.** Choisir une référence avant les résultats, proposer des paires géométriques, puis contrôler un modèle conditionnel.
REG-03 utilise les centres déjà mesurés par REG-02, sans nouvelle lecture d’image.
Il accompagne `0.17.0-alpha.44`, équivalent de paquet `0.17.0a44`.
**État : paires conditionnelles livrées ; un modèle satisfait les six portes numériques, mais l’ensemble reste insuffisant.** COM-01 n’est pas exécuté.

Le [plan REG-03 du 1er janvier 2027](../ROADMAP.md#reg-03--référence-et-paires-mesurées-1er-janvier-2027) précède le code et l’essai réel.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Le parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre les triangles et les paires

Imagine deux feuilles de points dont une a tourné et glissé.
Un triangle garde les longueurs de ses côtés pendant ce mouvement rigide.
Ces formes peuvent aider à proposer quels points correspondent, sans prouver leur identité physique.

Un **catalogue** est une liste de centres déjà mesurés dans une image.
Une **paire** associe deux centres supposés représenter la même étoile dans deux catalogues.
La **référence** est le catalogue choisi comme repère de comparaison.
Une **époque** indique la place d’une pose dans la liste fournie ; elle ne qualifie pas son heure UTC.
Un **recalage rigide** utilise une rotation et un déplacement, sans changement d’échelle.
Un **pixel natif** est une case de l’image d’origine, avant réduction ou agrandissement.

Les coordonnées viennent des mesures de chaque image ; elles ne sont pas fabriquées depuis un modèle.
Les identifiants REG-02 sont locaux ; une étiquette identique dans deux images ne prouve pas une étoile commune.
La méthode ne lit aucun nouveau FITS et ne compare pas les centres à un catalogue céleste externe.

![Schéma conceptuel : référence fixée avant résultats, votes géométriques, paires uniques, dix témoins puis modèle et contrôle conditionnels](images/apparier-catalogues.svg)

**Lire sans image.** La référence est choisie avant d’essayer les appariements.
Les triangles des centres mesurés votent pour des paires ; seuls les maxima réciproques uniques sont retenus.
Les égalités restent ambiguës et exclues des paires retenues.
Une nouvelle partition réserve dix témoins, puis l’apprentissage seul construit le modèle.
Les témoins contrôlent ce modèle, mais leurs positions ont déjà participé à l’attribution géométrique.
Le résultat reste conditionnel aux paires, sans vérité stellaire indépendante ou absence de biais démontrée.
Le dessin est fictif et conceptuel ; il ne représente ni capture d’écran ou observation réelle.

## 2. Lire le contrat avant l’essai

| Champ | Contrat REG-03 |
|---|---|
| Objectif | Proposer des correspondances géométriques explicites, puis contrôler un modèle |
| Livrable | Référence fixée, paires tentatives, ambiguïtés et modèle conditionnel ou arrêt expliqué |
| Critère de fin | Résultat reproductible, six portes conservées et limites documentées |
| Étapes | Choisir la référence, voter, conserver les paires uniques, réserver les témoins, ajuster et contrôler |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02 scellés, avec positions natives mesurées et identifiants uniques |

Le nouveau module `src/gar/catalogue_pairing.py` reste séparé des moteurs historiques.
Les seuils, détecteurs et catalogues existants ne sont pas modifiés.
La nouvelle partition de REG-03 n’efface pas la partition au quart enregistrée par REG-02.
Les anciens refus conservent leur portée ; la nouvelle référence ne les réécrit pas.

### Choisir la référence une seule fois

Un catalogue candidat doit permettre au moins `20` centres d’apprentissage et exactement `10` contrôles répartis.
La répartition exige au moins `6` cellules occupées sur la grille `3×3` et les `4` quadrants.
Parmi les candidats éligibles, le plus grand catalogue est retenu.
Une égalité d’effectif est départagée par l’ordre d’époque.
Ce choix ne regarde pas les succès d’appariement ou les résidus des modèles futurs.

Si aucune référence n’est éligible, le lot s’arrête.
Si la référence choisie conduit à un échec ultérieur, elle n’est pas remplacée pour obtenir un meilleur résultat.
Une condition d’éligibilité ne prouve ni de vraies correspondances ni un modèle contrôlé.

## 3. Voter avec les triangles, avant le modèle

Les fonctions historiques `triangles` sont réutilisées avec leurs paramètres conservés.
Au plus les `80` premiers centres de chaque catalogue sont examinés, dans l’ordre de flux déjà enregistré.
Un **sommet** est un point du triangle ; un **descripteur** résume ici ses longueurs de côtés.
Ces longueurs restent inchangées par une rotation ou un déplacement rigide.
Le descripteur range les trois longueurs dans une liste de nombres.

La distance entre les deux listes de longueurs doit rester au plus `2` pixels, avec la même orientation.
Ce nombre ne mesure pas la séparation entre les étoiles.
Cette tolérance compare les triangles ; elle n’est pas un résidu du futur recalage.
Les candidats sont triés par distance puis indices ; au plus `1000` triangles compatibles contribuent aux votes.
Ces plafonds limitent la recherche ; ils ne signifient pas que tout le catalogue a été apparié.
Chaque triangle compatible soutient ses associations de sommets.

### Garder seulement les maxima mutuels uniques

Un **vote** est un soutien apporté à une association proposée.
Pour un centre source, le meilleur centre de référence doit avoir un nombre de votes maximal unique.
Ce centre de référence doit aussi choisir uniquement ce même centre source.
« Mutuel » signifie ici que le choix est réciproque.
Une égalité dans l’un des deux sens reste une ambiguïté ; elle n’est pas tranchée après lecture des résidus.
Les indices source ambigus restent conservés dans le rapport.

Aucun modèle ajusté ne choisit ces paires.
Une ressemblance géométrique peut néanmoins produire une association incorrecte ou dépendante des choix de sélection.
La méthode conserve donc le terme « paire tentative », sans annoncer une identité confirmée.

## 4. Réserver dix témoins, puis ajuster

La partition REG-03 est construite sur les paires retenues, avant l’ajustement.
Elle réserve exactement `10` témoins lorsque les effectifs et la répartition le permettent.
Les autres paires servent à l’apprentissage, avec au moins `20` associations requises.
La règle parcourt les quadrants et privilégie les cellules pas encore visitées, selon l’ordre déterministe fixé.
Déterministe signifie que les mêmes entrées donnent le même choix.

La **grille** partage l’image en `3×3` cellules.
Les **quadrants** sont les quatre grandes zones : haut gauche, haut droit, bas gauche et bas droit.
La répartition des témoins doit encore satisfaire les portes spatiales ; dix points serrés ne contrôlent pas tout le champ.
Les groupes d’apprentissage et de contrôle restent disjoints pour le calcul du modèle.
Aucun témoin n’est retiré après son erreur et aucune variante n’est choisie grâce à son résultat.

Le groupe d’apprentissage seul fournit rotation et déplacement à `fit_controlled`, sans modifier sa recette.
Le **résidu** mesure ensuite l’écart entre deux positions associées après transformation.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.
Tous les témoins restent dans les statistiques d’erreur, même si un écart dépasse le rayon d’association.

| Porte conservée | Limite |
|---|---|
| Associations d’apprentissage | Au moins `20` dans le rayon historique de `3` pixels |
| Associations de contrôle | Au moins `10` dans ce rayon |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cellules de contrôle occupées | Au moins `6` sur la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

Les limites de triangles et le rayon d’association ne remplacent pas les portes d’erreur.
Si une porte nécessaire échoue avant l’ajustement, aucun modèle n’est calculé pour cette époque.
La référence conserve une identité de repère ; elle n’est pas un contrôle mesuré contre elle-même.
Les métriques absentes restent inconnues, sans être remplacées par zéro.

| État d’époque | Lecture |
|---|---|
| `reference_identity_not_a_control` | Référence de repère, sans contrôle mesuré contre elle-même |
| `blocked_catalogue_count` | Effectif insuffisant avant appariement, sans modèle calculé |
| `blocked_paired_count_or_coverage` | Paires ou couverture insuffisantes avant ajustement |
| `accepted_conditional_on_pairs` | Six portes numériques satisfaites sous l’hypothèse des paires |
| `refused` | Modèle ajusté, mais contrôle refusé ; erreurs conservées |

### Comprendre la limite des témoins

Les positions des témoins ont participé à l’attribution géométrique des paires.
Elles ne participent pas à l’ajustement de la rotation et du déplacement.
Ces deux faits ne doivent pas être confondus.
Un **biais de sélection** est un effet du choix des données sur le bilan obtenu.
Cette procédure ne démontre ni vérité stellaire indépendante ni estimation sans biais de sélection.
L’acceptation reste conditionnelle aux paires fournies ; elle ne qualifie pas une précision absolue ou l’identité astronomique.

## 5. Refaire l’atelier entièrement fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Le script fabrique des catalogues inventés, sans FITS, télescope ou catalogue externe.
Il reste un exemple, pas une sous-commande de `gar`.
Choisir une sortie neuve sous `local/` et conserver les anciens essais.

1. Fabriquer les catalogues fictifs et enregistrer les propositions.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_demo.py --output local/reg03-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `predictions.json` puis `truth.json`.
`predictions.json` conserve le schéma `gar-catalogue-pairing-1`.
Les vrais identifiants fictifs ne sont pas donnés à l’apparieur ; les réponses sont conservées séparément après les propositions.
Le jeu réservé irrégulier permet une comparaison ultérieure, sans prétendre à une observation réelle.

2. Lire les propositions et leurs états.

```powershell
Get-Content -LiteralPath local/reg03-demo/predictions.json
```

**À vérifier.** Lire chaque époque ; un état global terminé ne transforme pas tous les modèles en succès.
Une sortie existante est refusée, sans suppression ou remplacement d’un ancien résultat.

| Champ | Lecture |
|---|---|
| `reference_epoch` | Référence choisie avant les appariements |
| `capacity` | Effectifs et répartition évalués avant le choix de référence |
| `epochs` | Paires, ambiguïtés, partition et état de chaque époque |
| `independent_identity_validation` | `false` : aucune vérité d’identité indépendante n’est établie |
| `controls_participate_in_assignment` | `true` : les témoins participent à l’attribution géométrique |
| `controls_participate_in_fit` | `false` : les témoins ne construisent pas le modèle ajusté |
| `COM01_gate_passed` | `false` : cette sortie ne lance ni ne qualifie une recherche de comète |

3. Comparer aux réponses seulement après conservation des propositions.

**À vérifier.** La comparaison fictive distingue bonnes paires, erreurs et ambiguïtés, sans corriger ensuite les propositions pour réussir.
Le bilan final ci-dessous conserve les résultats fictifs et la portée réelle conditionnelle.

## 6. Garder le réel exploratoire et privé

Le volet réel relit seulement les catalogues REG-02 déjà mesurés et scellés dans leurs JSON.
JSON est un format texte qui organise des données par champs.
Les empreintes avant et après lecture vérifient que le rapport reste intact.
Une empreinte identifie les octets d’un fichier pour en contrôler l’intégrité.
Les liens, sorties existantes et chemins hors périmètre sont refusés.
Aucun FITS, USB, nouveau détecteur ou catalogue externe n’est nécessaire pour cet essai.

La garde conserve `600` secondes, une mémoire de processus inférieure à `4` Gio et une RAM libre supérieure à `1` Gio.
Le disque conserve plus de `3` Gio libres.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; un reçu final manquant reste signalé.

Les catalogues réels ont déjà été vus : leur appariement reste exploratoire, sans qualification réservée indépendante.
Le rapport conserve les candidats ambigus, les refus, l’identité de référence et les métriques manquantes.
Les effectifs détaillés, coordonnées, paires et rapports réels restent privés ; seul le statut général sera publié après revue.
Aucun pixel n’est recalé pour fabriquer une nouvelle image dans cette mission.
Aucun trajet, mesure de comète, recherche COM-01 ou fouille générale n’est réalisé.
Les [limites REG-01](RECALAGE-CONTROLE.md) et la [partition REG-02](SELECTION-ETOILES-LOCALES.md) restent conservées.

## 7. Dépanner sans choisir le meilleur résultat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Aucune référence éligible | Garder l’arrêt ; ne pas inventer une référence utilisable |
| Référence choisie puis échec | Conserver ce choix ; ne pas essayer une référence de secours après résultat |
| Maximum de votes ex æquo | Garder l’ambiguïté ; ne pas trancher grâce au futur modèle |
| Trop peu de paires ou couverture insuffisante | Garder le refus avant ajustement |
| Résidus de contrôle trop grands | Conserver le refus ; ne pas retirer les témoins défavorables |
| Identité de référence | La lire comme repère, sans contrôle indépendant contre elle-même |
| Modèle accepté conditionnellement | Conserver la limite des paires et le biais de sélection possible |
| Sortie déjà présente | Choisir un dossier neuf pour un autre exercice autorisé |
| Une métrique manque | Garder « inconnu » ; ne pas écrire zéro |

Les illustrations publiques sont fictives, avec descriptions textuelles ; aucune vue réelle nouvelle n’est publiée.
Les [règles de la feuille de route](REVISION-ROADMAP.md) distinguent livraison, essai et qualification scientifique.

## 8. Bilan du 1er janvier 2027

**Paires conditionnelles livrées ; ensemble encore insuffisant.** Les `72` tests ciblés passent.
Les sources publiées au commit `279c30c` restent figées pendant les calculs.
Les cas vérifiés couvrent notamment distracteurs, champs sans rapport, égalités de votes, absence de référence de secours et entrées invalides.
Un distracteur est un point supplémentaire qui ne correspond pas à la source attendue.

### Exemple entièrement fictif

Les propositions sont conservées dans `predictions.json` avant les réponses séparées de `truth.json`.
La comparaison retrouve `59` paires exactes sur `60` correspondances fictives attendues.
Le manque est conservé ; aucune retouche n’ajoute la paire absente pour améliorer le résultat.
Une comparaison non référentielle satisfait les six portes et porte le statut `accepted_conditional_on_pairs`.
L’identité de référence reste distincte de ce modèle contrôlé.

Ces résultats vérifient cet exemple inventé ; ils ne confirment aucune identité stellaire sur des observations réelles.
Les témoins ont participé à l’attribution géométrique, mais pas à l’ajustement du modèle.
Le contrôle reste conditionnel aux paires ; l’absence de biais de sélection n’est pas démontrée.

### Bilan réel général

La référence est choisie par la règle fixée, sans recherche d’une référence donnant le meilleur résultat.
Un modèle conditionnel entre poses satisfait les six portes numériques historiques conservées.
L’ensemble reste insuffisant ; d’autres comparaisons restent refusées pour effectifs ou paires insuffisants.
Aucune métrique manquante ou identité de référence n’est présentée comme un contrôle réussi.

Les identités physiques ne sont pas vérifiées indépendamment et les témoins participent à l’attribution, sans participer à l’ajustement.
L’acceptation numérique ne qualifie ni précision absolue, horloge, estimation sans biais ou récupération naturelle.
L’essai utilise seulement les JSON, sous garde, avec entrées et moteurs historiques préservés.
Les effectifs précis, époques, coordonnées, matrices, paires et rapports réels restent privés.
Aucun FITS, USB ou réseau d’analyse n’est utilisé.

COM-01 n’est pas exécuté et aucun trajet ou mouvement de comète n’est mesuré.
Le contrat REG-03 livre ses paires et contrôles conditionnels, avec refus et limites conservés.
Une étape scientifique distincte reste nécessaire avant toute récupération naturelle qualifiée.


## 110. Comprendre les votes et comparer les triangles compatibles

[English version](en/VOTES-TRIANGLES-COMPATIBLES.md).

**But.** Retrouver les décisions des votes REG-03, puis comparer une variante distincte sans forcer de correspondance.
REG-04 relit des catalogues et matrices déjà conservés ; aucun nouveau centre n’est mesuré.
Il accompagne `0.17.0-alpha.45`, équivalent de paquet `0.17.0a45`.
**État : audit exact livré ; variante sans gain, modèle conditionnel et refus conservés.** Le budget de candidats est atteint ; COM-01 n’est pas exécuté.

Le [plan REG-04 du 1er janvier 2027](../ROADMAP.md#reg-04--votes-manquants-et-triangles-compatibles-1er-janvier-2027) précède le code et l’essai.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité globale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre ce qui change

Imagine une liste de propositions avec des points de soutien, appelés votes.
Une proposition peut manquer parce qu’elle n’a aucun soutien, parce que plusieurs choix sont égaux ou parce qu’ils ne sont pas réciproques.
Nous expliquons d’abord ces décisions, sans changer l’ancien résultat.
Nous comparons ensuite une nouvelle façon de réunir les votes, dans un rapport séparé.

Un **catalogue** liste les centres mesurés dans une image.
Une **paire** relie deux centres supposés représenter la même étoile dans deux images.
Un **vote** soutient une telle association proposée.
Une **matrice de votes** est un tableau : une ligne par centre source et une colonne par centre de référence.
Un **maximum** est le plus grand nombre examiné ; « unique » signifie qu’il n’est pas partagé par plusieurs choix.
Un choix **mutuel** est réciproque : chacun des deux centres choisit uniquement l’autre.

![Schéma fictif : lire une matrice de votes, distinguer cinq décisions et comparer une variante conservant le plafond global](images/votes-triangles-compatibles.svg)

**Lire sans image.** La matrice inventée montre zéro soutien, égalité de ligne, égalité de colonne, non-réciprocité et paires retenues.
Les nombres sont des votes fictifs, pas un décompte d’étoiles observées.
L’audit conserve la règle des maxima mutuels uniques.
La variante examine tous les voisins compatibles comme candidats, puis garde au plus mille correspondances de triangles par comparaison.
Les mêmes catalogues, référence et portes sont conservés ; gains et régressions restent visibles.
Le dessin ne représente ni capture d’écran ou résultat réel.

## 2. Lire le contrat

| Champ | Contrat REG-04 |
|---|---|
| Objectif | Expliquer les paires manquantes et comparer une nouvelle règle de collecte des votes |
| Livrable | Audit exact, variante distincte, résultats complets et modèle conditionnel ou refus expliqué |
| Critère de fin | Décisions REG-03 reproduites, témoin fictif vérifié et tous les résultats conservés |
| Étapes | Auditer les matrices, tester le fictif, comparer les variantes, conserver chaque bilan |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02 et résultats REG-03 scellés, sans nouvelle lecture de pixels |

Une amélioration n’est pas exigée pour terminer l’essai.
Un gain, une régression et une indisponibilité sont tous des résultats à conserver.
Le nouveau module `src/gar/catalogue_pairing_all.py` ne remplace pas les anciens moteurs ou leurs rapports.
Aucun seuil, centre mesuré, choix de référence ou résultat historique n’est réécrit.

## 3. Auditer la matrice sauvegardée

L’audit recalcule seulement les maxima depuis les votes enregistrés.
Il doit retrouver exactement les paires et ambiguïtés REG-03, sans nouvel ajustement de l’ancien modèle.
Une différence bloque la comparaison et reste explicite ; elle ne devient pas une nouvelle interprétation favorable.

| Classe | Lecture simple |
|---|---|
| Aucun vote (`no_vote`) | Aucun soutien positif dans la ligne conservée |
| Égalité de ligne (`row_tie`) | Plusieurs colonnes partagent le maximum de cette ligne |
| Égalité de colonne (`column_tie`) | Plusieurs lignes partagent le maximum de la colonne candidate |
| Non-réciprocité (`non_mutual`) | Le centre choisi préfère uniquement un autre centre source |
| Paire retenue (`retained_pair`) | Les maxima sont positifs, uniques et réciproques |

Une matrice absente ne devient pas une ligne de zéros.
Une ligne de zéros parle seulement des votes retenus, pas de tous les triangles possibles.
La référence, un catalogue trop petit et un centre hors du plafond de `80` restent distingués.
Un centre non examiné n’est pas un centre examiné sans vote.
L’absence de soutien géométrique ne prouve pas une absence d’étoile dans le ciel.

### Lire un exemple entièrement fictif

Les lettres `A` à `D` désignent des centres de référence inventés.

| Source | A | B | C | D | Lecture |
|---|---:|---:|---:|---:|---|
| S0 | 0 | 0 | 0 | 0 | Aucun vote |
| S1 | 5 | 5 | 0 | 0 | Égalité de ligne (`row_tie`) |
| S2 | 8 | 0 | 0 | 0 | Égalité de colonne avec S3 |
| S3 | 8 | 0 | 0 | 0 | Égalité de colonne avec S2 |
| S4 | 0 | 6 | 0 | 0 | B préfère S5 : choix non réciproque |
| S5 | 0 | 9 | 0 | 0 | Paire avec B |
| S6 | 0 | 0 | 7 | 0 | Paire avec C |

Le plus grand nombre d’une ligne ne suffit donc pas.
Pour S4, le choix B paraît meilleur dans sa ligne, mais B préfère S5.
Pour S2 et S3, le maximum partagé interdit de choisir arbitrairement l’un des deux.
Ce tableau explique la règle ; il ne constitue pas une observation ou une vérité d’identité physique.

## 4. Comparer deux collectes de triangles

Un **sommet** est un point du triangle.
Le **descripteur** range les trois longueurs de côtés dans une liste de nombres.
Une rotation ou un déplacement rigide conserve ces longueurs.
La tolérance compare les deux listes de longueurs, pas la séparation entre étoiles ou les résidus d’un modèle.

| Élément | REG-03 conservé | Variante REG-04 |
|---|---|---|
| Voisins examinés | Un seul plus proche triangle de référence par triangle source | Tous les voisins compatibles comme candidats |
| Écart des trois longueurs | Au plus `2` pixels | Même limite |
| Orientation | Correspondante | Même condition |
| Centres considérés | Au plus les `80` premiers, ordre de flux conservé | Même plafond et même ordre |
| Correspondances de triangles retenues | Au plus `1000` au total par comparaison | Même plafond total |
| Choix des paires | Maxima mutuels uniques, égalités refusées | Règle inchangée |

« Tous compatibles » décrit les candidats examinés, pas un nombre illimité de votes conservés.
La variante trie par écart, puis par indices source et référence.
Elle garde les `1000` meilleurs candidats au total pour la comparaison, jamais `1000` par triangle source.
Un **tas** est ici une structure qui conserve cette sélection limitée pendant le calcul.
Lorsqu’un meilleur candidat arrive, le moins bon candidat retenu peut être remplacé selon la règle fixée.
Le programme ne construit pas la liste cartésienne complète de toutes les combinaisons.

Le tas borne cette sélection, pas toutes les allocations du programme.
La durée du calcul reste surveillée séparément.
Plus de voisins candidats ne garantit ni plus de paires correctes ni un meilleur modèle.
La référence REG-03 reste fixée ; aucun repli ne choisit celle qui donne le meilleur résultat.
Chaque profil garde son rapport complet ; aucun panachage ne fabrique après coup un lot présenté comme meilleur.

## 5. Conserver les témoins et les portes

Les paires peuvent différer entre profils ; leurs partitions et modèles sont donc sauvegardés séparément.
Les anciennes partitions REG-03 restent intactes.
La même règle réserve exactement `10` témoins spatiaux avant un seul ajustement.
Les autres paires servent à l’apprentissage, avec au moins `20` associations nécessaires.
Aucun témoin n’est retiré après examen de son résidu et aucune variante ne choisit ses témoins grâce aux erreurs.

Un **résidu** est l’écart entre deux positions associées après transformation.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.

| Porte numérique conservée | Limite |
|---|---|
| Associations d’apprentissage | Au moins `20` dans le rayon historique de `3` pixels |
| Associations de contrôle | Au moins `10` dans ce rayon |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cellules de contrôle occupées | Au moins `6` dans la grille `3×3` |
| Quadrants de contrôle occupés | Les `4` |

Le pixel natif est une case de l’image d’origine ; aucun nouveau pixel n’est lu dans ce lot.
L’apprentissage seul ajuste rotation et déplacement ; tous les témoins restent dans les statistiques d’erreur.
Les positions des témoins ont toutefois participé à l’attribution géométrique des paires.
Le contrôle reste conditionnel aux paires, sans vérité d’identité indépendante ou absence de biais démontrée.
Un **biais de sélection** est un effet du choix des données sur le bilan obtenu.
Une identité de référence ou une métrique manquante ne devient pas un contrôle réussi.
Les [limites de REG-03](APPARIER-CATALOGUES.md) restent applicables.

## 6. Refaire l’atelier fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
Le script fabrique une nouvelle géométrie fictive irrégulière, avec des points supplémentaires sans correspondance attendue.
Ces points supplémentaires sont appelés distracteurs.
Les vraies identités fictives ne sont pas fournies à l’apparieur.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens essais.

1. Fabriquer les catalogues fictifs et enregistrer les propositions.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/catalogue_pairing_all_demo.py --output local/reg04-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et la sortie contient `baseline.json`, `predictions.json`, puis `truth.json`.
Le fichier de propositions suit le schéma `gar-catalogue-pairing-all-1`.
Le cas REG-03 fictif est fabriqué pour la comparaison ; il ne rejoue pas les données réelles.
Une destination existante est refusée ; aucun ancien résultat n’est écrasé.

2. Lire le rapport d’audit et de comparaison.

```powershell
Get-Content -LiteralPath local/reg04-demo/predictions.json
```

**À vérifier.** Distinguer audit des anciennes décisions, nouveau profil et comparaison aux réponses.
Les réponses sont comparées après conservation des propositions, sans modifier ensuite les paires pour réussir.
Le bilan final conserve les résultats des deux profils, y compris une absence de gain.

| Champ ou état | Lecture |
|---|---|
| `reference_epoch` | Référence REG-03 conservée, sans repli |
| `baseline_audit` | Décisions reproduites depuis les anciennes matrices |
| `matrix_not_saved` | Matrice non enregistrée ; lire `original_status`, sans inventer des zéros |
| `vote_decisions_reproduced` | Paires et ambiguïtés sauvegardées retrouvées exactement |
| `assignment.compatible_edges_seen` | Correspondances de triangles compatibles examinées |
| `assignment.triangles_used` | Correspondances retenues pour les votes, au plus `1000` |
| `assignment.cap_hit` | Plus de candidats compatibles vus que le plafond conservé |
| `comparison` | Anciens et nouveaux états, nombres de paires et possibilités d’utiliser le modèle |
| `COM01_gate_passed` | `false` : aucune recherche de comète qualifiée par ce rapport |

`triangles_used` compte des correspondances de triangles, pas des étoiles.
Un état global terminé ne transforme pas tous les modèles en succès.


## 7. Garder le réel borné et exploratoire

Le volet réel lit seulement les deux rapports JSON scellés de REG-02 et REG-03.
JSON est un format texte qui organise les données par champs.
Chaque entrée est limitée à `4` Mio ; les empreintes avant et après lecture vérifient leur intégrité.
Une empreinte identifie les octets d’un fichier.
Aucun FITS, USB, nouveau catalogue externe, nouveau centre ou réseau d’analyse n’est utilisé.
Les chemins privés, matrices, coordonnées et effectifs détaillés restent hors de GitHub.

Les sorties restent neuves sous `local/` ; les liens sont refusés.
La garde conserve `600` secondes, un processus inférieur à `4` Gio, plus de `1` Gio de RAM libre et `3` Gio de disque libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; un reçu final manquant reste explicitement manquant.

Les données réelles ont déjà été vues ; cet essai reste exploratoire, sans validation réservée indépendante.
Tous les gains, refus et régressions sont conservés, sans choisir une référence ou un résultat après coup.
Aucun recalage de pixels, trajet, mesure de comète ou traitement COM-01 n’est exécuté.
Une réussite numérique éventuelle ne devient pas une qualification d’identité, d’horloge ou d’astrométrie absolue.

## 8. Dépanner sans forcer les paires

| Symptôme | Action et résultat à vérifier |
|---|---|
| Matrice absente | Conserver l’absence ; ne pas écrire des votes nuls |
| Audit différent du résultat REG-03 | Garder l’incohérence ; ne pas remplacer l’ancienne décision |
| Centre au-delà du plafond | Le garder comme non examiné, pas sans vote |
| Égalité au maximum | Garder l’ambiguïté ; ne pas choisir arbitrairement |
| Moins de paires ou modèle refusé | Conserver la régression et ses limites |
| Plus de paires | Vérifier erreurs et portée ; ne pas annoncer une meilleure identité |
| Ressource insuffisante | Garder l’arrêt ; ne pas abaisser la réserve |
| Sortie existante | Choisir un dossier neuf pour un autre exercice autorisé |

Les illustrations publiques sont fictives, accompagnées de descriptions textuelles.
Le [suivi du projet](../ROADMAP.md) conserve la priorité scientifique et les conditions des étapes suivantes.

## 9. Bilan du 1er janvier 2027

**Audit exact livré ; variante sans gain, budget de candidats atteint.** Les `99` tests ciblés passent.
Les sources publiées au commit `1d9615b` restent figées pendant les calculs.
Les tests couvrent notamment second voisin compatible, orientation, plafond déterministe, audit incohérent refusé et régression conservée sans repli.

### Nouvelle démonstration entièrement fictive

Le jeu comporte `58` correspondances fictives attendues et `5` distracteurs par catalogue.
Les deux méthodes conservent chacune `58` paires exactes et une acceptation conditionnelle.
La comparaison porte sur le même nouveau jeu pour les deux profils.
Aucun gain fictif n’est annoncé.
Les propositions sont enregistrées avant les réponses séparées ; aucune paire n’est corrigée après comparaison pour améliorer le résultat.

Cette réussite décrit l’exercice inventé, sans vérité stellaire indépendante sur les observations réelles.
Les témoins participent à l’attribution géométrique, pas à l’ajustement du modèle.
La portée reste conditionnelle aux paires ; l’absence de biais de sélection n’est pas démontrée.

### Bilan réel général

L’audit retrouve exactement les décisions de votes REG-03 sauvegardées.
La variante ne produit aucun gain ou régression de paires et de statut.
Les mêmes paires, partitions, modèle conditionnel antérieur et refus restent conservés.
Des matrices de votes différentes peuvent conserver les mêmes maxima mutuels et donc les mêmes paires.

Le budget de candidats est atteint ; des triangles compatibles supplémentaires ne participent pas aux votes retenus.
Un centre catalogué sans vote retenu n’est pas une étoile absente.
Géométrie, filtres et budget sont des explications possibles, pas des causes démontrées ici.
Le résultat ne permet pas d’attribuer automatiquement le manque à une seule de ces hypothèses.

L’essai termine sous garde, sur les JSON seulement, avec entrées intactes.
Les effectifs précis, époques, coordonnées, matrices, paires et nouveaux rapports réels restent privés.
Aucun FITS, USB, réseau d’analyse, nouveau centre ou traitement COM-01 n’est utilisé.
Aucune nouvelle récupération naturelle, identité physique indépendante ou précision absolue n’est annoncée.

### Suite proposée, non exécutée

`REG-05` est proposé pour tracer le budget avant toute décision de changement de répartition.
Aucune nouvelle répartition, méthode supplémentaire ou augmentation de plafond n’est exécutée dans ce lot.
Le [suivi courant](../ROADMAP.md) conserve les futurs contrats et leurs critères.


## 111. Tracer le soutien avant et après le plafond

[English version](en/TRACER-BUDGET-TRIANGLES.md).

**But.** Distinguer le manque de compatibilité et le soutien perdu au plafond, sans nouvelle paire ou nouveau modèle.
REG-05 relit les catalogues et résultats conservés ; il doit reproduire exactement les votes REG-04 avant toute conclusion.
Il accompagne `0.17.0-alpha.46`, équivalent de paquet `0.17.0a46`.
**État : trace exacte livrée, sans nouvelle paire ou modèle.**
Le plafond joue un rôle pour certains centres, sans expliquer tous les manques ; COM-01 reste non exécuté.

Le [plan REG-05 du 1er janvier 2027](../ROADMAP.md#reg-05--tracer-le-soutien-avant-et-après-plafond-1er-janvier-2027) précède le code et l’essai réel.
Le coordinateur a relu le guide de projet privé ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Le parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif ne constitue pas un niveau scolaire vérifié, un essai enfant ou une conformité générale d’accessibilité.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables.

## 1. Comprendre le soutien retenu

Imagine des propositions rangées avant de choisir celles qui tiennent dans une boîte limitée.
Une proposition peut être compatible, mais ne pas être conservée lorsque la boîte est pleine.
Nous suivons donc les nombres avant et après cette sélection, sans changer la taille de la boîte.

Un **catalogue** liste les centres déjà mesurés dans une image.
Une **correspondance de triangles** associe deux triangles compatibles, un dans chaque catalogue.
Un **soutien** indique qu’une telle correspondance implique un centre.
Un même centre peut recevoir plusieurs soutiens ; ces nombres ne comptent pas des étoiles distinctes.
Le **plafond** limite les correspondances de triangles conservées pour les votes.
La **trace** décrit le calcul déjà défini, sans proposer de nouvelles paires.

![Schéma entièrement fictif : suivre triangles, compatibilité, soutien avant et après plafond, puis vérifier exactement les votes conservés](images/tracer-budget-triangles.svg)

**Lire sans image.** Les centres source et référence sont suivis séparément.
Les compteurs distinguent triangles bruts, triangles valides, compatibilité des longueurs et orientation.
Le soutien compatible est compté avant le plafond ; les votes retenus donnent le soutien après plafond.
Une perte peut être complète ou partielle.
La matrice finale doit reproduire exactement REG-04 ; une différence arrête le diagnostic.
Le dessin et ses nombres sont inventés ; ils ne représentent ni observation réelle ou capture d’écran.

## 2. Lire le contrat avant la trace

| Champ | Contrat REG-05 |
|---|---|
| Objectif | Expliquer où le soutien est absent ou perdu dans le calcul fixé |
| Livrable | Compteurs par centre source et référence, votes reproduits et synthèse limitée au calcul |
| Critère de fin | Trace fictive vérifiée et reproduction exacte de REG-04, ou arrêt explicite sur écart |
| Étapes | Vérifier la provenance, tracer les étapes, comparer aux votes sauvegardés, conserver les limites |
| Responsable | Coordinateur pour code, essais et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02, résultats REG-04 et manifeste de provenance scellés |

Le module distinct `src/gar/triangle_budget_trace.py` n’effectue aucun nouveau choix d’appariement ou ajustement de modèle.
La référence, les centres mesurés, les anciennes paires, partitions et modèles restent conservés.
Les six portes numériques du contrôle restent inchangées.
Aucune transformation n’est utilisée pour fabriquer des positions ou un soutien manquant.
COM-01, les trajectoires et les pixels restent hors de cette mission.

## 3. Suivre les compteurs dans l’ordre

Les deux côtés sont examinés : chaque centre source et chaque centre de référence.
Un **sommet** est un point du triangle ; les trois longueurs de côtés forment son descripteur.
Le descripteur est ici une liste de trois nombres.
L’écart entre ces listes ne mesure pas la séparation entre étoiles ou l’erreur d’un recalage.

| Compteur | Ce qu’il décrit |
|---|---|
| Triangles bruts possibles | Triangles que les centres considérés peuvent former avant filtres |
| Triangles valides | Triangles restants après les filtres historiques |
| Voisins compatibles en longueur | Correspondances respectant l’écart des trois longueurs |
| Voisins de même orientation | Soutien compatible avant plafond |
| Soutien retenu | Sommes des votes conservés après plafond |
| Perte partielle | Soutien avant plafond moins soutien retenu, lorsque du soutien reste |
| Classe de vote sauvegardée | Décision descriptive déjà établie depuis la matrice REG-04 |

Les règles restent fixées : les `80` premiers centres, les mêmes filtres et la même orientation.
L’écart euclidien des trois longueurs reste au plus `2` pixels.
Euclidien signifie ici que les différences des trois longueurs sont combinées dans une seule distance.
Les candidats gardent le même tri par écart, puis par indices.
Au plus `1000` correspondances de triangles sont retenues au total pour une comparaison.
Ce plafond n’est pas multiplié par le nombre de centres ou de triangles sources.

Seul le soutien compatible en longueur et orientation entre dans la comparaison avant et après plafond.
La sélection conserve seulement les meilleurs candidats prévus par cette règle, au fil du calcul.
Cette mémoire bornée pour la sélection ne garantit pas une mémoire constante pour tout le programme.
La durée reste surveillée séparément.
Aucune nouvelle répartition ou augmentation du plafond n’est décidée après lecture des résultats.

## 4. Lire les causes sans les rendre physiques

Une **cause algorithmique** décrit la première étape sans soutien dans cette comparaison précise.
Elle ne prouve pas pourquoi une étoile serait absente des images ou non identifiable dans le ciel.

| Cause descriptive | Lecture |
|---|---|
| Hors plafond de centres | Centre situé au-delà des `80` positions considérées |
| Pas de triangle brut | Pas assez de centres considérés pour former un triangle impliquant ce centre |
| Tous les triangles filtrés | Triangles possibles, mais aucun ne passe les filtres historiques |
| Longueurs incompatibles | Aucun voisin compatible selon les trois longueurs |
| Orientation incompatible | Voisins compatibles en longueur, mais aucun de même orientation |
| Soutien entièrement perdu au plafond | Soutien compatible avant sélection, aucun vote retenu après |
| Soutien retenu | Des votes restent ; une perte partielle est encore possible |

La classe « soutien retenu » ne signifie pas qu’une paire est unique, mutuelle ou physiquement vraie.
Un vote peut exister sans paire retenue, par exemple lors d’une égalité.
Les [classes de votes REG-04](VOTES-TRIANGLES-COMPATIBLES.md) restent distinguées de cette trace de soutien.

### Exemple de compteurs entièrement fictif

| Centre inventé | Avant plafond | Après plafond | Perte | Lecture |
|---|---:|---:|---:|---|
| A | 4 | 0 | 4 | Perte complète du soutien |
| B | 7 | 3 | 4 | Perte partielle ; du soutien reste |

Ce tableau ne montre que deux centres inventés, pas le total d’une comparaison.
Les nombres ne modifient pas le plafond global de `1000`.
Aucun de ces centres n’est déclaré étoile absente ou identité confirmée.

## 5. Exiger une reproduction exacte

La trace reconstruit la matrice retenue avec la recette REG-04, sans sélectionner de nouvelles paires.
Elle exige une égalité exacte des votes, pas une proximité numérique approximative.
Elle vérifie aussi `compatible_edges_seen`, `triangles_used` et `cap_hit`.
Ces champs décrivent les candidats compatibles vus, les correspondances retenues et le dépassement du plafond.
Une différence arrête le diagnostic ; les anciens fichiers ne sont pas réécrits pour la masquer.

Une matrice absente reste absente.
La référence et les comparaisons refusées avant une matrice ne reçoivent pas un nouveau calcul de triangles.
Leur état inconnu ou non applicable ne devient pas une ligne de zéros.
Un centre non examiné reste séparé d’un centre examiné sans soutien.

Le traceur ne recherche ni nouvelle paire, nouvelle partition ou nouveau modèle.
Elle ne réajuste pas les anciens modèles et ne modifie ni seuil, filtre ou score historique.
Un diagnostic exact du calcul ne prouve pas l’identité physique des centres.
Les positions des anciens témoins ont participé à l’attribution géométrique ; ce biais de sélection possible n’est pas supprimé par la trace.

### Lire une borne de paires, sans apparier

Compter les centres dont `support_before_cap` est positif, séparément côté source et côté référence.
Chaque centre est compté une fois, quel que soit son nombre de soutiens.
Une paire unique ne peut pas réutiliser un centre déjà associé.
Le nombre de paires reste donc au plus égal au plus petit de ces deux effectifs.
La formule est explicative, pas une commande ni une nouvelle attribution de paires.

```text
borne_paires = min(N_source_soutenus, N_reference_soutenus)
```

Autre exemple entièrement fictif : `24` centres source et `40` centres de référence ont du soutien avant plafond.
La borne vaut `24`, donc reste sous le total nécessaire `20 + 10 = 30`.
Un autre budget ne peut pas créer le soutien absent en amont, avec ces mêmes centres et compatibilités.
Même une borne atteignant `30` ne prouve pas que trente associations sans réutilisation existent.
Les liens, ambiguïtés, identités et conditions de répartition restent à vérifier.
Cette lecture utilise les compteurs conservés ; elle ne fabrique pas des paires pour atteindre la borne.

## 6. Refaire l’atelier fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
La fabrique utilise une nouvelle géométrie inventée ; aucun FITS, télescope ou catalogue externe n’est nécessaire.
Elle prépare des paires et modèles à partir de positions inventées pour construire l’entrée de l’exercice.
Le traceur ne les ajuste pas ; il relit ces résultats fictifs.
Le script reste un exemple, pas une sous-commande de `gar`.
Choisir une destination neuve sous `local/` et conserver les anciens essais.

1. Fabriquer l’exemple et produire sa trace.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/triangle_budget_trace_demo.py --output local/reg05-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` lorsque le rapport est créé.
La sortie contient `previous.json`, puis `trace.json` au schéma `gar-triangle-budget-trace-1`.
Le premier fichier conserve l’entrée fictive ; le second décrit la trace seulement.
La démonstration vérifie des compteurs fictifs, sans nouveau résultat astronomique.
Une destination existante est refusée ; aucune sortie précédente n’est écrasée.

2. Lire le rapport de trace.

```powershell
Get-Content -LiteralPath local/reg05-demo/trace.json
```

**À vérifier.** Distinguer soutien avant plafond, soutien retenu, perte complète et perte partielle.
La comparaison exige les mêmes votes et compteurs que REG-04.
Une perte constatée n’autorise pas à augmenter le budget après résultat.
Le bilan final conserve la reproduction exacte et ses limites, sans changement de méthode.

| Champ ou état | Lecture |
|---|---|
| `not_traced_no_saved_matrix` | Ancienne matrice absente ; lire `saved_status`, sans nouveau calcul |
| `exact_replay` | Votes et compteurs REG-04 reproduits exactement |
| `trace.source`, `trace.reference` | Compteurs séparés par centre de chaque côté |
| `raw_triangle_incidence` | Nombre de triangles bruts impliquant ce centre |
| `usable_triangle_incidence` | Nombre de triangles valides impliquant ce centre |
| `length_compatible_support` | Soutien compatible en longueur avant filtre d’orientation |
| `support_before_cap`, `support_after_cap` | Soutiens comparés avant et après plafond |
| `support_lost`, `partial_loss` | Quantité perdue et présence d’une perte partielle |
| `saved_vote_class` | Classe lue depuis la matrice sauvegardée |
| `source_causes`, `reference_causes` | Synthèses des causes algorithmiques par côté |
| `pairing_performed`, `fit_performed` | `false` pour le traceur, sans nouvelle paire ou modèle |
| `COM01_gate_passed`, `physical_cause_established` | `false` : aucune récupération ou cause physique qualifiée |

Un centre `outside_centre_cap` n’a pas de compteurs inventés ; il conserve cette cause et une classe inconnue.
Une incidence compte ici les triangles qui impliquent le centre, pas des étoiles distinctes.
Le côté référence lit la matrice transposée : ses colonnes deviennent des lignes.
Transposer échange les lignes et les colonnes.
Un même centre de référence peut apparaître dans plusieurs comparaisons ; ces traces ne sont pas des étoiles distinctes à additionner.


## 7. Garder le réel local, borné et privé

Le volet réel lit seulement les trois JSON scellés : catalogue REG-02, résultat REG-04 et manifeste de provenance REG-04.
JSON est un format texte qui organise les données par champs.
La **provenance** indique quels fichiers et versions ont produit un résultat.
Le manifeste doit relier les rapports attendus, avec leurs empreintes.
Une empreinte identifie les octets d’un fichier ; elle est vérifiée avant et après lecture.
Chaque JSON reste limité à `4` Mio.

Aucun FITS, USB, autre centre, réseau d’analyse ou parcours d’archives n’est utilisé.
Les liens et sorties existantes sont refusés ; les nouveaux résultats restent sous `local/`.
La garde conserve `600` secondes et un processus inférieur à `4` Gio.
Elle exige une RAM libre supérieure à `1` Gio et plus de `3` Gio de disque libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Une ressource insuffisante ou inconnue reste un refus ; une preuve finale manquante reste explicitement manquante.

Les données déjà vues gardent leur portée exploratoire.
Les coordonnées, identifiants, compteurs détaillés et traces réels restent privés ; seul le statut général sera publié après revue.
Aucun appariement, ajustement, pixel, trajet ou traitement COM-01 n’est ajouté.
Les [résultats REG-04](VOTES-TRIANGLES-COMPATIBLES.md) restent conservés avec leur modèle conditionnel et leurs refus.

## 8. Dépanner sans changer les résultats

| Symptôme | Action et résultat à vérifier |
|---|---|
| Matrice absente | Garder l’état inconnu ou non applicable ; ne pas calculer un nouveau cas |
| Votes ou compteurs différents | Garder l’arrêt ; ne pas corriger l’ancienne preuve |
| Centre hors des positions considérées | Le garder comme non examiné, pas sans soutien |
| Soutien avant plafond positif, après nul | Conserver la perte complète, sans conclure à une étoile absente |
| Soutien encore positif malgré une perte | Garder le soutien retenu et la perte partielle |
| Votes retenus mais paire absente | Lire aussi la classe de vote sauvegardée |
| Provenance ou empreinte incohérente | Conserver le refus ; ne pas substituer un autre rapport |
| Sortie déjà présente | Choisir un dossier neuf pour un autre exercice autorisé |

Les illustrations publiques sont fictives et décrites en texte.
Le [suivi du projet](../ROADMAP.md) distingue livraison du diagnostic et qualification scientifique.

## 9. Bilan du 1er janvier 2027

**Trace exacte livrée, sans nouvelle paire ou modèle.** Les `120` tests ciblés passent.
Les sources publiées au commit `0c20de2` restent figées pendant le calcul.
Les tests vérifient les classes, la provenance, les votes incohérents refusés et l’absence de nouvel ajustement pendant la trace.

### Exemple entièrement fictif

La nouvelle géométrie fictive reproduit exactement les votes REG-04 et les compteurs de candidats.
Les traces distinguent soutien retenu et soutien perdu au plafond.
Un test contrôlé examine `1105` candidats en gardant le plafond `1000` inchangé.
Il conserve un cas où un centre perd tout son soutien à cette étape.
Les autres classes et pertes partielles sont aussi vérifiées par les tests.

La fabrique prépare des entrées fictives avec les anciens outils, qui peuvent calculer un modèle fictif.
Le traceur travaille ensuite sur ces entrées sans nouvel appariement ou ajustement.
`pairing_performed`, `fit_performed`, `COM01_gate_passed` et `physical_cause_established` restent `false` dans la trace.
Ces résultats ne qualifient aucune identité ou cause physique sur le ciel réel.

### Bilan réel général

Votes, nombres de candidats et indicateur de plafond reproduisent exactement REG-04.
Les entrées restent intactes et l’essai termine sous garde, sur les JSON seulement.
Les causes observées comprennent soutien entièrement perdu au plafond, longueurs incompatibles, orientation incompatible et soutien retenu.
Des pertes partielles sont également conservées.

Le plafond joue un rôle pour certains centres, mais n’explique pas tous les manques.
Un centre mesuré sans soutien retenu n’est pas une étoile absente.
La trace décrit une cause dans le calcul fixé ; elle ne démontre ni identité, absence physique ou nouvelle précision astronomique.

La lecture des centres soutenus avant plafond fournit aussi une borne nécessaire du nombre de paires possibles.
Pour certaines comparaisons, cette borne reste sous les minima d’apprentissage et de contrôle.
Réaménager seulement le budget ne suffirait donc pas avec ces mêmes centres, filtres et compatibilités.
Une borne assez grande ne prouve toujours ni paires uniques, répartition suffisante ou modèle admissible.
Les effectifs précis, époques, indices, coordonnées et traces réels restent privés.

Aucun FITS, USB, réseau d’analyse, nouveau centre, appariement ou ajustement réel n’est utilisé.
Les paires, partitions, modèles et scores précédents restent conservés.
COM-01 n’est pas exécuté et aucune récupération naturelle n’est qualifiée.

### Suite proposée, non exécutée

`REG-06` est proposé pour examiner les ambiguïtés restantes et la faisabilité des paires, sans forçage.
Aucun nouveau réglage, changement de plafond ou répartition n’est exécuté dans ce lot.
Le [suivi courant](../ROADMAP.md) conserve les prochains contrats et leurs limites.


## 112. Comprendre les ambiguïtés et les paires possibles

[English version](en/AMBIGUITES-ET-FAISABILITE.md).

**But.** Compter les associations possibles sans réutiliser un centre, puis encadrer un essai distinct lorsque ses conditions sont réunies.
REG-06 utilise les votes sauvegardés ; il ne crée aucun nouveau vote de triangles ou centre mesuré.
Il accompagne `0.17.0-alpha.47`, équivalent de paquet `0.17.0a47`.
**État : certificats livrés ; essai conditionnel réel non déclenché.**
Les graphes conservés ne permettent aucune paire supplémentaire par simple résolution des égalités ; COM-01 reste non exécuté.

Le [plan REG-06 du 1er janvier 2027](../ROADMAP.md#reg-06--ambiguïtés-bornes-et-essai-conditionnel-1er-janvier-2027) précède le code et les essais.
Le coordinateur a relu le guide privé du projet ; aucun lien Drive privé ou contenu de ce guide n’est redistribué.
Ce parcours vise les débutants dès 10 ans avec accompagnement, sans niveau scolaire vérifié ou essai enfant annoncé.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) s’appliquent aux explications et aux images.

## 1. Imaginer des liens entre deux listes

Imagine deux listes de centres mesurés, une par image.
Une ligne dessinée entre deux centres signifie que les votes autorisent cette association dans le graphe étudié.
Un **graphe** est cet ensemble de points et de liens.
Un point est un **sommet** ; un lien est une **arête**.
Les deux listes rendent ce graphe **biparti** : un lien relie toujours les deux côtés.

Un **appariement injectif** choisit des liens sans réutiliser un centre de chaque côté.
Son **cardinal** est le nombre de liens choisis.
Un appariement **maximal en cardinal** atteint le plus grand nombre possible de liens.
Il peut exister plusieurs choix de même taille.
Une **ambiguïté** signifie ici que plusieurs choix restent possibles, pas qu’un objet physique est identifié.

![Schéma entièrement fictif : trois liens possibles sans réutilisation, dont un essentiel, puis portes séparant preuve de graphe et essai conditionnel](images/ambiguite-faisabilite.svg)

**Lire sans image.** Les centres fictifs A et B peuvent chacun rejoindre X ou Y.
C ne rejoint que Z.
Deux choix de trois liens existent : A–X, B–Y, C–Z ou A–Y, B–X, C–Z.
Le lien C–Z appartient aux deux choix ; il est essentiel.
Cette preuve de graphe n’établit aucune identité d’étoile.
La seconde partie du dessin exige les conditions du profil distinct avant tout ajustement.

## 2. Lire le contrat

| Champ | Contrat REG-06 |
|---|---|
| Objectif | Établir capacité, unicité et limites des associations depuis les votes conservés |
| Livrable | Certificats vérifiables, ambiguïtés conservées, puis essai conditionnel ou arrêt expliqué |
| Critère de fin | Preuves vérifiées et essai tracé, ou refus explicite ; aucun succès exigé |
| Étapes | Reproduire la règle stricte, étudier les graphes, vérifier les conditions, conserver le bilan |
| Responsable | Coordinateur pour code, calculs et publication ; agent documentaire pour ce guide |
| Dépendances | Catalogues REG-02, votes REG-04, trace REG-05 et manifeste de provenance scellés |

La [trace REG-05](TRACER-BUDGET-TRIANGLES.md) montrait que le plafond ne suffit pas à expliquer tous les manques.
Une borne assez grande ne garantissait aucune association sans réutilisation.
Cette étape vérifie cette contrainte avec les liens réellement conservés.
Une preuve mathématique sur ces liens ne transforme pas leur origine géométrique en identification physique indépendante.

## 3. Phase A : prouver ce que permettent les graphes

La règle stricte REG-04 reste inchangée.
Une paire stricte exige un maximum réciproque unique de ligne et de colonne.
Le nouveau diagnostic doit reproduire exactement ces paires avant de poursuivre.

Deux graphes sont ensuite étudiés séparément.
Le premier conserve tous les votes positifs.
Le second conserve les liens atteignant simultanément un maximum de ligne et de colonne, y compris les égalités.
Les égalités deviennent visibles pour le diagnostic ; elles ne remplacent aucune ancienne paire admise.

Pour chaque graphe, le calcul donne un appariement de cardinal maximal et une couverture de sommets de même taille.
Une **couverture de sommets** touche chaque arête par au moins une de ses extrémités.
Ces deux éléments forment un **certificat** : une preuve que le nombre maximal annoncé est exact.
L’appariement prouve que cette taille est possible ; la couverture interdit une taille plus grande.
Le programme vérifie que chaque arête est couverte.

Dans le graphe de maxima, une arête est **essentielle** si tous les appariements de cardinal maximal la contiennent.
Pour la vérifier, le programme retire cette arête puis recalcule le cardinal possible.
Si le cardinal baisse, l’arête est essentielle.
Sinon, un autre témoin de même taille montre qu’elle peut être évitée.
Un **témoin** est un exemple de choix qui prouve une possibilité dans le graphe.
Ce témoin ne constitue pas une nouvelle paire physique admise.

### Lire la borne sans confondre possibilité et preuve

La borne REG-05 compte les centres soutenus avant plafond, séparément de chaque côté.
Le plus petit de ces deux effectifs reste une borne supérieure, pas une garantie.
Le cardinal exact considère aussi les liens et l’interdiction de réutiliser un centre.
Un cardinal suffisant ne garantit toujours ni répartition spatiale, modèle admissible ou identité vraie.
La présence d’égalités peut laisser plusieurs appariements maximaux.

## 4. Phase B : un profil distinct et conditionnel

La phase B n’est autorisée que lorsque toutes ses conditions préalables sont satisfaites.
Le graphe de maxima doit permettre au moins `30` paires et davantage de paires que l’ancienne règle stricte.
Il doit aussi contenir au moins `10` arêtes essentielles.
Un échec à cette porte reste un refus, sans fabrication de liens supplémentaires.

1. Avant tout ajustement, réserver `10` contrôles essentiels selon la règle spatiale REG-03.
2. Vérifier leur présence dans `6` cellules et `4` quadrants.
3. Énumérer les appariements maximaux, avec une limite de `1000` affectations.
4. Si l’énumération est incomplète, conserver l’arrêt sans choisir d’affectation.
5. Pour chaque affectation, ajuster seulement les paires d’apprentissage.
6. Exiger au moins `20` associations d’apprentissage dans le rayon natif de `3` pixels.
7. Comparer uniquement les erreurs d’apprentissage, puis figer l’unique meilleur choix.
8. Après ce gel, évaluer les contrôles avec `fit_controlled` inchangé.
9. Si le contrôle refuse, conserver ce refus sans essayer un autre choix.

Une **affectation** est ici un appariement maximal proposé par le graphe, pas une trajectoire d’objet mobile.
Les contrôles essentiels sont les mêmes dans toutes les affectations.
Leur position ne produit aucun score de choix ou de réglage.
Ils participaient toutefois aux votes et à l’attribution géométrique antérieure.
Cette séparation ne démontre donc ni absence de biais ou identité physique indépendante.

Le score est la **somme des carrés des résidus d’apprentissage**, ou SSE.
Un **résidu** mesure l’écart entre une position mesurée et la position donnée par le modèle.
Élever ces écarts au carré puis les additionner donne la SSE.
Une SSE plus petite indique une meilleure correspondance sur l’apprentissage, sans qualifier les contrôles.
Aucun point n’est retiré pour améliorer ce score.
Les scores sont considérés égaux avec `rtol=atol=1e-12`.
Cette tolérance comptable gère les calculs flottants ; elle n’est pas un nouveau seuil astronomique d’admission.
Une égalité de meilleur score reste un refus de choisir.

Les six portes historiques restent `20` apprentissages, `10` contrôles, médiane ≤ `0.75` pixel, p95 ≤ `1.5` pixel, `6` cellules et `4` quadrants.
La médiane partage les erreurs en deux moitiés. Le p95 situe le niveau atteint par environ `95` % des erreurs.
Le rayon d’association reste `3` pixels.
Le résultat demeure conditionnel aux associations géométriques, même lorsque toutes les portes passent.

## 5. Refaire l’exemple entièrement fictif

**Prérequis.** Utiliser la [copie locale installée](../INSTALL.md), avec son environnement Python.
Les commandes suivantes se lancent depuis la racine du dépôt dans PowerShell.
Le dossier de sortie doit être neuf, sous `local/`.
Le démonstrateur est un exemple de développement, pas une nouvelle commande publique `gar`.
Ses votes et positions sont fictifs ; ils ne constituent pas une photo ou une observation du Seestar.

1. Ouvrir PowerShell à la racine du projet.
2. Si `local/reg06-demo` n’existe pas, exécuter ce bloc.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/vote_feasibility_demo.py --output local/reg06-demo
$LASTEXITCODE
```

3. Vérifier les fichiers conservés dans le dossier neuf.

```powershell
Get-Content -LiteralPath local/reg06-demo/result.json
```

**Résultat attendu.** `result.json` contient `input_kind=synthetic`, les preuves dans `analysis` et le bilan conditionnel dans `trial`.
Le code de sortie attendu est `0` pour cet exemple terminé ; une erreur ne devient pas un succès scientifique.
`truth.json` conserve séparément la réponse fictive, après sauvegarde de `result.json`.
Le programme doit conserver les ambiguïtés et les refus, même si un dessin suggère une association.
Une sortie déjà présente doit être refusée ; ne pas supprimer les anciens résultats pour masquer un essai.
La réponse fictive sert après sauvegarde des résultats, jamais pour choisir une affectation.

### Retrouver les preuves dans le JSON

`analysis.strict_pairs` conserve les paires de la règle stricte.
`analysis.positive_graph` donne le certificat du graphe de votes positifs.
`analysis.mutual_graph.certificate` donne celui des maxima, avec `cardinality`, `witness`, `cover_source` et `cover_reference`.
`essential` conserve les arêtes essentielles et les certificats après retrait.
`alternatives` conserve des témoins qui évitent les autres arêtes du témoin initial.
`unique_maximum` indique si le maximum de ce graphe est unique.
Ces champs ne déclarent aucune identité physique.

`trial.status` conserve la conclusion du profil `training_only_tie_v1`.
`controls_used_for_selection=false` indique que les contrôles ne départagent pas les hypothèses.
`enumeration_complete`, `scores` et `selected_assignment` sont présents lorsque l’étape correspondante a été atteinte.
Un champ absent n’est pas une valeur zéro ou une étape réussie.
`COM01_gate_passed` et `physical_identity_established` restent `false`.
Le rapport réel utilise le schéma `gar-vote-feasibility-1` et conserve les anciens résultats séparément.
`not_analyzed_no_saved_matrix` signifie qu’aucune matrice sauvegardée ne permet cette analyse.
Ce statut ne prouve pas l’absence d’étoile ou de vote physique.
Un exemple accepté ne qualifie pas l’identité des centres réels.

## 6. Préserver les limites du calcul réel

Le calcul réel lit seulement les quatre JSON scellés prévus au plan.
Les empreintes, c’est-à-dire les signatures des fichiers, sont vérifiées avant et après lecture.
Les liens de provenance doivent être cohérents ; une différence arrête l’essai.
Chaque JSON reste limité à `4` Mio et les sorties privées utilisent un dossier neuf sans lien.
La garde conserve `600` secondes et un processus inférieur à `4` Gio.
Elle exige une RAM libre supérieure à `1` Gio et plus de `3` Gio de disque libre.

Les votes, positions mesurées, référence, plafonds et résultats historiques restent conservés.
Les limites `80` centres et `1000` correspondances de triangles REG-04 restent inchangées.
Le plafond `1000` des affectations est une autre limite, propre à l’énumération de phase B.
Ces deux limites portent sur des objets différents et ne s’additionnent pas.
Aucun FITS, USB, nouveau détecteur, trajet, catalogue externe ou traitement COM-01 n’entre dans ce lot.
Les données ont déjà été examinées : le résultat reste exploratoire.
Les détails réels, coordonnées, identifiants et rapports restent privés.

## 7. Dépanner sans forcer un résultat

| Symptôme | Action et résultat vérifiable |
|---|---|
| Paires strictes différentes | Conserver l’arrêt, sans corriger les votes historiques |
| Couverture ou cardinal incohérent | Garder l’échec du certificat |
| Cardinal trop petit | Conserver l’impossibilité dans ce graphe, sans fabriquer de paire |
| Arêtes essentielles insuffisantes | Garder la phase B fermée |
| Répartition des contrôles insuffisante | Conserver le refus avant ajustement |
| Énumération tronquée | Ne choisir aucune affectation |
| Meilleures SSE égales | Conserver l’ambiguïté, sans utiliser les contrôles pour départager |
| Modèle final refusé | Garder le refus, sans second essai d’affectation |
| Dossier de sortie existant | Choisir un autre dossier neuf pour un exercice autorisé |
| Étoile dessinée apparemment correspondante | Distinguer intuition visuelle et preuve d’identité indépendante |

## 8. Bilan du 1er janvier 2027

**Certificats livrés ; essai conditionnel réel non déclenché.** Les `145` tests ciblés passent.
Les sources sont publiées au commit `64656fc` avant calcul réel.
Un oracle exhaustif compare les `512` graphes possibles de taille `3 × 3`.
Les tests vérifient les certificats, l’essentialité, les contrôles exclus du choix et les refus sans autre essai.
Ils conservent aussi les arrêts sur égalité de score ou énumération incomplète.

### Exemple entièrement fictif

L’exemple conserve `29` paires strictes ; le cardinal du graphe de maxima atteint `30`.
Il contient `29` arêtes essentielles mais son appariement maximal n’est pas unique.
Les `2` affectations maximales sont entièrement énumérées avant sélection.
Le choix sur apprentissage seul retrouve la bonne arête fictive, sans recevoir la réponse.
Le modèle atteint `accepted_conditional_on_pairs` avec les contrôles fixés avant ajustement.
Ce résultat ne prouve aucune identité physique réelle ou absence de biais.
Les tests perturbent aussi les contrôles sans modifier le choix des affectations.

### Bilan réel général

Les certificats sont livrés et les paires strictes reproduites exactement.
Dans tous les graphes positifs conservés analysés, le cardinal maximal égale le nombre de paires strictes déjà retenues.
Résoudre autrement les seules égalités ne peut donc pas augmenter la capacité de ces graphes actuels.
Les graphes de maxima sont uniques au niveau du graphe ; cela n’établit aucune nouvelle identité physique.
L’ambiguïté locale précédente ne fournit aucune paire supplémentaire sans réutilisation d’un centre.

Les comparaisons refusées restent sous les minima requis, même dans le graphe positif.
Le profil distinct conserve `not_needed_or_ineligible` : aucun choix réel d’hypothèse ou nouvel ajustement n’est effectué.
Le modèle conditionnel antérieur et les refus restent conservés.
Ce bilan ne dit rien sur une étoile absente du ciel ou sur des liens non conservés.

Les quatre JSON restent intacts et l’essai termine sous garde.
Aucun FITS, USB, réseau d’analyse ou nouveau paramètre après résultat n’est utilisé.
Les effectifs réels précis, époques, indices, coordonnées et graphes restent privés.
COM-01 n’est pas exécuté et aucune récupération naturelle n’est qualifiée.

### Suite proposée, non exécutée

`REG-07` est proposé pour établir la capacité exacte du graphe compatible avant plafond.
REG-05 ne donnait à cette étape qu’une borne marginale, pas les contraintes de tous les liens.
Aucun nouvel essai, changement de plafond ou répartition n’est lancé avant cette preuve.
Le [suivi courant](../ROADMAP.md) conserve cette proposition et les critères du prochain contrat.


# 113. Mesurer la capacité avant le plafond — REG-07

**But.** Savoir si les correspondances écartées pourraient augmenter le nombre de paires distinctes, sans changer le plafond.
Cette étape utilise seulement des catalogues et rapports JSON locaux.
Elle n’ouvre aucun FITS et ne lance aucun nouvel ajustement.
Le [guide REG-07](CAPACITE-AVANT-PLAFOND.md) donne les définitions, le contrat, les commandes et le dépannage.

## 113.1 Comprendre avec un petit dessin

Un lien compatible ne garantit pas une étoile identifiée.
Un **appariement injectif** choisit des liens sans réutiliser un centre de chaque côté.
Sa **capacité exacte** est le plus grand nombre de liens possible.
Une **borne marginale** compte séparément les centres soutenus ; elle peut surestimer ce nombre.

![Schéma fictif : trois centres soutenus de chaque côté, mais seulement deux liens sans réutilisation](images/capacite-avant-plafond.svg)

**Sans image.** Après la sélection fictive, A rejoint X et C rejoint Y.
Avant la sélection, B rejoint aussi X et C peut également rejoindre Z.
A et B partagent le seul partenaire X.
Deux liens restent le maximum, malgré trois centres soutenus de chaque côté.
Les chiffres du schéma ne décrivent aucune donnée réelle ou sortie de démonstration.

## 113.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/precap_capacity_demo.py --output local/reg07-demo
```

**Résultat attendu.** `local/reg07-demo/result.json` contient uniquement des géométries fictives et leurs certificats.
Le code de sortie attendu est `0` si l’exercice termine.
Ce code n’atteste aucune découverte scientifique.

2. Ouvrir le résultat sauvegardé.

```powershell
Get-Content -LiteralPath local/reg07-demo/result.json
```

**Résultat attendu.** Les cas `translated` et `reflected` décrivent respectivement un déplacement et une réflexion comme dans un miroir.
Le filtre d’orientation reste actif ; les longueurs seules ne suffisent pas.

3. Comparer les capacités avant et après dans chaque cas.

**Résultat attendu.** La capacité après ne dépasse jamais celle d’avant.
Le **témoin** montre une possibilité dans le graphe.
La **couverture de sommets** touche chaque lien et possède la même taille que le témoin.
Ces deux éléments prouvent le cardinal maximal, sans admettre une paire physique.

## 113.3 Respecter la décision

Une capacité avant inférieure à `30` ferme cette piste pour ces mêmes centres et cette compatibilité.
Une capacité d’au moins `30` ne qualifie ni répartition, identité ou résidus.
Aucun résultat de REG-07 n’autorise un nouvel ajustement.
Les seuils et plafonds historiques restent inchangés ; COM-01 n’est pas exécuté.

**Diagnostic terminé ; les `193` tests ciblés passent.**
Les votes, incidences et capacités après plafond sont reproduits ; les certificats avant plafond sont vérifiés.
Toutes les comparaisons refusées examinées restent sous les `30` paires nécessaires, même avant plafond.
Le plafond fait perdre certaines possibilités, mais une autre répartition ne suffit pas pour ces mêmes centres et règles.
Une borne marginale apparemment suffisante ignorait des partenaires partagés.
Cette piste est close pour les comparaisons étudiées, sans conclusion générale sur toutes les photos Seestar.
Aucun nouveau modèle n’est calculé ; les six JSON restent intacts et les détails réels restent privés.

**Suite proposée, non exécutée.** Préparer des fenêtres ou poses locales mieux pourvues en centres répartis et compatibles.
Une fenêtre est ici un groupe de poses proches choisi pour un essai limité.
Un nouvel essai exigera son propre contrat ; REG-07 ne force aucune paire et ne lance pas COM-01.
Les détails réels restent privés et les comparaisons sans matrice ne deviennent pas des zéros.
Le [suivi REG-07](../ROADMAP.md#reg-07--capacité-exacte-avant-plafond-1er-janvier-2027) conserve le contrat et la prochaine porte.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucune conformité d’accessibilité, validation scientifique indépendante ou expérience enfant n’est annoncée.


# 114. Préparer une fenêtre locale — REG-08

**But.** Repérer une fenêtre documentée pour préparer un futur essai, sans ouvrir de photographie.
Une **fenêtre** réunit ici huit poses proches, déjà décrites dans des rapports locaux.
Une **pose** est une image prise pendant une exposition.
Le [guide REG-08](FENETRES-LOCALES-PREPAREES.md) donne les définitions, les critères et le dépannage.

## 114.1 Distinguer les preuves

Un comptage donne un nombre, mais aucune position.
Des positions permettent d’examiner la répartition des centres, sans prouver leurs correspondances.
Les métriques décrivent un ancien modèle lié à sa fenêtre et à sa référence.
Une **métrique** est une valeur décrivant un résultat, par exemple une erreur de position.
Aucun de ces éléments ne permet d’additionner des profils ou des poses pour atteindre le nombre requis.

![Schéma fictif : comptages, positions et métriques sont trois preuves distinctes avant un contrat futur](images/fenetres-locales-preparees.svg)

**Sans image.** Une boîte conserve le nombre de centres, une autre leurs positions et une troisième les métriques du modèle.
La sélection demande huit poses et sept modèles non identité satisfaisant les six critères enregistrés.
Elle prépare un contrat futur sans déclencher de calcul sur image.
Le dessin ne représente aucune photo ou sortie réelle.

## 114.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/window_readiness_demo.py --output local/reg08-demo
```

**Résultat attendu.** `local/reg08-demo` contient les entrées fictives et leur résultat JSON.
Le code de sortie attendu est `0` si l’exercice termine.
Ce code n’atteste aucune découverte scientifique.

2. Ouvrir le résultat sauvegardé.

```powershell
Get-Content -LiteralPath local/reg08-demo/result.json
```

**Résultat attendu.** `W-rich` conserve `prepared_evidence` ; `W-concentrated` et `W-incomplete` conservent `not_prepared`.
Ces noms désignent des entrées fictives, pas des champs célestes.
Les positions et métriques sont des entrées déclarées, pas des sorties de détecteur ou d’ajustement.
Aucun modèle n’est calculé et aucune photographie n’est ouverte.

3. Comparer les motifs des fenêtres fictives.

**Résultat attendu.** Un modèle exploratoire reste exploratoire.
Une référence identité reste séparée des contrôles.
Une valeur absente reste inconnue ; elle ne devient pas zéro.

## 114.3 Respecter la portée du résultat

Les six critères restent 20 apprentissages, 10 contrôles, une médiane maximale de 0,75 pixel et un percentile 95 maximal de 1,5 pixel.
Les contrôles doivent couvrir six cellules et quatre quadrants.
Le plafond de 1000 candidats, les 80 premiers centres et le rayon de 3 pixels restent inchangés.
Les positions de centres ne sont pas encore des paires d’étoiles de contrôle.
Les métriques anciennes ne revalident ni matrices, étoiles, horloge ou astrométrie.

Le choix suit l’ordre lexical du contexte, puis de l’identifiant de fenêtre.
Une sélection préparatoire exige encore la vérification des copies et des métadonnées dans un prochain contrat.
Si aucune fenêtre ne possède les preuves nécessaires, le résultat conserve l’absence et ses raisons.
**Préparation terminée ; les `250` tests ciblés et historiques passent.**
Une fenêtre locale de huit poses est proposée à partir des preuves de ses modèles enregistrés.
Sept modèles non identité satisfont les critères enregistrés, les drapeaux stricts, la référence et les vérifications de partition.
Aucun recalage, matrice, identité stellaire ou horloge n’a été revalidé.
Un rapport trop volumineux reste non lu ; son contenu reste inconnu et aucune limite n’est relevée.
Les entrées lues restent identiques et les détails réels restent privés.

**Suite proposée REG-09, non exécutée.** Retrouver les copies sélectionnées par les manifestes locaux et leurs empreintes.
Leurs métadonnées et le contrat de rejeu borné restent à vérifier avant tout calcul d’image.
Les refus REG-07 restent conservés ; aucun FITS, USB, nouveau modèle ou traitement COM-01 n’est lancé.

Le [suivi REG-08](../ROADMAP.md#reg-08--repérer-des-fenêtres-locales-documentées-1er-janvier-2027) conserve le contrat et la prochaine porte.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucune conformité d’accessibilité, validation scientifique indépendante ou expérience enfant n’est annoncée.


# 115. Vérifier les copies et sceller le rejeu — REG-09

**But.** Vérifier les huit copies retenues par REG-08 et préparer une recette de recalage reproductible.
Une **pose** est une image prise pendant une exposition.
Une **fenêtre** réunit ici huit poses déjà sélectionnées.
Le [guide REG-09](CONTRAT-REJEU-LOCAL.md) donne les définitions, les règles et le dépannage.

## 115.1 Comprendre les vérifications

Un **manifeste** liste les fichiers autorisés et leurs empreintes attendues.
Une **empreinte** est un résumé calculé des octets d’un fichier.
Le **HDU primaire** est la première partie du FITS ; il porte ici le numéro `0`.
L’**en-tête** conserve les renseignements sur l’acquisition.

![Schéma fictif : huit copies locales, empreintes et en-têtes, compatibilité, puis contrat scellé ou arrêt](images/contrat-rejeu-local.svg)

**Sans image.** Les huit copies entrent dans une vérification d’identité et d’en-têtes.
Le programme examine la configuration et l’ordre déclaré des poses.
Un accord prépare une recette ; un désaccord conserve son motif de blocage.
La recette ne lance aucun calcul sur les pixels.
Le dessin ne représente aucune photo ou sortie réelle.

REG-09 lit les octets pour les empreintes et ouvre chaque en-tête une fois en lecture seule.
Il ne décode pas les valeurs des pixels et n’accède pas à `.data`.
Les anciens chemins source restent des étiquettes ; aucun accès USB n’est utilisé.

## 115.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/replay_contract_demo.py --output local/reg09-demo
```

**Résultat attendu.** `local/reg09-demo` contient huit FITS entièrement fictifs et les preuves de leur vérification.
Le code attendu est `0` si le contrat est prêt, ou `2` si la préparation reste bloquée.
Ce code n’atteste aucune découverte scientifique.
Les pixels et métriques fictifs sont des entrées déclarées, sans détecteur ou ajustement.
Les résultats se trouvent sous `prepared/`, séparés des FITS fictifs sous `inputs/copies/`.

2. Ouvrir le résultat sauvegardé.

```powershell
Get-Content -LiteralPath local/reg09-demo/prepared/result.json
```

**Résultat attendu.** Les copies conservent leurs empreintes et leurs métadonnées sont comparées aux cartes en cache.
Un blocage conserve sa raison ; aucune pose n’est remplacée pour poursuivre.

3. Si l’état vaut `ready_for_future_replay`, afficher l’empreinte du contrat.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg09-demo/prepared/contract.json
```

**Résultat attendu.** Le champ `Hash` correspond à `contract_sha256`, sans tenir compte des majuscules.
Ne pas remplacer l’empreinte attendue en cas de différence.

4. Comparer les limites du contrat avec le guide.

**Résultat attendu.** Les huit poses, leur ordre, la référence et les paramètres historiques restent figés.
Aucun détecteur ou ajustement n’a été exécuté.

## 115.3 Respecter la portée du résultat

Une heure déclarée lisible ne qualifie pas l’horloge ou UTC.
Les temps doivent être croissants, sur une même date déclarée, avec des écarts au plus égaux à `1800` secondes.
Une copie conforme ne prouve pas une identité stellaire ou un recalage valide.

Un contrat prêt conserve une recette pour une prochaine étape distincte.
Les six critères et le plafond de `1000` hypothèses restent inchangés.
Aucune recherche de candidat ou exécution de COM-01 n’a lieu dans REG-09.
**Préparation terminée ; les `307` tests ciblés et historiques passent.**
Les huit copies sont retrouvées par empreinte et HDU primaire `0` dans les manifestes locaux.
Leurs huit en-têtes sont conformes aux cartes conservées et à la configuration attendue.
L’ordre, la date déclarée et les écarts entre poses satisfont le contrat.
Les copies et la chaîne JSON restent identiques.

Le résultat vaut `ready_for_future_replay`, sans motif de blocage.
Le contrat vaut `sealed_not_executed` et son empreinte est vérifiée.
Aucun pixel n’est décodé, aucun ajustement n’est exécuté et aucune écriture FITS ou lecture USB n’a lieu.
Les détails réels restent privés ; UTC, matrices et astrométrie restent non qualifiés.

**Suite proposée REG-10, non exécutée.** Rejouer une seule fenêtre bornée depuis le contrat scellé.
Conserver les fonctions historiques `detect` et `fit_registration`, leurs paramètres et les refus.
Aucune recherche de mobile ou exécution de COM-01 ne ferait partie de cet essai.

Le [suivi REG-09](../ROADMAP.md#reg-09--vérifier-les-copies-et-sceller-le-rejeu-1er-janvier-2027) conserve le contrat et la prochaine porte.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucune conformité d’accessibilité, validation scientifique indépendante ou expérience enfant n’est annoncée.


# 116. Rejouer le recalage historique — REG-10

**But.** Recalculer les centres stellaires et sept recalages d’une fenêtre de huit copies vérifiées, sans chercher de mobile.
Le [guide REG-10](REJEU-RECALAGE-HISTORIQUE.md) donne le contrat, les termes, les limites et le dépannage.
Les fonctions et seuils historiques restent inchangés.

## 116.1 Comprendre les étapes

Le **recalage** cherche une rotation et un déplacement pour superposer deux images.
La première pose reste la **référence**, l’image qui fournit le repère commun.
Elle n’est pas un contrôle réussi.

![Schéma fictif : huit copies fixes, détection, sept recalages, résultats gelés puis comparaison historique](images/rejeu-recalage-historique.svg)

**Sans image.** Le chargeur vérifie les en-têtes et décode chaque copie une fois.
Le détecteur mesure les centres des huit poses.
Si une détection échoue, les ajustements restent bloqués.
Sinon, sept essais indépendants comparent les autres poses à la première.
Les résultats nouveaux sont figés avant la comparaison aux anciens modèles.
Ces modèles conservés ne servent pas au nouveau calcul.

Les paires d’**apprentissage** calculent un modèle ; les paires de **contrôle** mesurent ensuite ses erreurs.
Les six critères conservent `20` apprentissages, `10` contrôles, `0,75` et `1,5` pixel, `6` cellules et `4` quadrants.
Le guide définit chaque terme et distingue ces critères des autres paramètres conservés.

## 116.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/registration_replay_demo.py --output local/reg10-demo
```

**Résultat attendu.** Huit FITS entièrement synthétiques servent au vrai détecteur et au recalage historique.
Aucune photographie de l’utilisateur ne sert à cet exercice.
Les déplacements vrais restent séparés des résultats calculés.

2. Afficher les états des huit poses.

```powershell
(Get-Content -LiteralPath local/reg10-demo/run/result.json -Raw | ConvertFrom-Json).replay.frames |
    Select-Object epoch, detection_status, model_status
```

**Résultat attendu.** Chaque pose garde ses centres mesurés ou son motif de refus.
Un échec de détection bloque les ajustements, sans changement de profil.

3. Afficher le résultat complet.

```powershell
Get-Content -LiteralPath local/reg10-demo/run/result.json
```

**Résultat attendu.** La première pose reste une référence identité séparée.
Les essais réussis et refusés restent consignés sans relance automatique.

4. Afficher l’empreinte du résultat figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg10-demo/run/replay.json
```

**Résultat attendu.** Le champ `Hash` correspond à `replay_sha256`, sans tenir compte des majuscules.

5. Lire `comparison.frames` dans le résultat complet affiché.

**Résultat attendu.** Les accords, différences numériques et changements de verdict sont distingués.
Aucun ancien résultat n’est remplacé.

## 116.3 Limiter la conclusion

Une réussite concerne seulement le recalage relatif des étoiles de cette fenêtre.
Elle ne qualifie ni UTC, ni l’astrométrie absolue, ni un objet naturel.
Aucun mobile, catalogue externe, accès USB ou traitement COM-01 n’appartient à cette étape.
Les copies sont lues, jamais modifiées ; les détails réels restent privés.

**Bilan fictif.** Huit détections et sept ajustements réussissent ; les sept modèles synthétiques sont acceptés.
**Bilan réel limité.** Huit copies sont décodées une fois chacune ; les huit détections et sept recalages terminent.
Les sept modèles satisfont les six critères historiques et reproduisent exactement les modèles conservés.
Les écarts numériques sont nuls ; la première pose reste une référence identité, sans compter comme contrôle réussi.
Le résultat est figé avant comparaison ; copies, entrées et anciens rapports restent intacts.
Les limites de ressources sont respectées ; les `388` tests ciblés et historiques passent.
Cette réussite concerne le recalage relatif, sans nouveau candidat ni qualification UTC ou astrométrique absolue.

**Prochaine porte proposée : REG-11.** Vérifier le champ commun, puis réaliser un essai limité de recherche de passages sur cette fenêtre.
Le **champ commun** est la zone du ciel présente dans toutes les poses retenues.
Cet essai exige un nouveau mandat et un plan publié ; aucune recherche supplémentaire n’est exécutée.
Le [suivi REG-10](../ROADMAP.md#reg-10--rejeu-borné-du-recalage-historique-1er-janvier-2027) conserve les critères et la prochaine porte.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucune conformité d’accessibilité, validation scientifique indépendante ou expérience enfant n’est annoncée.


# 117. Chercher des passages dans huit poses — REG-11

**But.** Chercher des propositions de passage dans la fenêtre locale dont REG-10 a vérifié le recalage relatif.
Le [guide REG-11](RECHERCHE-PASSAGES-BORNEE.md) donne les termes, paramètres, limites et pistes de dépannage.
Une **proposition** reste un signal à examiner, pas un objet identifié ou une découverte.

## 117.1 Comprendre le parcours

Les **modèles figés** sont les rotations et déplacements conservés après REG-10.
Ils fournissent le repère commun sans nouvel ajustement stellaire.
Les huit copies et leur ordre restent inchangés.

![Schéma fictif : huit copies et modèles figés, champ commun, trois profils historiques, résultats et refus conservés](images/recherche-passages-bornee.svg)

**Sans image.** Le programme vérifie les copies et décode chacune une fois.
La moyenne de blocs `2 × 2` conserve les blocs invalides masqués.
Le **champ commun** est l’intersection géométrique des images, avec une marge de `16` pixels natifs.
Les profils `point` et `diffuse` relient des centres dans cette zone.
Le profil `streak` cherche des segments dans chaque pose.
Les propositions, les recherches terminées sans proposition et les refus restent séparés.

Un **pixel natif** appartient au repère d’origine ; un pixel réduit réunit un bloc `2 × 2`.
Une distance de `1,5` pixel réduit vaut `3` pixels natifs.
Le centre réduit `(x, y)` correspond au centre natif `(2*x + 0.5, 2*y + 0.5)`.
Les centres sont transformés analytiquement ; les pixels ne sont pas interpolés.
Une position transformée ne constitue pas une nouvelle mesure indépendante.

## 117.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/passage_search_demo.py --output local/reg11-passage-demo
```

**Résultat attendu.** Huit poses entièrement synthétiques servent aux fonctions historiques de recherche.
Aucune photographie de l’utilisateur ne sert à l’exercice.
La réponse connue reste séparée ; `truth.json` est écrit après la prédiction.

2. Afficher un résumé du résultat.

```powershell
$result = Get-Content -LiteralPath local/reg11-passage-demo/search/result.json -Raw | ConvertFrom-Json
$result.search | Select-Object status, proposal_count, search_complete, stellar_detector_calls, registration_fit_calls
```

**Résultat attendu.** Le résumé affiche `complete`, `1`, `True`, `0` et `0` pour cet exercice fictif vérifié.
Le résultat complet garde aussi le champ commun et les états de chaque profil.
Une recherche incomplète ne devient pas un résultat négatif complet.

3. Afficher l’empreinte du résultat figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg11-passage-demo/search/search.json
```

**Résultat attendu.** Le champ `Hash` correspond à `search_sha256` dans le résultat complet, sans tenir compte des majuscules.
Le fichier `search/progress.json` conserve les étapes enregistrées.

## 117.3 Comprendre les résultats et limites

Les seuils restent à cinq fois le bruit selon les statistiques historiques de chaque profil.
Les plafonds restent `500` positions par pose et `100000` hypothèses.
L’association exige au moins trois poses et une paire d’amorçage couvrant la moitié de la durée totale.
Une **paire d’amorçage** fournit le premier trajet essayé.
Les autres vitesses, distances, filtres et règles restent ceux du guide.

Un plafond atteint signifie une recherche incomplète, pas une absence d’objet.
Un champ commun vide bloque les profils multiposes ; les résultats individuels `streak` restent distincts.
Une traînée peut venir d’un satellite, d’un avion ou d’un artefact.
Un **artefact** est un signal produit par l’image ou le traitement.

**Bilan fictif exécuté.** Les trois profils terminent ; une proposition `point` correspond au point connu dans les huit poses.
Les profils `diffuse` et `streak` ne proposent rien dans cet exercice.
L’écart maximal à la réponse connue reste inférieur à `0,14` pixel natif.
Le point artificiel est placé loin des étoiles ; cette scène favorable ne mesure pas la sensibilité réelle.

**Bilan réel limité terminé.** Les trois recherches historiques ont terminé ; des propositions non confirmées restent dans les rapports privés.
Elles ne sont pas présentées comme des objets identifiés ou des découvertes.
Les propositions reproduisent celles déjà enregistrées pour cette fenêtre ; aucun nouveau signal distinct n’est établi.
La vérification des JSON a contrôlé le champ commun, les coordonnées et les résidus, sans nouvelle lecture des FITS.
Les copies et les entrées JSON restent intactes, sans nouveau détecteur stellaire ou ajustement de recalage.
Seuils, moteurs et plafonds restent inchangés ; les `489` tests ciblés et historiques passent.
Une récupération synthétique vérifie un cas logiciel ; elle ne qualifie pas seule les photographies réelles.
Les rapports et renseignements d’observation réels restent privés sous `local/`.
Les copies sont lues, jamais modifiées ; aucun USB ou catalogue externe n’est utilisé.

UTC désigne le temps universel coordonné ; il reste non qualifié.
L’**astrométrie absolue** relie des positions aux coordonnées célestes ; elle reste aussi non qualifiée.
Aucune addition décalée, identification physique ou exécution COM-01 n’appartient à cette étape.
Une proposition nécessite une revue avant toute conclusion scientifique.

**Suite proposée REG-12, non exécutée.** Examiner les propositions figées, leurs traces antérieures et les artefacts possibles dans une revue visuelle bornée.
Ne pas relancer le détecteur, changer les seuils ou identifier les objets.
Cette suite demande son propre mandat et plan publié.

Le [suivi REG-11](../ROADMAP.md#reg-11--recherche-bornée-de-passages-1er-janvier-2027) conserve exigences, essais et prochaine porte.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Aucune conformité générale, validation scientifique indépendante ou expérience enfant n’est annoncée.


# 118. Examiner les propositions sans relancer la recherche — REG-12

**But.** Lire les propositions figées REG-11 et examiner un échantillon visuel limité.
Le [guide REG-12](REVUE-VISUELLE-PROPOSITIONS.md) donne les termes, règles, limites et pistes de dépannage.
Une **proposition** est un signal à examiner, pas un objet identifié ou une découverte.

## 118.1 Comprendre la différence entre registre et revue

Le **registre** conserve toutes les propositions et leurs positions.
Une **fiche** présente les images utiles pour une proposition.
Un registre complet ne signifie pas que toutes les fiches ont été examinées.
La sélection visuelle est fixée avant lecture des pixels, avec `12` fiches au maximum.
Les autres propositions restent dans le registre, avec une revue visuelle différée.

![Schéma fictif : registre complet, sélection de douze fiches au maximum, huit poses par fiche et revue prudente](images/revue-visuelle-propositions.svg)

**Sans image.** Les propositions et modèles restent figés.
Le programme décrit les détections partagées, puis sélectionne les fiches selon une règle conservée.
Les traînées passent d’abord ; viennent ensuite le nombre de poses, le résidu et l’identifiant.
Un **résidu** est l’écart au trajet déjà calculé.
Chaque fiche montre les huit poses, même sans position conservée pour cette proposition.
Elle conserve les vues native sans annotation, native marquée et recalée.

Les détections partagées utilisent l’identité exacte profil/pose/indice.
Elles ne deviennent pas automatiquement un même objet physique.
Le voisin de première pose est une description du même profil, sans nouveau seuil de distance.
Il ne prouve ni étoile fixe, ni identité, ni faux positif.

## 118.2 Refaire l’exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/proposal_review_demo.py --output local/reg12-review-demo
```

**Résultat attendu.** Les images et positions sont entièrement fictives.
Le programme ne lance aucun détecteur et ne recalcule aucun modèle.

2. Afficher un résumé du résultat.

```powershell
$result = Get-Content -LiteralPath local/reg12-review-demo/review/result.json -Raw | ConvertFrom-Json
$result | Select-Object status, decoded_frames, detector_calls, registration_fit_calls | Format-List
$result.registry | Select-Object proposal_count, selected_proposal_ids, deferred_count | Format-List
$result.gallery | Select-Object generated_count | Format-List
```

**Résultat attendu.** Le programme affiche `complete`, huit décodages, zéro détecteur et zéro ajustement.
Le registre contient `3` propositions, sélectionnées dans l’ordre `P0003`, `P0002`, `P0001` ; aucune n’est différée dans cet exercice.
La galerie contient `3` fiches produites.
Ces positions sont fournies par l’exemple ; elles ne sont pas des sorties de détecteur.

3. Afficher l’empreinte du registre figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg12-review-demo/review/review.json
```

**Résultat attendu.** Le champ `Hash` correspond à `registry_sha256` dans le résultat complet, sans tenir compte des majuscules.
Le registre est figé avant lecture des pixels.
Le fichier `review/progress.json` garde les étapes enregistrées.

## 118.3 Lire les images sans inventer une mesure

Une **pose** est une image prise pendant une exposition.
Une pose sans position enregistrée reste visible comme contexte ; elle ne reçoit pas de détection inventée.
Le **cadrage** est la région affichée autour de la proposition.
Il reste commun aux poses ; chaque image n’est pas recentrée sur le point proposé.
Le **contraste** rend les intensités plus lisibles et reste commun aux vues.

L’**interpolation** calcule des valeurs pour dessiner une vue.
Elle ne change ni le fichier FITS, ni la position source.
Les cercles servent à retrouver les positions ; leur rayon n’est pas une incertitude.
La vue native sans annotation évite de cacher le signal sous un cercle.

1. Ouvrir la planche fixe avant le GIF.

**Résultat attendu.** Les huit poses et les contextes sans position conservée sont visibles.

2. Comparer la vue sans annotation à la vue marquée.

**Résultat attendu.** Le cercle ne constitue pas la seule preuve consultée.

3. Consigner les observations et les inconnues.

**Résultat attendu.** La note nomme les médias consultés et laisse les positions sources intactes.

Le GIF utilise une cadence artificielle de `700` millisecondes par pose.
Cette cadence ne représente pas l’intervalle réel ou une vitesse physique.
Un mouvement apparent doit être relu sur la planche fixe.
Une traînée peut venir d’un satellite, d’un avion ou d’un artefact.
Un **artefact** est un signal produit par l’image ou le traitement.

## 118.4 Garder les limites et le bilan

Les seuils, moteurs et plafonds historiques restent inchangés.
La revue ne lance aucun détecteur, nouvel ajustement ou recherche temporelle.
Les huit copies sont lues, jamais modifiées ; aucun USB ou catalogue externe n’est utilisé.
Les rapports, images et conclusions détaillées réels restent privés sous `local/`.
Un plafond atteint conserve un refus ; il ne permet pas d’annoncer une absence d’objet.

**Exercice fictif exécuté.** Les trois fiches ont été produites et les planches examinées.
La traînée fournie n’apparaît que dans la quatrième pose ; toutes les autres restent visibles comme contexte.
Une source brillante reste fixe tandis que ses marqueurs fournis dérivent.
Le point synthétique mobile reste visible dans les poses trois et six, sans position conservée dans la proposition.
Les trois GIF contiennent huit poses à `700` millisecondes chacune ; les fichiers ont été contrôlés.
Ces positions fournies ne démontrent pas une récupération par détecteur.

**Revue réelle limitée terminée.** Les planches de l’échantillon sélectionné ont été examinées par le coordinateur Codex.
Une trace linéaire isolée reste non identifiée.
Les associations ponctuelles examinées restent ambiguës près de sources compactes ou voisines.
Aucun mobile naturel distinct n’est établi ; les autres propositions restent en revue visuelle différée.
Les copies, entrées, modèles et propositions sources restent intacts, sans nouveau détecteur ou ajustement.
Les `547` tests logiciels passent ; un avertissement attendu concerne un FITS fictif tronqué.
Les notes visuelles privées sont séparées du registre figé.
Cette inspection interne par Codex n’est ni une inspection humaine, ni une validation scientifique indépendante.
Le générateur conserve `human_review_performed=false`.
Les GIF sont contrôlés pour leur structure et cadence ; aucune lecture animée complète n’est revendiquée.

Une fiche produite n’est pas une fiche examinée.
Une observation visuelle ne confirme pas seule une identité.
UTC désigne le temps universel coordonné ; il reste non qualifié.
L’**astrométrie absolue** relie des positions aux coordonnées célestes ; elle reste aussi non qualifiée.
Aucune nouvelle recherche, identification externe ou exécution COM-01 n’appartient à cette étape.

**Suite proposée REG-13, non exécutée.** Étendre la revue visuelle aux propositions différées, par lots successifs de douze fiches au maximum.
Fixer les membres de chaque lot avant lecture, sans relancer les détecteurs ou changer les seuils et plafonds.
Conserver les inconnues. Cette extension demande son mandat et son plan publiés.

Le [suivi REG-12](../ROADMAP.md#reg-12--revue-visuelle-bornée-des-propositions-1er-janvier-2027) relie exigences, essais et résultats.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Aucune conformité générale, validation scientifique indépendante ou expérience enfant n’est annoncée.


## 119. Poursuivre la revue par lots sans nouvelle recherche — REG-13

Le [guide REG-13](REVUE-PROPOSITIONS-DIFFEREES.md) explique la reprise et les fichiers conservés.
Une **proposition** est un signal à examiner ; elle n’est pas un objet identifié ou une découverte.
Une **pose** est une image prise pendant une exposition.
Un **lot** contient ici douze fiches au maximum.

### 119.1. Comprendre la reprise

REG-12 conserve le registre complet et les observations de son échantillon.
REG-13 prépare les propositions dont la revue reste différée.
Une fiche produite ne suffit pas pour déclarer ses images examinées.
Le programme vérifie les observations antérieures, leur registre et les empreintes des planches consultées.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Sans provenance suffisante, la reprise reste bloquée.

Une **partition** répartit le travail restant sans répétition.
Les lots sont fixés avant lecture des pixels, selon le classement historique conservé.
Chaque lot contient au plus douze fiches ; chaque fiche garde les huit poses.
Un seul mandat et un plan publié couvrent cette extension et ses lots successifs.
Les seuils, moteurs et résultats historiques restent inchangés ; aucun détecteur ou ajustement n’est relancé.

![Schéma fictif de la reprise : historique, lots plafonnés, huit poses, atlas et observations liées](images/revue-propositions-differees.svg)

**Lire sans image.** Vérifier l’historique, fixer tous les lots, puis produire leurs vues successivement.
Les atlas regroupent quatre fiches au maximum, avec les huit poses de chacune.
Les notes distinguent les médias produits, les médias consultés et les inconnues.
Le schéma ne montre aucune photographie ou conclusion réelle.

### 119.2. Refaire l’exercice fictif

**Prérequis.** Utiliser la racine du dépôt, PowerShell et l’environnement du [guide d’installation](../INSTALL.md).
Si la sortie existe déjà, choisir un autre dossier neuf.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/review_batches_demo.py --output local/reg13-review-demo
```

**Résultat attendu.** L’exercice déclare `29` propositions et simule `12` fiches déjà examinées.
Les `17` restantes forment deux lots de `12` et `5` fiches.
Cet historique contient des empreintes fictives, pas des preuves d’ancienne inspection réelle.
Les copies d’une même proposition ne représentent pas autant d’objets ou de récupérations.

2. Afficher le résumé.

```powershell
$summary = Get-Content -LiteralPath local/reg13-review-demo/summary.json -Raw | ConvertFrom-Json
$summary.partition | Select-Object source_proposal_count, remaining_count | Format-List
$summary.batches | Select-Object batch_id, generated, status, copies_unchanged | Format-Table
```

**Résultat attendu.** Les deux lots affichent `complete`, leurs nombres de fiches et des copies intactes.
Chaque lot décode les mêmes huit images une fois ; l’exercice compte seize décodages de travail au total.

3. Afficher l’empreinte de la partition.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg13-review-demo/B001/batch-plan.json
```

**Résultat attendu.** `Hash` correspond à `partition_sha256` dans `B001/result.json`, sans tenir compte des majuscules.
`summary.json` garde toute la partition ; `B001/batch-plan.json` conserve sa copie figée avant pixels.
Les fichiers `B001/result.json` et `B002/result.json` conservent chaque lot.
Leur schéma est `gar-review-batch-run-1`.
`gallery.gallery.generated_count` compte les fiches produites ; `gallery.atlases` relie leurs atlas.
Les planches et GIF sont dans `B001/gallery/`, puis dans le dossier du lot suivant.
Les noms `card-01.png` et `atlas-01.png` recommencent dans chaque lot.
`coordinator_visual_review_performed=false` et `human_review_performed=false` restent des états du générateur, pas des observations ultérieures.
Les notes de revue restent séparées.

### 119.3. Lire sans inventer un mouvement

Un **atlas** montre des vues réduites de plusieurs fiches.
Les planches détaillées restent disponibles.
Une pose sans position conservée reste visible comme contexte.
Cela ne signifie ni absence de détection dans le catalogue, ni absence d’objet dans l’image.

Les vues natives sans annotation et recalées marquées permettent de comparer signal et marqueur.
Un marqueur qui bouge ne prouve pas que la source lumineuse bouge.
Cadrage et contraste restent communs ; l’interpolation sert uniquement à l’affichage.
Le GIF utilise une cadence artificielle de `700` millisecondes par pose.
Il ne montre pas une vitesse physique réelle.

1. Ouvrir chaque atlas du lot.

**Résultat attendu.** Les huit poses de chaque proposition sont visibles.

2. Si un détail reste ambigu, ouvrir sa planche détaillée.

**Résultat attendu.** Le lecteur distingue la vue réduite de la planche consultée.

3. Consigner le média, son empreinte et les inconnues.

**Résultat attendu.** La note reste séparée des propositions et ne modifie aucune mesure source.

Une inspection d’atlas n’est pas une lecture native pleine résolution.
Elle ne prouve pas l’absence de mobile faible ou une identité astronomique.
Le coordinateur Codex fournit une revue interne, pas une inspection humaine ou une validation indépendante.

### 119.4. Garder les limites visibles

Chaque lot conserve les plafonds : douze fiches, huit copies, quatre JSON externes et les budgets de lecture historiques.
La surveillance reste limitée à `600` secondes et moins de `4` Gio de mémoire par lot.
Elle exige plus de `1` Gio de RAM libre et plus de `3` Gio de disque libre.
Les lots sont successifs ; une interruption garde sa trace, sans relance automatique.
Les images réelles et leurs notes détaillées restent privées sous `local/` ; aucun USB ou catalogue externe n’est utilisé.

**Exercice fictif exécuté.** Les deux lots produisent leurs fiches et atlas avec copies intactes.
L’historique simulé n’est pas la preuve d’une inspection antérieure réelle.
Un atlas et une planche ont été ouverts ; les structures des GIF gardent huit poses à `700` millisecondes.

**Revue réelle par lots terminée.** Toutes les propositions différées de la fenêtre retenue ont été parcourues dans les atlas.
La partition est couverte une fois, sans reprendre l’échantillon REG-12 déjà examiné.
La revue concerne des vues réduites ; les planches détaillées restent disponibles, sans toutes être déclarées ouvertes.
À la résolution consultée, aucun mobile naturel distinct n’est établi.
Les contextes montrent sources compactes ou voisines persistantes, bruit et variations de contraste.
Des structures linéaires restent non identifiées ; aucun nouvel objet ou candidat distinct n’est annoncé.
Une absence de mobile faible n’est pas démontrée.

Les notes privées du coordinateur Codex sont liées aux atlas et restent séparées des propositions sources.
Elles ne constituent ni une inspection humaine ni une validation indépendante.
Copies, JSON, modèles, décisions sources, seuils et plafonds restent intacts.
Aucun nouveau détecteur, ajustement, accès USB ou réseau d’analyse.
Un lancement a été refusé avant les FITS à cause des retours de ligne du manifeste intégré.
Leurs octets exacts ont été conservés, sans changer la partition ou les paramètres ; la trace reste disponible.
Les `574` tests passent ; un avertissement attendu concerne un FITS fictif volontairement tronqué.

UTC et astrométrie absolue restent non qualifiés.
Aucune identification, nouvelle recherche ou opération COM-01 n’est annoncée.

**Suite proposée REG-14, non exécutée.** Préparer un contrôle positif naturel sur la fenêtre locale de comète connue.
Un **contrôle positif** vérifie si la méthode retrouve un signal connu dans ses conditions prévues.
Vérifier l’admissibilité depuis les preuves locales autorisées, puis fixer les paramètres avant l’essai.
Aucune nouvelle requête de catalogue, lecture USB ou fouille générale n’est prévue.
La comète n’est pas déclarée récupérée ; cette préparation demande son mandat et son plan.

Le [suivi REG-13](../ROADMAP.md#reg-13--revue-des-propositions-différées-par-lots-1er-janvier-2027) relie exigences, essais et résultats.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Aucune conformité générale, validation indépendante ou expérience enfant n’est annoncée.


## 120. Vérifier le contrôle positif sur la comète — REG-14

**But.** Distinguer un contrôle positif possible d’une recherche bloquée avant de conclure sur la comète.
Une **pose** est une image prise pendant une exposition.
Un **contrôle positif** vérifie si une méthode retrouve un signal connu dans les conditions prévues.
Cette étape accompagne `0.17.0-alpha.55`, équivalent Python `0.17.0a55`.
Le [guide REG-14](CONTROLE-POSITIF-COMETE.md) détaille les critères et les refus.

![Schéma fictif : preuves liées, copies vérifiées, critères historiques et admissibilité distincte de la récupération](images/controle-positif-comete.svg)

**Lire sans image.** Les preuves et copies sont vérifiées sans décoder les pixels.
Les modèles de recalage sont relus avec leurs critères historiques.
Une valeur absente reste inconnue ; l’absence de contrôle ne signifie pas un écart nul.
La référence identité n’est pas un contrôle indépendant.
Un blocage ne prouve pas une comète manquée.

### Refaire l’exercice fictif

**Prérequis.** Utiliser la racine du dépôt et l’environnement du [guide d’installation](../INSTALL.md).
Les métriques de cet exercice sont fournies ; aucun FITS réel, détecteur ou ajustement n’est utilisé.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/comet_readiness_demo.py | ConvertFrom-Json | Set-Variable -Name reg14Exemple
```

**Résultat attendu.** La variable `reg14Exemple` contient deux cas fictifs ; `synthetic_only` vaut `True`.

2. Afficher le cas fictif admissible.

```powershell
$reg14Exemple.ready | Format-List status, eligible_for_separate_trial, recovery_trial_executed
```

**Résultat attendu.** `status` vaut `ready_for_separate_trial`, l’admissibilité vaut `True` et l’essai exécuté vaut `False`.

3. Afficher le cas fictif bloqué et sa médiane inconnue.

```powershell
$reg14Exemple.blocked | Format-List status, eligible_for_separate_trial, comet_missed
$reg14Exemple.blocked.frames[1].evidence.gates.median_max_pixels | Format-List status, observed
```

**Résultat attendu.** `status` vaut `blocked_prerequisites` et l’admissibilité vaut `False` ; `comet_missed` reste vide (`null`).
La médiane conserve l’état `unknown` et sa valeur reste vide (`null`), plutôt que zéro.

### Comprendre la portée

**Exercice fictif exécuté.** Le cas admissible et le cas bloqué donnent les états attendus.
Ils conservent tous deux `recovery_trial_executed=false`, `comet_missed=null` et `natural_recovery_qualified=false`.
Les métriques sont fournies pour l’exercice, sans image ou ajustement.

**Vérification réelle terminée, contrôle positif bloqué.** Les copies et les preuves locales correspondent aux entrées scellées.
Les modèles conservés ne satisfont pas les préconditions strictes du recalage.
Les contrôles absents et leurs écarts non définis restent explicitement conservés.
Les profils dépendants ne sont donc pas évalués comme un essai de récupération exécuté.
Ce résultat ne signifie pas que la comète a été manquée.

Les empreintes avant et après concordent ; les copies et les JSON restent intacts.
Aucun FITS n’est ouvert pour décodage ; aucune nouvelle détection ou aucun ajustement n’est lancé.
Le code de sortie `2` conserve ici le refus attendu ; la garde ne signale aucun dépassement.
Il ne signifie ni erreur scientifique transformée en réussite, ni absence de comète.
Le code `0` décrit une admissibilité complète avec copies intactes, pas une récupération.
Une entrée invalide provoque un échec de code `1`.
Les seuils et plafonds restent inchangés, sans accès USB ou catalogue externe.
Les `85` tests ciblés passent ; ils vérifient le logiciel et la provenance, pas une récupération astronomique.

Les conclusions détaillées et les chemins réels restent privés.
Aucun nouveau candidat, mouvement naturel qualifié ou contrôle positif réussi n’est annoncé.

**Suite proposée REG-15, non exécutée.** Examiner une fenêtre locale de comète plus rapprochée, depuis le manifeste existant.
Fixer la sélection avant l’essai, sans nouveaux seuils ou catalogue.
Cette étape demande son mandat et son plan avant exécution.

Le [suivi REG-14](../ROADMAP.md#reg-14--admissibilité-du-contrôle-positif-naturel-1er-janvier-2027) relie exigences, essais et résultats.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Aucune conformité générale, validation indépendante ou expérience enfant n’est annoncée.
