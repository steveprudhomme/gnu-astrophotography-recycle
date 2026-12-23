# Préparer des déplacements plus petits sans exécuter l’essai

[English version](en/PREPARER-PETITS-DEPLACEMENTS-T1.md).

**But.** Préparer les fiches d’un futur essai depuis les rapports conservés, sans ouvrir une image ou calculer de nouveaux ajustements.
Ce guide accompagne `0.17.0-alpha.28`, équivalent de paquet `0.17.0a28`.
Le [plan S24](../ROADMAP.md#t1-s2d-24--préparer-un-essai-à-déplacements-plus-petits) fixe les grilles et limites avant de nouveaux coûts.
**État : protocoles fictif et privé complets, sans essai d’image exécuté dans ce lot.** L’exécution future reste non autorisée.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Une préparation n’est pas une mesure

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

## 2. Lire les facteurs et les répétitions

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

## 3. Séparer prévision et observation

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

## 4. Préparer le protocole fictif depuis S23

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

## 5. Ce qu’un futur essai devrait encore respecter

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

## 6. Bilan du 23 décembre 2026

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
