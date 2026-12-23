# Installation et utilisation sur Windows 11

[English version](INSTALL.en.md).

Pour refaire l’étude sur les seize FITS autorisés, suivre le [tutoriel depuis zéro](docs/REPRODUIRE-SATELLITES.md).
Il utilise `requirements/satellite-tutorial.txt`, avec SGP4 et PyProj en plus des outils d’image.
Ces outils sont propres à la recette expérimentale ; les dépendances de la commande `gar` restent intactes.
La [reconstruction LaTeX du manuscrit](docs/article-satellites/README.md) est facultative pour cette analyse.

## Ce qui fonctionne aujourd’hui

La version de développement [0.17.0-alpha.28](VERSION) contient l'inventaire, le regroupement, les diagnostics et les copies vérifiées. Elle comprend aussi les contrôles stellaires, la préparation temporelle et les profils expérimentaux de mobiles. L'installation depuis le code source est disponible. Le paquet portable et les performances scientifiques sur mobiles réels restent à valider. Pour un premier atelier dès 10 ans, suivre le [parcours pédagogique illustré](docs/DEMARRER-DE-ZERO.md).

## Environnement depuis les sources

Combinaison testée sur Windows : Python 3.13.6, Astropy 7.2.0, NumPy 2.4.1 et pytest 7.4.4. Photutils n’est pas nécessaire à l’inventaire. Sous PowerShell, à la racine du projet :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m pytest -q
.\scripts\gar-inventory.bat "D:\ArchivesFITS" --output ".\local\inventaire-01"
```

Installer Python pour l’utilisateur courant. L’appel explicite à l’interpréteur évite de modifier la politique d’exécution PowerShell. L’installation des dépendances nécessite Internet ou un dépôt de paquets préparé à l’avance ; l’inventaire lui-même est local. Le fichier `requirements/dev-tested.txt` décrit les versions directes testées, **pas un verrouillage complet ni un audit des roues distribuées**.

Si votre Python dispose déjà des versions nécessaires, le lanceur fonctionne sans créer `.venv`. Pour appeler le module directement :

```powershell
$env:PYTHONPATH = Join-Path $PWD 'src'
python -m gar inventory "D:\ArchivesFITS" --output ".\local\inventaire-02"
```

L’installation locale modifiable du paquet a aussi été vérifiée : après les dépendances, exécuter `.\.venv\Scripts\python.exe -m pip install --no-deps -e .`, puis `.\.venv\Scripts\gar.exe --version`. Cette étape peut télécharger l’outil de construction setuptools. Les autres combinaisons de versions restent à valider. Aucun paquet PyPI ni binaire portable n’est publié. Le [tutoriel](docs/TUTORIEL.md) décrit un premier essai entièrement synthétique ; le [contrat](docs/CONTRAT-INVENTAIRE.md) détaille les erreurs, limites et sorties.

## Reproduire un exemple temporel fictif

Pour reproduire le raisonnement temporel de la revue ciblée sans FITS ni réseau, suivre le [guide des intervalles fictifs](docs/REVUE-TRACES-CIBLEE.md#6-refaire-cet-exemple-sur-ton-ordinateur).
La commande `python examples/trace_time_intervals.py local/mon-exemple-intervalles-01.svg` utilise seulement la bibliothèque standard.
Elle crée une illustration fictive et ne lance pas la fouille de l'archive.

## Regrouper un inventaire existant

Aucune dépendance supplémentaire n’est nécessaire. Les commandes suivantes lisent un manifeste local ; elles ne refont pas l’inventaire et ne rouvrent pas les FITS :

```powershell
.\scripts\gar-sessions.bat ".\local\inventaire-01\manifest.json" --output ".\local\seances-01"
.\.venv\Scripts\python.exe -m gar sessions ".\local\inventaire-01\manifest.json" --gap-seconds 900 --output ".\local\seances-seuil-900"
```

Le seuil est en secondes ; une séparation se produit au-delà du seuil, et aussi lors d’un changement de date déclarée ou de configuration. Les sorties ne doivent pas exister ni se trouver dans les archives. Un code `2` signale des exclusions ou anomalies à examiner dans les rapports, même si ceux-ci ont bien été créés. Voir le [tutoriel illustré](docs/TUTORIEL.md) et le [contrat des séances](docs/CONTRAT-SEANCES.md).

## Diagnostiquer les horodatages depuis un manifeste local

Aucun paquet supplémentaire n’est requis. Ne pas relancer l’inventaire sur le support externe pour cette étape :

```powershell
.\scripts\gar-timing.bat ".\local\inventaire-01\manifest.json" --output ".\local\horodatages-01"
.\.venv\Scripts\python.exe -m gar timing ".\local\inventaire-01\manifest.json" --gap-seconds 900 --output ".\local\horodatages-seuil-900"
```

Choisir une sortie nouvelle sur l’ordinateur. Le code de retour `2` accompagne un diagnostic produit mais non qualifié scientifiquement ; examiner `report.md`, `timing.json`, `timing.csv` et `timing.svg`. Une cadence régulière ne certifie pas l’horloge. Voir le [contrat des horodatages](docs/CONTRAT-HORODATAGES.md).

## Examiner les informations WCS du manifeste

Aucune dépendance supplémentaire n’est nécessaire. Les observations ne sont pas rouvertes :

```powershell
.\scripts\gar-wcs.bat ".\local\inventaire-01\manifest.json" --output ".\local\wcs-01"
.\.venv\Scripts\python.exe -m gar wcs ".\local\inventaire-01\manifest.json" --max-condition 100000000 --output ".\local\wcs-autre-01"
```

Les sorties sont `wcs.json`, `wcs.csv`, `wcs.svg` et `report.md`. Le code `2` signifie que le diagnostic est produit sans certification astrométrique ; les unités et distorsions non collectées ne sont pas inventées. Voir le [contrat WCS](docs/CONTRAT-WCS.md) et l’exemple du [tutoriel](docs/TUTORIEL.md).

## Préparer des copies locales vérifiées

Avec une sélection JSON locale conforme au [contrat](docs/CONTRAT-WORKSET.md) :

```powershell
.\.venv\Scripts\python.exe -m gar workset ".\local\selection.json" --output ".\local\echantillon-01"
```

La sortie doit être nouvelle et dans `local/` du projet. Le code `0` signifie que copies et collecte ont réussi ; il ne certifie aucune WCS. Les originaux sont ouverts en lecture seule ; aucun fichier n’est créé sur leur support. Pour un premier essai sans observation réelle, utiliser le générateur indiqué dans le tutoriel.

## Comparer une copie à un catalogue local

La version 0.6 ajoute Photutils 3.1.1 et SciPy 1.18.1 à `requirements/dev-tested.txt`. Leurs versions retenues nécessitent Python 3.12 ou ultérieur ; les essais du projet utilisent Python 3.13.6. Réinstaller les dépendances si l’environnement provient d’un lot précédent :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/dev-tested.txt
.\.venv\Scripts\python.exe -m gar astrometry ".\local\lot\workset.json" --file-index 1 --catalog ".\local\references\catalog.csv" --output ".\local\controle-01"
```

La commande ne télécharge rien et ne traite que des fichiers dans `local/`. Préparer le catalogue et sa provenance avant l’analyse, suivant le [contrat astrométrique](docs/CONTRAT-ASTROMETRIE.md). Le code `0` désigne uniquement le passage des critères exploratoires, pas une certification MPC ou une qualification d’horloge.

## Recaler des poses locales

La version 0.7 réutilise les dépendances de la comparaison stellaire, sans nouveau paquet scientifique. Après mise à jour de l’installation modifiable :

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe register ".\local\lot\workset.json" --reference-index 4 --frame-indices 1 2 3 --output ".\local\recalage-01"
```

Les quatre copies sont vérifiées en lecture seule ; les chemins sources ne sont pas consultés. Aucune clé USB n’est nécessaire. Lire le [contrat de recalage](docs/CONTRAT-RECALAGE.md) pour les critères et codes de retour. Les SVG sont produits sans dépendance graphique supplémentaire. Le générateur PNG facultatif `examples/plot_registration.py` nécessite Matplotlib dans l’interpréteur utilisé ; Matplotlib ne fait pas partie des dépendances d’analyse.

## Comparer à Gaia les poses recalées

La version 0.8 conserve les mêmes dépendances scientifiques. Actualiser l’installation modifiable, puis fournir le workset et le recalage déjà produits, ainsi que le catalogue local et sa provenance :

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe gaia-frames ".\local\lot\workset.json" --registration ".\local\recalage-01\registration.json" --catalog ".\local\references\catalog.csv" --output ".\local\gaia-poses-01"
```

Ne pas refaire les copies ou consulter les archives externes pour cette étape. Les modèles restent gelés. Le [contrat Gaia des poses](docs/CONTRAT-GAIA-POSES.md) précise les critères, la vérification des entrées et les codes `0`/`2`/`1`. Le [tutoriel](docs/TUTORIEL.md) donne une chaîne d’essai entièrement fictive. Le SVG n’exige pas Matplotlib ; le tracé PNG facultatif `examples/plot_gaia_frames.py` l’utilise séparément.

## Préparer les preuves temporelles depuis les copies

La version 0.9 ne change pas les dépendances scientifiques. Après mise à jour de l’installation modifiable :

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\gar.exe time-evidence ".\local\lot\workset.json" --output ".\local\preuves-temps-01"
```

Cette commande lit les en-têtes des copies déjà présentes, sans pixels, réseau ou accès USB. Le code **2 est attendu** après production du dossier : il ne s’agit pas d’un échec d’installation, mais du maintien de la non-qualification temporelle. Code 1 si l’analyse est impossible. Le [contrat des preuves temporelles](docs/CONTRAT-PREUVES-TEMPS.md) et le [protocole illustré](docs/PROTOCOLE-QUALIFICATION-TEMPS.md) précisent les limites et la préparation d’un futur essai. Le SVG est produit sans outil graphique ; Matplotlib est facultatif pour `examples/plot_time_evidence.py`.

La [fiche de campagne](docs/CAMPAGNE-TEMPORELLE.md) fournit ensuite des commandes pour copier les cinq canevas documentaires dans un nouveau dossier `local/`. Cette préparation ne demande aucun paquet supplémentaire ni modification du logiciel. Le journal initial est vide ; les moyens matériels, versions et critères restent à confirmer avant un éventuel essai.

## Essayer le prototype de mobiles synthétiques

Le moteur utilise les dépendances scientifiques existantes. Mettre à jour l’installation modifiable, puis choisir de nouveaux dossiers locaux :

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
.\.venv\Scripts\python.exe examples/make_moving_demo.py local/demo-mobiles-input
.\.venv\Scripts\gar.exe moving-synthetic local/demo-mobiles-input/manifest.json --truth local/demo-mobiles-input/truth.json --output local/demo-mobiles-report
```

Pour les PNG/GIF facultatifs, installer les versions graphiques testées dans **le même environnement**, puis lancer :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements/figures-tested.txt
.\.venv\Scripts\python.exe examples/plot_moving_demo.py local/demo-mobiles-input/manifest.json local/demo-mobiles-report/moving.json local/demo-mobiles-figures
```

Matplotlib 3.10.8 et Pillow 13.0.0 sont facultatifs pour l’analyse, nécessaires à cet exemple de graphique/animation. Ce fichier n’est pas un verrouillage exhaustif des dépendances transitives. Le [contrat](docs/CONTRAT-MOBILES-SYNTHETIQUES.md) précise marqueurs fictifs, limites, critères et codes. Les images réelles ne doivent pas être réétiquetées comme synthétiques.

## Banc de limites synthétiques

Le [banc de limites du détecteur](docs/LIMITES-DETECTEUR.md) réutilise ces mêmes dépendances et conserve l’application 0.10.0a1. Ses trois commandes fabriquent, analysent et illustrent 120 séquences fictives locales ; prévoir environ 260 Mo pour les FITS seuls. Le [parcours dès 10 ans](docs/DEMARRER-DE-ZERO.md#13-bis-mission--trouver-les-limites-du-chercheur) donne les commandes et les résultats attendus. Aucun accès USB ni outil supplémentaire n’est nécessaire.

## Recalage puis recherche synthétiques

La [recette de recalage puis recherche](docs/RECALAGE-MOBILES-SYNTHETIQUES.md) réutilise également les mêmes outils et la version 0.10.0a1. Prévoir environ 86 Mo pour ses 320 FITS fictifs, plus les produits. Sa commande d’analyse retourne **2 sur le jeu livré**, car certaines branches sont bloquées et les critères ne sont pas tous satisfaits ; les rapports complets permettent ensuite le dessin. Les commandes et explications sont dans la [mission pédagogique](docs/DEMARRER-DE-ZERO.md#13-ter-mission--stabiliser-les-positions-avant-de-chercher). Aucun nouveau paquet ou accès USB n’est nécessaire.

## Répartition expérimentale des contrôles

La [comparaison des contrôles spatiaux](docs/CONTROLES-SPATIAUX.md) utilise encore les mêmes dépendances. Ses 400 FITS fictifs demandent environ 108 Mo, plus les rapports et figures. Les trois commandes de la [mission illustrée](docs/DEMARRER-DE-ZERO.md#13-quater-mission--répartir-les-étoiles-de-contrôle) donnent 0 sur le jeu livré, tout en gardant le code 2 de l’ancienne mission sur son ancien jeu. La méthode reste une recette expérimentale séparée des commandes habituelles. Le [passage aux images Seestar](docs/PASSAGE-AUX-IMAGES-SEESTAR.md) exige une préparation de série et une adaptation réelle distinctes, pas un réétiquetage en données fictives.

## Préparer une série réelle et refaire l’exercice fictif

La [préparation de huit poses réelles](docs/PREPARER-SERIE-SEESTAR.md) ajoute trois recettes d’exemple, sans nouvelle dépendance ni modification de version. Les six commandes de la [nouvelle mission pédagogique](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--préparer-huit-poses-seestar) reproduisent sélection→copie→audit→aperçu avec douze FITS fictifs et aucune clé USB. Les rendus réels publics sont des PNG autorisés [CC0](docs/images/reels/LICENCE.md), pas les FITS de l’exercice.

## Essai exploratoire sur la série locale

Le [pilote Seestar](docs/PILOTE-MOBILES-SEESTAR.md) ajoute un générateur fictif, une recette d'analyse des copies et un dessin avant/après, avec les dépendances déjà installées (y compris Matplotlib/Pillow pour les figures). Les neuf commandes du [parcours illustré](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--aligner-les-étoiles-et-chercher-un-mobile) créent trois petits jeux de huit images, leurs copies, rapports et figures. Codes attendus : 0/0/0 pour le mobile et le témoin, 0/2/0 pour le refus de contrôle. Toujours choisir des sorties neuves sous `local/`. Le premier essai réel est achevé avec zéro candidat ; sa recette ne change pas la commande `moving-synthetic` ni la version du logiciel. Pour les images réelles dont le titulaire autorise la diffusion, `plot_seestar_pilot.py --public-cc0` prépare un rendu CC0 sans métadonnées privées. Le GIF et les illustrations autorisés sont déjà inclus dans la documentation ; aucun FITS privé n'est nécessaire pour les regarder.

## Injections conditionnelles dans des dérivés

Le [lot d'injections](docs/INJECTIONS-SEESTAR.md) ajoute trois recettes expérimentales avec les dépendances existantes. Les cinq commandes du [nouvel exercice](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--retrouver-des-points-ajoutés-exprès) créent un fond fictif, génèrent 37 séquences, analysent sans réponses, scorent puis dessinent ; leurs codes attendus sont 0. Prévoir environ 100 Mo pour l'exercice et 650 Mo par génération sur le fond réel, plus l'espace des autres essais conservés. Les dérivés `.npy` sont float32 et chargés sans pickle, uniquement sous `local/`. Les FITS ne sont pas écrits, aucun accès USB n'est nécessaire. Un code 2 conserve les indisponibles ou l'échec des critères fictifs, un code 1 les erreurs/incomplétudes. La version reste 0.10.0a1.

## Diagnostic sur résultats gelés

Le [diagnostic des manques](docs/DIAGNOSTIC-MANQUES.md) ajoute deux recettes avec les mêmes dépendances : lire un score complet et ses positions gelées, puis dessiner les constats. Les deux commandes de la [nouvelle mission](docs/DEMARRER-DE-ZERO.md#nouvelle-mission--comprendre-les-points-manqués) utilisent le score de l'exercice précédent et retournent 0 quand le diagnostic est terminé, même si des causes restent inconnues. Aucune nouvelle injection ou recherche n'est exécutée ; les pixels sont chargés seulement pour les dessins. Les sorties JSON/CSV/Markdown et PNG vont dans de nouveaux dossiers sous `local/`. Les erreurs/incohérences donnent le code 1 et conservent les états incomplets ; aucun écrasement ou accès USB. La version et les seuils restent inchangés.

## Création des maxima et absences

Le [lot 21 sur les absences de maxima](docs/ABSENCES-MAXIMA.md) ajoute des recettes séparées avec les mêmes dépendances. Il exige les scores, le diagnostic 19 et la trace 20 déjà complets pour le bilan sur caches. Le banc fictif indépendant se fabrique, se trace et se dessine en trois commandes dans des dossiers neufs sous `local/`. La trace rejoue la convolution et les portes du chercheur de pics avec les paramètres inchangés et exige les mêmes graines et positions. Aucun accès USB, nouvelle injection réelle ou association de trajectoires. Une divergence, entrée modifiée ou version incompatible donne un refus ; les sorties partielles restent conservées. Les sources de bibliothèque utilisées sont épinglées, pas mises à jour.

## Essais de mouvements angulaires représentatifs

Le [lot 22](docs/MOBILES-REALISTES.md) ajoute une recette séparée pour générer des dérivés, analyser sans réponses, puis scorer et dessiner. Les dépendances restent celles du projet ; prévoir environ 320 Mo par contexte réel pour 19 séries de huit dérivés, davantage pour une reproduction dans de nouveaux dossiers. Les quatre vitesses angulaires sont des scénarios, pas des éphémérides d'objets identifiés. L'échelle issue des en-têtes reste nominale, les heures déclarées non qualifiées. Une aptitude négative du moteur pour les mouvements lents est conservée ; les sorties complètes et les indisponibles ne sont pas confondus. Seules les copies locales préparées servent aux analyses.

## Essayer le profil lent séparé

Le [guide illustré des mobiles lents](docs/MOBILES-LENTS.md) fournit neuf commandes, avec les outils déjà installés pour les analyses et les figures.
Il commence par créer deux fonds fictifs. Aucun support externe n'est nécessaire pour l'exercice.
Le nouveau contrat demande huit poses sur 30 à 45 minutes déclarées. Le contrat historique reste inchangé.
Les sorties restent dans de nouveaux dossiers sous `local/`.

Un résultat de score peut donner le code 2 : le critère fictif prévu n'est pas atteint, même si le calcul termine.
Le guide explique les deux échecs observés, les images fixes et l'animation facultative.
Prévoir de l'espace pour 104 nouveaux plans de travail par contexte et pour chaque reproduction conservée.
La version courante du paquet affiche `0.17.0a28`, équivalent Python de `0.17.0-alpha.28`. Les recettes historiques ci-dessus décrivent leurs versions d’origine. Pour reprendre un ancien essai, conserver son commit exact, ses sources et ses résultats ; ne pas remplacer ses empreintes.

Le [diagnostic illustré des manques](docs/DIAGNOSTIC-MOBILES-LENTS.md) ajoute treize commandes avec les mêmes dépendances.
Il lit d'abord les scores fictifs déjà produits, puis crée un nouveau banc sans grille régulière.
Prévoir de nouveaux dossiers pour les diagnostics, seize images fictives, leurs copies et les dérivés.
La lecture de l'ancien score vérifie ses fichiers : un simple `score.json` isolé ne suffit pas.
Un ancien score incomplet ou modifié est refusé. Aucun accès USB n'est nécessaire.

Le [guide de trace du détecteur lent](docs/TRACE-MOBILES-LENTS.md) ajoute quatre commandes sur les résultats fictifs déjà conservés.
Il utilise les mêmes dépendances, avec Photutils 3.1.1 et ses sources épinglées.
Conserver les dossiers de score et leurs fichiers liés. La trace vérifie le rejeu avant de rapprocher les réponses.
Le dessin utilise les caches produits ; il ne relance aucune détection. Choisir de nouveaux dossiers de sortie.

## Essayer le voisinage réduit

Suivre le [guide illustré de comparaison](docs/VOISINAGE-REDUIT.md). Il réutilise les dépendances du profil lent et ses paramètres de trajectoire.
Seul le voisinage du nouveau détecteur passe de cinq à trois cases réduites. Le seuil de luminosité reste identique.
Les neuf commandes fabriquent deux nouveaux fonds fictifs et comparent les profils. Choisir des dossiers locaux neufs ; aucun support USB n'est nécessaire.

## Examiner plusieurs séries

Le [guide de l'essai élargi](docs/ESSAI-SEESTAR-ELARGI.md) explique la préparation du plan, les copies et la comparaison.
Il utilise les dépendances déjà nécessaires aux profils lents et aux dessins. Aucun nouveau paquet n'est requis.
Le parcours public fictif fournit trois commandes. Le parcours réel ajoute une commande de planification et une commande de copie vérifiée.
L'analyse et le dessin utilisent ensuite les seules copies locales. Garder les nouveaux rapports et médias réels dans `local/`.

## Préparer un contrôle positif

Suivre le [guide illustré du contrôle](docs/CONTROLE-POSITIF-REEL.md). Aucune nouvelle dépendance n'est ajoutée.
La préparation emploie l'ancien inventaire exploratoire local et garde les refus du contrat de configuration.
La copie peut réutiliser un workset local avec `--local-workset`, sans nouvelle lecture du support.
La commande de référence exige `--allow-date-query` ; elle transmet seulement le nom fixé et huit dates à JPL Horizons.
L'évaluation et le dessin restent hors ligne. Le code 2 conserve un contrôle non validé ; il ne signifie pas une erreur de lecture.

## Distribution portable prévue

Le [lot de trace interne](docs/TRACE-DETECTEUR.md) utilise les mêmes dépendances, notamment **Photutils 3.1.1**, sans mise à jour. Son accès aux fonctions internes est isolé et contrôlé par les empreintes des sources installées ; une bibliothèque différente est refusée. Le banc fictif se fabrique, se trace puis se dessine dans trois nouveaux dossiers sous `local/`. Le rejeu sur caches existants demande un score complet et son diagnostic du lot 19. Il réanalyse les pixels pour expliquer les décisions du détecteur, sans modifier les seuils, recalculer les trajectoires ou remplacer les candidats. Les erreurs donnent le code 1 ; les dossiers existants ne sont pas écrasés. Les commandes et limites sont détaillées dans le nouveau tutoriel.

Une archive autonome devra embarquer un interpréteur redistribuable, les bibliothèques, leurs avis de licence et les moyens d’obtenir le code source correspondant. Les lanceurs `.bat` utiliseront des chemins relatifs et des arguments correctement cités. Rien ne devra écrire dans les originaux ou exiger un service système.

Validation obligatoire sur un compte standard Windows 11 : extraction dans un chemin avec espaces et accents, lancement sans Python installé, réseau désactivé, traitement du pilote, sortie contrôlée en cas de disque plein ou d’absence de droits d’écriture. L’objectif « portable » ne sera annoncé comme acquis qu’après ces essais.

L’installation initiale peut nécessiter Internet. L’analyse scientifique devra fonctionner sans réseau ; catalogues, index astrométriques et tables temporelles nécessaires seront préparés explicitement à l’avance, avec licences et provenance.

La vérification récente utilise un environnement local déjà préparé.
Une installation sur un ordinateur neuf reste à vérifier.
