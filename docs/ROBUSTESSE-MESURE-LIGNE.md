# Observer la robustesse d’une mesure de ligne

[English version](en/ROBUSTESSE-MESURE-LIGNE.md).

**But.** Distinguer un nombre utilisable, une fin de calcul et un statut d’optimisation.
Tu observeras quatre petits tableaux inventés. Tu ne chercheras aucun satellite.
Le parcours vise les personnes débutantes, dès 10 ans, avec de l’aide pour préparer les outils.
Il ne revendique aucun essai avec un enfant, niveau scolaire vérifié ou audit complet d’accessibilité.

Le plan `3d3acb3` et la formule `54ef20c7da0a257a6fe26948b36c8298e954592c` précèdent le diagnostic.
Les quatre cas restent fixés avant leurs résultats. Aucun réglage n’est adapté pour les faire réussir.

![Schéma conceptuel bilingue : fonction historique isolée, quatre miniatures fictives, puis observation du bruit, de la finitude, du statut et du JSON](images/schema-mesure-ligne.svg)

**Lire sans image.** La fonction historique est isolée avec ses instructions intactes.
Quatre dessins représentent les tableaux `nominal`, `constant_zero`, `single_nan` et `controlled_unsuccessful`.
Les trois premiers observent un vrai calcul numérique sur des données fictives.
Le dernier impose une réponse d’optimiseur sans lancer Powell.
On conserve les résultats, avertissements et limites, sans corriger la recette.
Ces miniatures sont des dessins conceptuels, pas des rendus des tableaux, photos réelles ou captures d’écran.

## 1. Comprendre les mots

| Mot | Sens dans cet exercice |
|---|---|
| Tableau | Une grille de nombres ; ici, elle représente une image inventée |
| Pixel natif | Une case de cette grille, avant toute réduction ; les coordonnées commencent à zéro |
| Bruit | De petites variations d’intensité ; son estimation sert ici de diviseur |
| Valeur finie | Un nombre qui n’est ni infini ni `NaN` ; cela ne prouve pas qu’il est juste |
| `NaN` | Une marque indiquant qu’une valeur numérique n’est pas un nombre utilisable |
| Optimisation | Une recherche de paramètres pour améliorer un critère numérique |
| Statut | Une information sur l’arrêt du calcul, distincte des nombres qu’il renvoie |
| Sérialisation JSON | Écrire les valeurs dans un fichier de données lisible par d’autres outils |

La fonction guidée `line_fit` reçoit une image et deux points de départ.
Elle estime le bruit, normalise des intensités, puis cherche une ligne proche de ces points.
Ses coordonnées sont en pixels natifs. Ses signaux normalisés ne sont pas des flux photométriques étalonnés.
Son modèle de pente ne représente pas toutes les orientations possibles.

Dans la source historique, le bruit divise les valeurs sans garde locale contre zéro ou un non-fini.
La fonction utilise aussi `fit.x` sans consulter `fit.success`.
Ces constats motivent l’exercice. Ils ne démontrent pas un défaut sur les observations réelles.

## 2. Préparer les outils

Ouvrir PowerShell à la racine de la copie du projet contenant le nouveau diagnostic.
Le fichier [diagnose_line_measurement.py](../examples/diagnose_line_measurement.py) doit être présent.
Un environnement `.venv` déjà préparé est nécessaire ; voir [l’installation](../INSTALL.md).
Un environnement Python rassemble les outils du projet dans un dossier séparé.

Le relevé utilise NumPy **2.4.1**, SciPy **1.18.1** et Astropy **7.2.0**.
Les dépendances de la recette ciblée sont consignées dans [satellite-tutorial.txt](../requirements/satellite-tutorial.txt).
Ce lot ne rejoue pas leur téléchargement ou une installation sur ordinateur vierge.
La commande ci-dessous ne demande ni FITS, catalogue, orbite, rapport réel, USB ou connexion astronomique.

La version applicative reste `0.17.0-alpha.3`. Ce diagnostic autonome n’ajoute aucune commande `gar`.
Les anciens moteurs, seuils, résultats et sources restent conservés.

## 3. Lire les quatre cas fixés

Chaque tableau mesure **128 × 128** cases.
Les points initiaux sont `[0,48]` et `[127,60.7]`, au format x/y.
Les intensités sont des nombres de simulation, sans unité photométrique étalonnée.

| Identifiant | Fabrication fixée | Ce qui est observé |
|---|---|---|
| `nominal` | Bruit normal de moyenne zéro et d’écart-type un, graine `2026120201`, plus une ligne gaussienne | Statistique et Powell historiques, réellement exécutés sur le tableau fictif |
| `constant_zero` | Tableau nul, mêmes points initiaux | Comportement réel, sans imposer une erreur ou un retour |
| `single_nan` | Copie nominale avec le pixel `[64,64]` remplacé par `NaN` | Comportement réel, sans forcer la catégorie du résultat |
| `controlled_unsuccessful` | Tableau nominal exact ; réponse d’optimiseur imposée | `x=x0` fini, `success=False`, statut `-99` ; aucun appel de Powell |

La ligne nominale a une amplitude de **8** et une largeur gaussienne de **1,1 pixel**.
Cette largeur est son écart-type. Son centre suit **y = 48 + 0,1x**.
Voici la formule conservée, à lire sans la lancer séparément :

```python
rng=np.random.default_rng(2026120201)
yy,xx=np.indices((128,128))
rng.normal(0,1,(128,128))+8*np.exp(-0.5*((yy-(48+0.1*xx))/1.1)**2)
```

Le dernier cas est une **simulation d’état**.
Son message fixé est `controlled synthetic optimizer response; no Powell run`.
Il montre comment la fonction traite une réponse fournie. Il ne démontre pas un vrai échec de Powell.

## 4. Produire le diagnostic

Choisir une sortie neuve. Copier les deux lignes, une à la fois :

```powershell
.\.venv\Scripts\python.exe examples/diagnose_line_measurement.py --output local/mesure-ligne-01
$LASTEXITCODE
```

**Résultat attendu du parcours.** Deux fichiers apparaissent : `diagnostic.json` et `summary.csv`.
Le dernier nombre est **0** lorsque les quatre cas sont consignés et les fichiers écrits.
Ce zéro ne signifie pas que chaque optimiseur réussit, que toutes les valeurs sont finies ou que la méthode est scientifiquement valide.

Le diagnostic vérifie l’empreinte de la source et isole seulement sa fonction `line_fit`.
Il compare ses instructions avant de les exécuter. Il n’importe pas la recette complète.
Les appels sont observés sans changer leurs arguments ou résultats, sauf la réponse explicitement imposée du dernier cas.
La source reste [imaging.py](../examples/satellite_recipe/imaging.py), avec l’empreinte suivante :
`81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9`.

## 5. Lire les résultats observés

Relevé local du **2 décembre 2026**, dans l’environnement décrit plus haut.
Les bruits du tableau sont arrondis ; le JSON conserve les valeurs complètes.
Toute différence lors d’un nouvel essai doit rester conservée et expliquée.

| Cas | Bruit estimé | `success` / `status` | Extrémités finies | Tous les champs numériques de la mesure finis | JSON historique strict possible |
|---|---:|---|---|---|---|
| `nominal` | ≈1,029 | `True` / `0` | Oui | Oui | Oui |
| `constant_zero` | 0 | `False` / `3` | Oui | Non | Non |
| `single_nan` | ≈1,018 | `False` / `3` | Oui | Non | Non |
| `controlled_unsuccessful` | ≈1,029 | `False` / `-99` imposés | Oui | Oui | Oui |

Les quatre appels de la fonction ont renvoyé un résultat dans ce relevé.
Les cas nul et `NaN` contiennent des signaux non finis, malgré leurs extrémités finies.
Le premier conserve un `RuntimeWarning`, le second un `AstropyUserWarning`.
Leurs vrais appels de Powell renvoient le message `NaN result encountered.`.
Un bruit estimé positif dans le cas `single_nan` ne garantit donc pas la finitude de la suite du calcul.

Pour le cas contrôlé, `powell_call_count` vaut `0` et `controlled_simulation` vaut `True`.
Ses valeurs finies et son JSON possible ne transforment pas son statut imposé en convergence réelle.

Lire d’abord le CSV, avec une valeur par ligne :

```powershell
Import-Csv -LiteralPath '.\local\mesure-ligne-01\summary.csv' | Format-List case_id,optimizer_success,optimizer_status,native_endpoints_finite,all_numeric_finite,historical_json_success
```

`native_endpoints_finite` ne vérifie que les extrémités.
`all_numeric_finite` porte sur tous les champs numériques de la mesure historique.
`historical_json_success` indique si cette mesure peut être écrite telle quelle en JSON strict.
Il ne décrit pas la validité scientifique de ses nombres.

Consulter ensuite les détails du JSON :

```powershell
$report = Get-Content -LiteralPath '.\local\mesure-ligne-01\diagnostic.json' -Raw | ConvertFrom-Json
$report.case_count
$report.versions
$report.cases | Select-Object case_id,execution,result_finiteness,historical_serialization
```

**Résultat attendu.** Le nombre de cas vaut **4** ; les versions et quatre fiches sont affichées.
Le JSON conserve aussi les avertissements, exceptions éventuelles et détails de l’optimiseur.

Un non-fini devient `null` dans la restitution stricte, avec son chemin et son type dans `nonfinite_values`.
Ce `null` n’est ni zéro ni une valeur devenue valide.
Dans les deux cas concernés, 10 champs de la mesure sont non finis.
Le journal complet en compte 11, car il inclut aussi `fun` de l’optimiseur.
`result_finiteness.nonfinite_paths` concerne la mesure ; `nonfinite_values` concerne toute la fiche.
Le CSV `nonfinite_value_count` compte cette fiche complète, pas des pixels, points ou observations.

## 6. Faire quatre petites vérifications

1. Les extrémités sont finies, mais les signaux ne le sont pas. Est-ce contradictoire ? **Non : ce sont des champs différents.**
2. Le cas contrôlé affiche `success=False`. Powell a-t-il échoué ? **Non : Powell n’a pas été appelé dans ce cas.**
3. Le programme termine avec le code 0. Tous les cas sont-ils validés ? **Non : le diagnostic a consigné leurs comportements.**
4. `null` signifie-t-il zéro ? **Non : consulter le chemin et le type du non-fini.**

## 7. Comprendre les erreurs

| Situation | Action utile |
|---|---|
| Python ou le fichier est introuvable | Vérifier le dossier courant et la présence du diagnostic ; terminer la préparation des outils |
| `ModuleNotFoundError` | Vérifier les dépendances dans le même environnement `.venv` |
| La sortie existe déjà | Garder l’essai et choisir `local/mesure-ligne-02` |
| La sortie sort de `local/` ou utilise un lien, une jonction ou un point de réanalyse | Choisir un nouveau dossier ordinaire, descendant strict de `local/` dans cette copie Git |
| La source historique a changé | Conserver le refus ; retrouver le code exact, sans remplacer l’empreinte attendue |
| Un cas conserve un avertissement ou une exception | Lire sa fiche ; ne pas supprimer ce résultat pour faire paraître le calcul réussi |
| Code 2 | Lire l’arrêt global : source, chemin, écriture ou argument incorrect ; corriger la cause avant un nouvel essai |

Une erreur d’arguments peut aussi donner le code 2 avant le diagnostic.
Une erreur globale n’est pas un résultat à zéro satellite.
Ne pas effacer un dossier partiel pour cacher un arrêt.

## 8. Garder la portée exacte

Ces quatre tableaux sont hors du manifeste des seize FITS publics.
Ces essais ne démontrent aucun défaut de ces FITS ni effet sur les trois associations.
Ils ne qualifient aucune horloge et ne confirment aucune identité.
Ils ne rejouent pas les appelants de la fonction ni leurs autres contrôles.
Le diagnostic ne corrige ni la division par le bruit ni la lecture du statut dans la recette historique.
Toute correction éventuelle demanderait un plan et des tests distincts.
Une mesure finie ou sérialisable n’est pas une preuve de convergence, d’exactitude ou d’aptitude scientifique.
Les anciennes sources et résultats restent intacts ; aucune nouvelle donnée réelle ou permission d’accès n’est ajoutée.

## 9. Références et versions du manuel

SciPy présente Powell comme une méthode d’optimisation d’un critère numérique à partir de paramètres initiaux (SciPy community, s. d.-a).
Le résultat distingue les paramètres `x`, l’indicateur `success`, le `status` et le `message` d’arrêt (SciPy community, s. d.-b).
Les codes de statut dépendent de l’optimiseur ; ceux du tableau ne définissent pas toutes les méthodes.
Ces informations ne remplacent pas un contrôle de justesse scientifique.

Les pages consultées le **2 décembre 2026** affichent le manuel **1.18.0** ; l’exécution utilise **1.18.1**.
Le relevé du coordinateur indique que les liens versionnés 1.18.1 n’étaient pas accessibles lors de sa consultation.
Ne pas attribuer au manuel affiché le numéro de la dépendance installée.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) précisent les références pédagogiques et leurs limites.

- SciPy community. (s. d.-a). *minimize(method=’Powell’)*. Dans *SciPy v1.18.0 Manual*. Consulté le 2 décembre 2026, à l’adresse [documentation officielle de Powell](https://docs.scipy.org/doc/scipy/reference/optimize.minimize-powell.html).
- SciPy community. (s. d.-b). *OptimizeResult*. Dans *SciPy v1.18.0 Manual*. Consulté le 2 décembre 2026, à l’adresse [documentation officielle du résultat](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.OptimizeResult.html).
