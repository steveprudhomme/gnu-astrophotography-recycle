# Comprendre quels échantillons influencent un calcul orbital

[English version](en/ECHANTILLONS-ORBITAUX.md).

**But.** Voir pourquoi un point écarté du classement peut encore influencer un autre calcul.
Nous utiliserons seulement des nombres inventés, sans photo ni orbite réelle.
Aucun FITS, TLE, catalogue, propagateur SGP4 ou support externe n’est ouvert.

**À préparer.** Installer le projet et son environnement `.venv` avec [le guide d’installation](../INSTALL.md).
Ouvrir PowerShell dans le dossier contenant `pyproject.toml`.
Le parcours vise les débutants dès 10 ans, avec de l’aide pour installer les outils.
Cet objectif ne constitue pas une certification ou un essai avec des enfants.

## 1. Comprendre les mots et les repères

Un **échantillon** est une valeur prise à un instant choisi.
Ici, chacun possède un temps, une position, une altitude et un code déclaré.
Un **segment** est une portion de ligne, entre deux bouts.
Le segment inventé va de `(0, 0)` à `(1, 0)`, en degrés dans un repère local.
Ces degrés décrivent un dessin mathématique, pas une carte du ciel étalonnée.

La fraction `along` vaut zéro au premier bout et un au second.
Une fraction négative est avant le segment ; une fraction supérieure à un est après.
L’écart transversal mesure la distance de côté par rapport à la ligne.
Le diagnostic l’exprime en secondes d’arc : un degré contient 3600 secondes d’arc.
Une seconde d’arc est une unité d’angle, distincte d’une seconde de temps.

L’**altitude** est ici un angle au-dessus de l’horizon, pas une hauteur en mètres.
Un code déclaré `0` joue le rôle « sans erreur » ; `1` joue le rôle « erreur ».
Ces codes sont inventés. Ils ne viennent pas de SGP4 et ne reproduisent pas sa physique.
Une valeur **finie** n’est ni infinie, ni `NaN`, qui signifie « pas un nombre ».

## 2. Séparer les rôles des points

Le **classement** compare les écarts et la direction pour ordonner des hypothèses.
Une **interpolation** estime une valeur entre deux échantillons.
Une **dérivée** estime le changement d’une position par seconde, à partir de voisins.
Un **masque** est une liste de oui/non qui choisit des échantillons pour un usage précis.

| Contrôle séparé | Clé du rapport | Sens dans ce jeu fictif |
|---|---|---|
| Code déclaré | `error_ok` | Le code vaut zéro. |
| Valeurs finies | `finite` | Les deux coordonnées sont finies. |
| Horizon déclaré | `visible` | L’altitude déclarée est strictement positive. |
| Appartenance au segment | `on_segment` | La fraction est comprise entre zéro et un, bornes incluses. |
| Sélection pour le classement | `valid` | Tous les contrôles précédents sont satisfaits. |

Le nom historique `valid` désigne cette sélection ; ce n’est pas une preuve de validité physique générale.
Un point hors segment peut servir à encadrer son entrée ou sa sortie.
Il ne faut donc pas appeler tous les points exclus « points invalides ».
Le calcul conservé utilise la série entière pour la dérivée et l’interpolation.
Ce diagnostic montre leurs contributions, sans choisir une méthode de remplacement.

![Schéma fictif bilingue : les points 0 et 8 encadrent les franchissements, les voisins 3 et 5 donnent la direction au point 4](images/schema-echantillons-orbitaux.svg)

**Description sans image.** Neuf points sont rangés par temps, de −4 à +4 secondes.
Les points 1 à 7 sont dans le segment. Les points 0 et 8 sont en dehors.
L’entrée est encadrée par 0 et 1 ; la sortie par 7 et 8.
Pour la direction au point 4, les voisins 3 et 5 contribuent.
Les rôles se recouvrent, mais ne sont pas identiques. Le dessin est fictif.

Dans cet exercice, `np.gradient` utilise des voisins des deux côtés à l’intérieur de la série.
Au bord, il utilise une différence d’un seul côté (NumPy Developers, s. d.-a).
Avec `np.interp`, les abscisses triées doivent être strictement croissantes, sans `NaN` ; les doublons posent donc problème (NumPy Developers, s. d.-b).
Le diagnostic vérifie ces conditions séparément de la valeur effectivement rendue par le calcul conservé.

## 3. Retrouver les onze cas fixés avant calcul

Le cas `base` contient les neuf temps `[-4,-3,-2,-1,0,1,2,3,4]` secondes.
Les x valent `[-.25,.05,.2,.35,.5,.65,.8,.95,1.25]` degré.
Les y valent `[-.004,-.003,-.002,-.001,0,.001,.002,.003,.004]` degré.
Tous les codes valent zéro et toutes les altitudes valent 10 degrés.
La durée d’exposition supposée vaut 10 secondes. Aucune image n’est intégrée pendant cette durée.
Un **indice** numérote un point à partir de zéro : le point 0 est le premier.

| Cas exact | Seule modification par rapport à `base` |
|---|---|
| `base` | Aucune. |
| `error0_before` | Code du point 0 égal à 1. |
| `error0_after` | Code du point 0 égal à 1 ; x du point 0 égal à −1. |
| `error3_before` | Code du point 3 égal à 1. |
| `error3_after` | Code du point 3 égal à 1 ; y du point 3 égal à −0,1. |
| `error2_before` | Code du point 2 égal à 1. |
| `error2_after` | Code du point 2 égal à 1 ; position égale à `(0.21, -0.2)`. |
| `altitude0_negative` | Altitude du point 0 égale à −5 degrés. |
| `y3_nan` | y du point 3 remplacé par `NaN`. |
| `x2_nan` | x du point 2 remplacé par `NaN`. |
| `x2_duplicate_x3` | x du point 2 égal à celui du point 3 : 0,35 degré. |

Les paires `before`/`after` signifient « avant »/« après » une perturbation fixée.
Elles ne décrivent pas des observations successives ou une correction choisie après résultat.
Un cas peut ne rien changer : ce résultat doit aussi être conservé.

## 4. Exécuter le diagnostic fictif

Une **variable** PowerShell conserve une valeur, comme le chemin d’un dossier.
Utiliser les trois blocs dans la même fenêtre.
Le programme crée lui-même sa sortie. Ne pas créer le dossier à sa place.

```powershell
$projectRoot = (Get-Location).Path
$python = Join-Path $projectRoot '.venv\Scripts\python.exe'
$output = Join-Path $projectRoot 'local\atelier-echantillons-orbitaux-01'
if (Test-Path -LiteralPath $output) {
    throw 'Choose a new output folder; keep earlier results.'
}
```

**Résultat attendu.** Les variables sont prêtes et aucun résultat ancien n’est écrasé.
Si le dossier existe, choisir `atelier-echantillons-orbitaux-02`, puis reprendre ce bloc.

```powershell
& $python .\examples\diagnose_orbit_samples.py --output $output
$LASTEXITCODE
```

**Résultat attendu.** Le programme crée `diagnostic.json` et `samples.csv` dans le nouveau dossier local.
Le code de sortie est `0` si le diagnostic fictif termine.
Le code `2` signale une erreur d’entrée ou de sortie ; lire le message avant de conclure.
Un code `0` ne valide aucune identité, orbite, heure ou précision réelle.

Le **JSON** est un texte structuré qui conserve les onze cas et leurs détails.
Le **CSV** est un tableau : chaque ligne décrit un échantillon d’un cas.
Ces fichiers sont nouveaux. La recette historique et ses résultats restent inchangés.

```powershell
$report = Get-Content -LiteralPath (Join-Path $output 'diagnostic.json') -Raw | ConvertFrom-Json
$report.cases | ForEach-Object {
    [pscustomobject]@{
        case = $_.case_id
        selected_index = $_.ranking.j
        selected_count = $_.ranking.valid_count
        angle_degrees = $_.ranking.orientation_difference_degrees
        interpolation_order_ok = $_.interpolation.preconditions.strictly_increasing_after_sort
    }
} | Format-Table -AutoSize
$base = $report.cases | Where-Object case_id -eq 'base'
$base.derivative.contributors | Format-Table -AutoSize
$base.interpolation.crossings | ConvertTo-Json -Depth 8
```

**Lire le tableau.** `selected_index` indique le point retenu pour comparer la direction.
`selected_count` compte les points admis au classement.
`angle_degrees` donne l’écart d’orientation en degrés.
`interpolation_order_ok` vérifie l’ordre strict des fractions triées.
Les noms de colonnes viennent de cet affichage PowerShell, pas de nouvelles clés dans les rapports historiques.

## 5. Lire les contributions sans fabriquer une correction

Un **contributeur** est un point qui entre dans une estimation.
Son **poids** indique sa part numérique, qui peut être négative pour une dérivée.
Les poids de dérivée sont par seconde ; les poids d’interpolation sont sans unité.

`derivative` donne les voisins utilisés pour la direction au point choisi.
`interpolation.crossings` donne les estimations pour les fractions zéro et un.
Chaque contribution garde ses contrôles séparés : code, finitude, horizon et appartenance au segment.
Un contributeur hors segment ne devient pas automatiquement une erreur de calcul.

`historical_result` conserve le résultat de la fonction isolée, sans lui substituer un résultat « corrigé ».
Les intervalles de date sont conditionnels : ils demandent que le passage entier tienne dans l’exposition supposée.
Ils ne sont pas des intervalles de confiance ni une correction automatique de l’horloge.

Une valeur `null` dans le JSON signifie « pas de nombre fini conservé », pas zéro.
`nonfinite_paths` indique où une valeur non finie a été remplacée pour écrire un JSON sûr.
Si les fractions contiennent `NaN` ou des doublons, les contributions d’interpolation peuvent rester inconnues.
Une sortie numérique finie ne suffit pas à prouver que les préconditions étaient satisfaites.

**Petite vérification.** Pourquoi les points 0 et 8, hors segment, figurent-ils près des franchissements ?
Réponse : chacun encadre un bord avec un point situé dans le segment.
Cela ne prouve ni leur qualité physique ni la qualité d’un véritable passage.

### Résultats attendus sur les nombres inventés

Dans `base`, sept points sont admis au classement et l’indice choisi est `4`.
La dérivée vaut `[0.15, 0.001]` degré par seconde ; l’angle vaut environ `0.381966` degré.
L’entrée vaut `−19/6` secondes et la sortie `+19/6` secondes, soit environ `−3.166667` et `+3.166667`.
Les contributions d’entrée sont les indices `0` et `1`, avec les poids `1/6` et `5/6`.
Pour la sortie, les indices `7` et `8` ont les poids `5/6` et `1/6`.
La dérivée au point `4` utilise `3` et `5`, avec les poids `−0.5` et `+0.5` par seconde.

| Comparaison fixée | Résultat observé par le diagnostic fictif |
|---|---|
| `error0_before` → `error0_after` | L’entrée passe à `−64/21` secondes, environ `−3.047619` ; sortie et direction inchangées. |
| `error3_before` → `error3_after` | L’angle passe à environ `18.606664` degrés ; dérivée `[0.15, 0.0505]` ; intervalle inchangé. |
| `error2_before` → `error2_after` | Aucun changement de l’intervalle ou de la direction. |
| `base` → `altitude0_negative` | Valeurs inchangées ; le contributeur `0` porte maintenant `visible: false`. |
| `base` → `y3_nan` | Direction non finie, écrite `null` ; franchissements historiques observés inchangés et finis. |
| `base` → `x2_nan` | Direction inchangée ; franchissements historiques observés inchangés et finis. |
| `base` → `x2_duplicate_x3` | Sorties observées inchangées ; ordre strict et absence de doublon non vérifiés. |

Dans les deux cas `NaN`, `along_finite` et `strictly_increasing_after_sort` valent `false`.
Même `y3_nan` rend la fraction `along` non finie dans ces opérations sur tableaux.
Pour les `NaN` et le doublon, le diagnostic ne revendique aucun poids d’interpolation fiable.
Les sorties finies conservées restent des observations numériques, sans validation de leurs préconditions.

## 6. Comprendre les erreurs et la portée

| Problème | Action utile |
|---|---|
| Python ou un module manque. | Reprendre l’installation et vérifier `.venv`. |
| Le dossier de sortie existe. | Choisir un nouveau nom ; garder les preuves précédentes. |
| Le code de sortie vaut `2`. | Lire le message ; ne pas présenter une sortie partielle comme complète. |
| Une valeur manque ou vaut `null`. | Lire `nonfinite_paths`, les préconditions et les contributions avant de conclure. |

L’exercice isole des opérations sur des tableaux inventés.
Il ne propage aucune orbite et ne mesure aucune position dans une photo.
Il ne détermine pas l’effet sur les trois correspondances historiques.
Il ne choisit ni nouveau masque, ni interpolation différente, ni autre calcul de direction.
Un impact sur de vraies données reste inconnu sans une mission ultérieure autorisée.

Lire aussi [la recette historique](REPRODUIRE-SATELLITES.md), [les copies expliquées](code-bilingue/README.md)
et [le tutoriel général](TUTORIEL.md).

## Références — UQAM-APA

NumPy Developers. (s. d.-a). *numpy.gradient*. Dans *NumPy v2.4 Manual*. Récupéré le 2 décembre 2026 de [la documentation officielle de gradient](https://numpy.org/doc/2.4/reference/generated/numpy.gradient.html).

NumPy Developers. (s. d.-b). *numpy.interp*. Dans *NumPy v2.4 Manual*. Récupéré le 2 décembre 2026 de [la documentation officielle de l’interpolation](https://numpy.org/doc/2.4/reference/generated/numpy.interp.html).
