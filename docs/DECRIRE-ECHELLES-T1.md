# Décrire l’échelle des déplacements depuis les rapports conservés

[English version](en/DECRIRE-ECHELLES-T1.md).

**But.** Décrire les mêmes déplacements de plusieurs façons, sans relire une image ou refaire un ajustement.
Ce guide accompagne `0.17.0-alpha.27`, équivalent de paquet `0.17.0a27`.
Le [plan S23](../ROADMAP.md#t1-s2d-23--décrire-léchelle-des-déplacements-depuis-les-rapports) fixe les entrées, descripteurs et limites avant les calculs.
**État : analyses fictive et réelle limitées complètes.** Leur exécution reste distincte de la qualification scientifique des mesures.

Le parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but reste distinct du repère du début du secondaire ; aucun essai débutant ou niveau scolaire n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Un même pas, plusieurs descriptions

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

## 2. Lire les trois descripteurs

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

## 3. Préparer les rapports fictifs sans relancer S22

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

## 4. Garder les inconnues et les limites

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

## 5. Bilan du 23 décembre 2026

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
