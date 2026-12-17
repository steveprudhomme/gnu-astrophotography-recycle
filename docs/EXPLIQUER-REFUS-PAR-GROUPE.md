# Expliquer les refus enregistrés par groupe

[English version](en/EXPLIQUER-REFUS-PAR-GROUPE.md).

**But.** Lire les décisions d’un rapport conservé, puis comprendre leurs conséquences sans refaire les mesures.
Le [plan S2D-11](../ROADMAP.md#t1-s2d-11--expliquer-les-refus-enregistrés-sans-nouvelle-mesure) fixe ce périmètre.
Cette page explique le logiciel et fournit un exercice JSON entièrement fictif.
Le périmètre correspond à `0.17.0-alpha.16` ; son équivalent de paquet est `0.17.0a16`.
JSON est un format de texte qui organise des valeurs et des listes.
Aucun FITS, NPY, pixel, instrument, accès USB ou service astronomique n’est nécessaire.
Le diagnostic ne suit aucun chemin inscrit dans le rapport.
Il ne remesure pas les étoiles et ne recalcule aucune admission.
Aucune commande `gar` n’est ajoutée.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Cet objectif et le repère du début du secondaire restent distincts ; aucun niveau scolaire ou essai enfant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux éditions.

## 1. Imaginer un carnet de décisions

Imagine huit feuilles, nommées `E0` à `E7`.
Sur chaque feuille, cinq repères ont chacun quatre fiches de mesure.
Les quatre groupes sont `parity_00`, `parity_01`, `parity_10` et `parity_11`.
Ils représentent des indices pairs ou impairs de ligne et de colonne, sans couleur physique déduite.
Chaque fiche possède une variante primaire et quatre vérifications de sensibilité.
Une sensibilité examine une autre configuration déjà prévue ; le diagnostic relit seulement son état.

Trois repères, `F1/F2/F3`, servent au calcul du recalage.
Deux contrôles, `C1/C2`, vérifient ce calcul sans y participer.
Le recalage décrit une rotation `R` et un déplacement `T` pour chaque groupe séparé.
Il rapproche les positions sans créer un centre commun ou une transformation globale entre groupes.

Si une fiche obligatoire manque dans la référence `E0`, son groupe ne dispose plus d’une référence complète.
Ce blocage concerne les huit époques, même lorsque leurs autres mesures sont admises.
Un contrôle de référence obligatoire peut aussi provoquer ce blocage.
Un refus de contrôle plus tardif constitue un autre événement, limité à son recalage enregistré.

![Schéma fictif : deux refus de référence bloquent chacun huit recalages ; un contrôle tardif refuse un autre recalage](images/expliquer-refus-par-groupe.svg)

**Lire sans image.** `E0/F2/parity_01` possède une incertitude déclarée de `0.8` pixel, pour une borne conservée de `0.5` pixel.
Ses quatre sensibilités sont non exécutées, sans quatre nouvelles causes primaires.
`E0/C2/parity_00/radius_14` possède une distance déclarée de `0.9` pixel, pour une borne de `0.5` pixel.
Ces deux fiches bloquent chacune les huit recalages de leur groupe ; `R/T` restent absents.
Enfin, `E5/parity_11/C1` porte un résidu de contrôle déclaré de `2.4` pixels, pour une borne de `1.5` pixel.
Ce dessin explique des décisions écrites pour apprendre ; il ne montre ni observation ni capture d’application.

## 2. Séparer valeur, borne et décision

| Élément | Sens | Limite de lecture |
|---|---|---|
| Valeur enregistrée | Nombre présent dans le rapport, avec son unité | Une valeur absente reste absente, jamais zéro |
| Borne conservée | Limite du logiciel figée dans ses sources | Le diagnostic ne la modifie pas |
| Décision enregistrée | Admission, refus ou état non exécuté | Une valeur sous une borne ne prouve pas l’admission |
| Raison enregistrée | Motif conservé pour expliquer la décision | Elle ne démontre pas une cause physique |
| Blocage hérité | Recalage indisponible à cause d’une référence refusée | Ce n’est pas une nouvelle mesure refusée |

Les bornes conservées comprennent `0.5` pixel pour l’incertitude formelle du centre et la distance de sensibilité.
Le proxy de résidu pondéré conserve la borne `5` ; ce nombre n’a pas l’unité pixel.
Le résidu de contrôle du recalage conserve la borne `1.5` pixel.
Un proxy est un indicateur de contrôle ; il ne donne pas une erreur absolue sur le ciel.
L’incertitude formelle décrit le modèle enregistré, pas toute l’incertitude physique.
Les sources D7/D8 et leur raccord D10 fournissent la provenance des règles.
Le diagnostic épingle ces sources sans importer leurs calculateurs.

Une raison inconnue garde `mapping_status="unmapped"`, c’est-à-dire « non mappée ».
Ne pas lui attribuer une cause ni une solution supposée.
Les contrôles d’extrapolation restent descriptifs ; ils n’ajoutent pas un nouveau seuil.
Une identité `E0` admise est construite par définition, sans contrôle indépendant.
Le diagnostic ne déduit ni covariance entre groupes ni incertitude absolue.

## 3. Refaire l’exercice JSON fictif

**Conditions.** Ouvrir PowerShell à la racine du projet, avec l’interpréteur `.venv` préparé.
Le nouvel outil utilise uniquement la bibliothèque standard Python.
Ses sources et les sources épinglées doivent rester intactes pendant les deux phases.
Choisir deux dossiers de sortie neufs sous `local/` ; conserver les anciens essais.
Ne pas utiliser un lien symbolique ou un point de réanalyse pour ces sorties.
L’exercice n’exige pas de générer ou mesurer l’ancien atelier FITS.

Une surveillance extérieure suit le processus Python réel.
La limite est de `600` secondes, avec pic mémoire inférieur à `4` Gio et plus de `1` Gio disponible.
Garder plus de `3` Gio d’espace disque libre.
Les commandes seules ne remplacent pas cette surveillance.
Ces limites ne mesurent aucune performance de lecture ou d’ajustement d’image.

1. Créer les états déclarés dans une sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py demo local/refus-par-groupe-demo/fixture
$LASTEXITCODE
```

**À vérifier.** Une création complète rend `0` et écrit `fixture.json`.
Le schéma `gar-stellar-parity-refusal-fixture-1` identifie les états fictifs, sans pixels ou ajustement.
Ses décisions sont déclarées ; aucune réussite d’un moteur de mesure n’est testée.

2. Calculer l’empreinte du seul rapport à lire.

```powershell
$empreinte = (Get-FileHash .\local\refus-par-groupe-demo\fixture\fixture.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** SHA-256 donne un code de `64` caractères hexadécimaux lié aux octets du fichier.
L’empreinte attendue doit correspondre au fichier choisi ; aucun autre rapport n’est recherché.

3. Diagnostiquer ce rapport vers une autre sortie neuve.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_stellar_parity_refusals.py diagnose local/refus-par-groupe-demo/fixture/fixture.json --expected-sha $empreinte --output local/refus-par-groupe-demo/diagnostic
$LASTEXITCODE
```

**À vérifier.** Un diagnostic complet rend `0` et écrit `diagnosis.json`, `report.md` bilingue et `reasons.svg`.
Le code `0` indique une explication complète, avec les refus conservés.
Il ne signifie pas que toutes les mesures ou tous les recalages sont admis.
Les sources et le rapport sont vérifiés avant et après lecture.

4. Lire les comptes et l’explication textuelle enregistrée.

```powershell
$diagnostic = Get-Content .\local\refus-par-groupe-demo\diagnostic\diagnosis.json -Raw | ConvertFrom-Json
$diagnostic | Select-Object complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, recorded_decisions_authoritative, criteria_reevaluated, pixels_read, fit_performed, embedded_paths_followed | ConvertTo-Json
$diagnostic.counts | ConvertTo-Json
Get-Content .\local\refus-par-groupe-demo\diagnostic\report.md
```

**À vérifier.** Distinguer refus primaire, sensibilité refusée, sensibilités non exécutées, blocage de référence et contrôle tardif.
`reasons.svg` complète le rapport ; aucune information nécessaire ne dépend de sa couleur.

5. Lire les bloqueurs de référence et les refus de contrôle distincts.

```powershell
$diagnostic.reference_blockers | ConvertTo-Json -Depth 8
$diagnostic.registration_refusals | Where-Object inherited_reference_block -eq $false | ConvertTo-Json -Depth 8
$diagnostic.skipped_variants | ConvertTo-Json -Depth 8
```

**À vérifier.** Chaque bloqueur relie les profils refusés aux époques dépendantes ; les sensibilités non exécutées restent séparées.
Le filtre montre les refus de recalage sans blocage hérité.
Le catalogue `reason_catalog` peut répéter un motif à plusieurs niveaux ; ses occurrences ne comptent pas des causes physiques indépendantes.

## 4. Compter les objets sans multiplier les causes

| Objet de l’exercice déclaré | Quantité prévue |
|---|---:|
| Époques | `8` |
| Profils, cinq par époque | `40` |
| Groupes de mesure, quatre par profil | `160` |
| États de variante, cinq par groupe | `800` |
| États de recalage, quatre par époque | `32` |

La recette prévoit `794` variantes admises, `2` refusées et `4` non exécutées.
Elle prévoit `158` groupes de mesure et `38` profils admis.
Les `32` recalages comprennent `15` admissions, `16` indisponibilités héritées et `1` refus de contrôle tardif.
Parmi les admissions, `2` identités `E0` sont construites sans contrôle indépendant.
Les `16` indisponibilités proviennent de deux groupes de référence, chacun bloqué à huit époques.
Ces comptes décrivent cet exemple public ; ils ne reproduisent pas les nombres du rapport réel privé.

### Résultat de l’exercice JSON vérifié le 16 décembre 2026

Les sources stabilisées `89ad27cc` ont été publiées avant l’exécution.
L’export propre vérifie `783` contenus Git ; il exclut les `16` FITS publics historiques.
Les tests ciblés donnent `17` réussites et un contrôle sauté, en développement comme dans l’export propre.
Ce contrôle exige un lien symbolique indisponible dans cet environnement Windows.
Ces tests utilisent des états fictifs ; ils ne valident aucune mesure sur image.

La création et le diagnostic de l’exemple déclaré rendent `0`.
Les comptes constatés correspondent exactement à la recette ci-dessus.
Les lectures PowerShell des comptes, bloqueurs, refus tardifs et états non exécutés ont été vérifiées sur ces sorties publiques.
La reproduction propre utilise l’interpréteur préparé, avec les mêmes sous-commandes et arguments.
`complete`, `products_valid`, `sources_unchanged`, `inputs_unchanged` et `recorded_decisions_authoritative` valent `true`.
`criteria_reevaluated`, `pixels_read`, `fit_performed` et `embedded_paths_followed` valent `false`.
Les bornes sont recopiées avec leurs sources, sans réévaluer les admissions.
L’ancien atelier fictif S2D-10 a aussi été diagnostiqué sans refus enregistré.
Ce constat relit son rapport ; il ne répète pas ses calculs.

**Statut public du diagnostic réel.** Le diagnostic autorisé du JSON conservé est exécuté et complet.
La fidélité des états et la conservation des empreintes ont été vérifiées.
Les détails, valeurs et graphiques réels restent privés.
Aucune cause physique, correction instrumentale ou qualification scientifique nouvelle n’est établie.

## 5. Dépanner sans réadmettre une mesure

| Symptôme | Vérification utile | Résultat attendu |
|---|---|---|
| Code `2` | Lire le message et conserver les fichiers partiels | Incident technique explicite, sans diagnostic complet annoncé |
| Empreinte différente | Vérifier le rapport explicitement choisi | Arrêt ; ne pas substituer silencieusement un autre fichier |
| Sortie déjà présente | Choisir une nouvelle sortie sous `local/` | Ancien essai conservé |
| Rapport incomplet ou invalidé | Consulter son état enregistré | Refus de le présenter comme diagnostic complet |
| Groupe sans `R/T` | Lire ses bloqueurs de référence | Absence conservée, sans transformation inventée |
| Valeur absente | Lire le libellé et la raison | Aucune valeur zéro ajoutée |
| Raison non mappée | Conserver son texte exact | Explication partielle explicite |

Le validateur refuse aussi les doublons, nombres non finis, variantes manquantes et états incohérents.
Un nombre non fini, tel qu’un infini, ne constitue pas une mesure acceptable dans ce rapport.
Ne pas changer le modèle, les guides, les seuils ou la référence pour obtenir davantage d’admissions.
Expliquer un refus ne fournit pas un correctif instrumental.

## 6. Garder les limites et la confidentialité

Les résultats détaillés réels, valeurs, coordonnées, chemins et nouveaux graphiques restent dans `local/` ignoré.
Le public reçoit cet exemple fictif et un statut générique du diagnostic autorisé.
Le diagnostic ne lit aucune image, ne recherche aucun mobile et ne produit aucune nouvelle candidature.
Il ne qualifie ni UTC, identité, WCS, photométrie, instrument ou mouvement.
UTC est une référence de temps ; WCS relie des pixels à des coordonnées célestes.
La photométrie mesure la lumière.
`T1` et la fouille générale restent ouverts.

**Petite vérification.** Un contrôle obligatoire refusé dans `E0` peut-il bloquer les huit recalages de son groupe ? Oui.
Ses huit conséquences deviennent-elles huit causes physiques démontrées ? Non.
Une valeur absente vaut-elle zéro ? Non.

Le [chapitre 80 du tutoriel](TUTORIEL.md#80-expliquer-un-refus-sans-refaire-la-mesure) reprend le parcours accompagné.
Aucun audit WCAG, certificat, niveau scolaire vérifié ou essai débutant n’est annoncé.
