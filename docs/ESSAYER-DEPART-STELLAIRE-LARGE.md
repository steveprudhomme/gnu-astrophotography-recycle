# Essayer une largeur initiale plus grande pour les étoiles

[English version](en/ESSAYER-DEPART-STELLAIRE-LARGE.md).

**But.** Vérifier une seule hypothèse : commencer l’ajustement avec `sigma_x=sigma_y=3.5` pixels, au lieu de `2`.
Le centre initial reste au guide fourni ; `rho`, lien entre les deux directions de la forme, reste initialement `0`.
Le [plan T1-S2D-4](../ROADMAP.md#t1-s2d-4--essayer-un-départ-stellaire-plus-large-avec-un-autre-réservé) fixe ce changement avant les nouveaux calculs.
**Ce départ plus large est une hypothèse, pas une amélioration démontrée.**

Imagine un gabarit souple posé sur une tache lumineuse.
Sa forme de départ peut être étroite ou plus étalée avant que les mêmes règles l’ajustent.
Le nouveau profil commence une seule fois avec la forme plus étalée.
Il ne choisit pas après coup le meilleur résultat entre deux départs.

Le parcours vise les débutants, dès 10 ans avec de l’aide pour les outils.
Cet objectif reste distinct d’un essai enfant, d’un niveau scolaire vérifié ou d’une certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.

**Parcours ouvert vérifié.** L’export propre `9845646` termine les deux commandes avec deux codes `0`.
Les contrôles intégrés comptent 402 réussites, dont 123 nouveaux tests, avec deux sauts de liens Windows.
Ils sont exécutés sans avertissement dans l’environnement préparé.
**Nouveau réservé : critères requis satisfaits.** Le reçu admet `120/120` centres nominaux, `21/21` recalages hors référence et zéro centre sur 64 témoins.
Cette qualification interne porte sur le protocole déclaré ; elle ne valide pas un modèle physique ou une identité stellaire.
**Reprise du 14 décembre 2026.** La passe locale s’achève avec le code `0` et une intégrité finale vérifiée.
Les critères stellaires ne sont pas satisfaits ; les comparaisons dépendantes restent indisponibles et `T1` reste ouvert.
Les mesures réelles détaillées restent privées.

## 1. Comprendre le changement

| Terme | Sens ici |
|---|---|
| Guide | Position approximative fixée avant le calcul |
| Initialisation | Valeurs données au modèle avant son premier ajustement |
| Optimiseur | Calcul qui cherche les paramètres du modèle |
| Convergence | Condition d’arrêt numérique atteinte ; les autres critères du profil restent requis |
| Résidu | Différence entre une valeur des données et celle du modèle |
| Sigma | Paramètre d’étalement de la forme gaussienne, exprimé ici en pixels natifs |
| `rho` | Paramètre sans unité décrivant le lien entre les directions x et y de la forme |
| Pixel natif | Case de l’image d’origine, avant agrandissement d’affichage |
| PRF | Modèle qui intègre la lumière sur toute la surface d’un pixel |
| Borne | Limite que l’ajustement ne peut pas dépasser |
| Variante de sensibilité | Autre calcul fixé pour examiner la stabilité du centre |
| Jeu ouvert | Cas connu pendant le développement |
| Banc réservé | Autres données dont les réponses sont comparées après scellement des prédictions |
| Reçu de qualification | Bilan lié au profil, aux sources et aux paramètres exacts |

`sigma_x` et `sigma_y` décrivent les deux directions du quadrillage.
Leur valeur initiale `3.5` ne devient pas une largeur finale imposée.
Elle ne désigne ni le rayon de recherche ni la largeur à mi-hauteur, appelée FWHM.
Le guide reste le centre de départ ; aucune recherche de pic n’est ajoutée.

L’ancien profil S2D-3 reste conservé avec son échec de `118/120` récupérations requises.
Ses deux variantes de rayon 10 à réponse nulle restent des refus.
Cette observation ne suffit pas à établir la cause numérique complète de leur arrêt.
L’ancien [guide des étoiles PRF](MESURER-ETOILES-PRF.md) conserve les résultats et explique le modèle commun.

## 2. Comparer ce qui change et ce qui reste fixé

| Élément | Profil S2D-3 conservé | Nouveau profil S2D-4 |
|---|---|---|
| Largeurs initiales `sigma_x`, `sigma_y` | `2`, `2` | `3.5`, `3.5` |
| Centre initial | Guide fourni | Guide fourni |
| `rho` initial | `0` | `0` |
| Départs par variante principale | Un seul | Un seul |
| Bornes de largeur | `0.5` à `4` pixels | `0.5` à `4` pixels |
| Bornes de décalage du guide | `±6` pixels par coordonnée | `±6` pixels par coordonnée |
| Bornes de `rho` | `-0.8` à `+0.8` | `-0.8` à `+0.8` |
| Fenêtre native | `49×49` pixels | `49×49` pixels |
| Saturation masquée | `65000` ADU | `65000` ADU |
| Variantes obligatoires | `9` | `9` |

ADU désigne la valeur numérique du FITS, sans luminosité physique calibrée.
Les neuf variantes conservent rayons 12, 10 et 14, masque dilaté, fonds constants et quatre parités Bayer séparées.
Une parité groupe les pixels selon les indices pairs ou impairs des lignes et colonnes.
Les variantes de parité partent encore du centre primaire et gardent sa forme fixée.
Elles ne repartent donc pas avec une nouvelle forme de largeur `3.5`.

Poids, masque, fond, solveurs, tolérances, budgets d’appels et critères gardent les valeurs S2D-3.
Les covariances conditionnelles gardent 15 paramètres, 13 pour les fonds constants et 6 par parité seule.
Conditionnelle signifie que certaines hypothèses, dont les poids et le modèle, restent fixées dans ce calcul d’incertitude.
Le garde `RSS pondéré/degrés de liberté ≤5` reste un proxy, sans χ² calibré.
RSS désigne la somme des carrés des résidus pondérés ; les degrés de liberté retranchent les paramètres aux échantillons utilisés.
Chaque variante doit rester à distance au plus `0.5` pixel du primaire.
Le RMS des trois étoiles et chaque résidu des deux contrôles restent limités à `1.5` pixel.
RMS est une moyenne quadratique des distances.

## 3. Reconnaître le nouveau profil et ses preuves

L’identifiant est `guided_stellar_prf_wide_start_v1`.
Le type de bilan est `conditional_guided_stellar_measurement_wide_start`.
La version préparée est `0.17.0-alpha.10`, avec l’équivalent Python `0.17.0a10`.
Plans et reçus gardent un schéma strict `1.0` ; un même numéro de schéma ne rend pas les profils interchangeables.
L’ancien reçu S2D-3 ne qualifie pas le nouveau profil.
Les nouvelles sources et leurs paramètres doivent correspondre au reçu courant avant toute mesure réelle.

Le nouveau code reste séparé dans `guided_stellar_prf_wide_start.py` et `measure_guided_stars_wide_start.py`.
Les anciens fichiers, leurs refus et leurs résultats ne sont pas réécrits.
Un départ plus étalé peut conduire ailleurs ; ses admissions et ses échecs doivent tous être conservés.

## 4. Séparer les trois jeux de données

| Jeu | Rôle et limites |
|---|---|
| Nouveaux essais ouverts par intégrales `erf` | Examiner les décalages de guide et les neuf variantes avec des valeurs indépendantes |
| Exercice ouvert de pipeline | Reproduire les commandes sur des FITS fictifs historiques, dans de nouvelles sorties |
| Nouveau réservé | Décider la qualification du profil après gel, avec une autre constellation et une autre graine |

La fonction `erf` permet ici de calculer séparément des intégrales gaussiennes dans les nouveaux essais ouverts.
Leur graine est `2026121311` ; le nouveau réservé utilise `2026121310`.
Une graine fixe les choix du générateur pour rendre une construction reproductible.
Ces graines et les nouveaux repères ne réutilisent pas les réponses du précédent réservé.
Les huit familles, critères, amplitudes et cas de saturation restent ceux du protocole déclaré.
Des résultats différents entre deux réservés ne suffisent pas à attribuer leur écart à l’initialisation seule.
Chaque réservé décide seulement du profil et des données scellés pour cet essai.

Les prédictions réservées doivent être complètes, enregistrées et hachées avant lecture des réponses.
Le seuil de décision reste `120/120` récupérations, erreur au plus `0.5` pixel et biais médian vectoriel au plus `0.15` pixel.
Il exige aussi zéro centre admis sur 64 témoins et `21/21` recalages nominaux hors référence.
Un refus compte comme non-récupération ; les petites erreurs des seuls centres admis ne compensent pas les refus.
La référence `E0` reste une identité par définition, séparée des contrôles indépendants.

## 5. Préparer et lancer l’exercice ouvert

Préparer les outils avec le [guide d’installation](../INSTALL.md) et le [parcours débutant](DEMARRER-DE-ZERO.md).
Ouvrir PowerShell dans le dossier du projet, avec `.venv/` et `examples/` présents.
Choisir des sorties inexistantes ; conserver les précédents essais.
Prévoir au moins `3.5` Gio de disque libre, soit 3 Gio plus 512 Mio, et la réserve mémoire exigée.
Les tableaux estimés, travail d’ajustement compris, restent sous 256 Mio ; la mémoire disponible doit couvrir l’estimation plus 1 Gio.

1. Créer un atelier fictif neuf pour le nouveau profil.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --make-demo local/etoiles-prf-large-demo
$LASTEXITCODE
```

**À vérifier.** L’atelier contient `inputs/`, `preparation/`, `diagnostic-plan.json`, `diagnostic/` et `plan.json`.
Les rôles fictifs restent `F={F1,F2,F3}` et `C={C1,C2}`, avec tous les guides fournis.
Le fichier de réponses ne choisit aucun guide.

2. Mesurer les profils dans une nouvelle sortie.

```powershell
.\.venv\Scripts\python.exe examples/measure_guided_stars_wide_start.py --plan local/etoiles-prf-large-demo/plan.json --output local/etoiles-prf-large-mesures
$LASTEXITCODE
```

**À vérifier.** Les produits gardent les noms S2D-3, avec `measurement.json`, deux CSV, huit vues et la figure de recalage.
Les fichiers de progression ne constituent pas une admission avant le contrôle final d’intégrité.

3. Afficher l’identité du profil et les états du bilan.

```powershell
$bilan = Get-Content .\local\etoiles-prf-large-mesures\measurement.json -Raw | ConvertFrom-Json
$bilan | Select-Object profile_id, record_kind, execution_complete, accepted_star_count, accepted_nonreference_registration_count, reference_identity_accepted, all_inputs_unchanged, all_generated_products_invalidated, qualification_admitted, comet_fit_run, motion_validated, identities_confirmed, astrometry_qualified, clock_qualified, exit_code
$bilan.parameters | Select-Object initial_sigma_pixels, initial_rho, sigma_bounds_pixels, centre_offset_bounds_pixels, rho_bounds
```

**À vérifier.** `profile_id` identifie le nouveau profil et `initial_sigma_pixels` vaut `3.5`.
La borne de largeur reste `[0.5, 4]` ; l’identité du profil ne constitue pas son admission scientifique.

### Lire le résultat ouvert observé

Le rapport admet 40 profils sur 40 et leurs 360 variantes, puis sept recalages hors référence.
L’identité `E0` est admise séparément ; ses résidus nuls restent définis par construction.
Les sources et données contrôlées restent intactes ; aucun produit n’est invalidé.
`qualification_admitted` vaut `false` pour ce plan ouvert, qui ne présente pas de reçu réservé.
Ce champ décrit ce plan ouvert sans reçu ; le nouveau verdict réservé est présenté séparément ci-dessous.
Comète, mouvement, identités, horloge et astrométrie restent non qualifiés.

| Quantité dans cet exercice ouvert | Maximum observé arrondi | Limite |
|---|---|---|
| Dispersion conditionnelle du centre, toutes variantes | `0.002800` pixel | `0.5` pixel |
| Écart des variantes au centre primaire | `0.005682` pixel | `0.5` pixel |
| RMS des trois étoiles hors référence | `0.001543` pixel | `1.5` pixel |
| Résidu de contrôle hors référence | `0.004238` pixel | `1.5` pixel |

Ces nombres décrivent des images fictives ouvertes et les hypothèses du modèle ; ils ne mesurent pas la précision physique du Seestar.

![Cinq vignettes entièrement fictives du nouveau profil : guides en croix et centres conditionnels admis en cercle à E0](images/etoiles-prf-large-exemple-epoque-0.png)

**Lire sans image.** Les cinq profils `F1`, `F2`, `F3`, `C1` et `C2` portent chacun un cercle d’admission et une croix de guide.
Une croix rose signalerait un centre refusé ; formes et texte donnent l’état, avec couleur en complément.
Les pixels sont agrandis par voisin proche et le contraste est réglé séparément pour chaque vignette.
Une zone blanche ne démontre pas à elle seule une saturation.
Cette image copie sans modification une sortie fictive du nouveau parcours ; ce n’est pas une capture d’écran.

![Recalages du nouveau parcours fictif : carrés E0 d’identité et cercles admis E1 à E7, sous la limite 1.5 pixel](images/etoiles-prf-large-exemple-controles.png)

**Lire sans image.** Deux résidus par époque restent sous la limite de `1.5` pixel.
Le maximum hors référence vaut environ `0.004238` pixel ; les carrés `E0` restent des identités définies par construction.
Les cercles représentent une admission et les croix représenteraient un refus.
Le graphique plafonne les valeurs au-delà de 4 pixels ; le JSON conserve les valeurs exactes.
Les images décrivent ce parcours ouvert ; elles ne démontrent pas une amélioration sur le nouveau réservé.

La création prend environ `2.598` secondes, puis la mesure `15.266` secondes dans l’environnement préparé.
L’estimation des tableaux est 48 Mio ; elle ne représente pas le pic mémoire observé.
Ces durées dépendent de la machine et ne prédisent pas une analyse d’archives.
Elles ne constituent pas un essai comparatif contrôlé de vitesse entre les deux initialisations.
Les dépendances préparées sont réutilisées, avec configuration et cache Astropy redirigés par leur API contextuelle.
Cette API est l’interface du logiciel qui règle temporairement ces emplacements, sans supposer que `XDG_CONFIG_HOME` fonctionne sous Windows.
Le parcours utilise seulement les FITS fictifs générés ; il ne vérifie pas une installation Windows vierge.

Un premier export incomplet est conservé ; l’export canonique corrige le contrôle des fins de ligne CRLF de 56 anciens fichiers.
Ses 745 fichiers correspondent aux octets Git publiés ; les calculs rapportés proviennent de cet export vérifié.
CRLF et LF désignent deux écritures des fins de ligne ; cette distinction de fichiers ne modifie pas les critères scientifiques.

## 6. Lire les états sans conclure trop tôt

Un code `0` décrit une exécution complète ; il ne garantit pas 40 profils admis.
Les admissions, sept comparaisons hors référence possibles et l’identité `E0` restent séparées.
Un code `2` conserve un résultat partiel ; un code `1` signale un refus ou une erreur globale.
Une erreur de syntaxe peut aussi rendre `2` avant tout rapport ; lire `usage:`.
Une source ou entrée modifiée invalide tous les produits, même ceux déjà écrits.

Les centres restent conditionnels au modèle ; une bonne convergence ne confirme pas une identité d’étoile.
Le recalage ne mesure aucun mouvement de comète et ne qualifie ni horloge UTC ni astrométrie absolue.
UTC est une échelle de temps internationale ; l’astrométrie rattache les positions aux coordonnées du ciel.
Un échec du nouveau réservé interdit la mesure réelle et reste un résultat à conserver.
Aucun réglage ultérieur ne peut qualifier ce même réservé après lecture de ses réponses.

## 7. Dépanner selon le symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| Ancien reçu refusé | Garder les profils séparés ; vérifier l’identité du reçu courant |
| Destination existante | Conserver l’essai ; choisir un nouveau nom |
| Réponse nulle ou variante refusée | Lire sa cause ; ne pas ajouter un départ ou changer une limite |
| Contrôle ou référence refusés | Conserver les comparaisons indisponibles ou refusées |
| Convergence annoncée mais profil refusé | Lire cohérence entre parités et critère de résidu, sans changer leurs limites |
| Comparaison indisponible | Garder cet état ; ne pas inventer de résidu de recalage |
| Allocation mémoire refusée | Garder l’essai ; examiner les ressources sans attribuer une cause non prouvée |
| Centre admis sur une mauvaise étoile | Garder la limite d’identité ; le profil seul ne confirme pas une correspondance |

Les commandes publiques directes n’intègrent pas les moniteurs privés de durée, mémoire résidente et engagement Windows.
Les essais scientifiques consignés préciseront les gardes et versions réellement utilisées.
L’environnement préparé peut être réutilisé ; cela ne démontre pas une installation Windows vierge.

**Petite vérification.** Un départ de `3.5` élargit-il la borne finale de largeur au-delà de `4` pixels ? Réponse : non.
Il change seulement le point de départ du nouveau profil.

## 8. Retracer le nouveau banc réservé

### Lire le verdict du nouveau réservé

Les neuf lots et leur agrégat sont scellés avant ouverture des réponses ; les prédictions sont complètes.
Le reçu conserve `qualification_passed=true`, `all_inputs_unchanged=true` et `all_sources_unchanged=true`.

| Scène nominale | Centres récupérés | Recalages hors référence admis |
|---|---|---|
| A1 | `40/40` | `7/7` |
| A2 | `40/40` | `7/7` |
| A3 | `40/40` | `7/7` |
| Total | `120/120` | `21/21` |

L’erreur maximale des 120 centres nominaux admis vaut environ `0.041392` pixel, sous `0.5` pixel.
La norme du biais médian vectoriel vaut environ `0.000285320` pixel, sous `0.15` pixel.
Les témoins donnent zéro centre accepté sur 64 ; cela ne mesure pas un taux général de fausses alertes dans les archives.
La référence refusée `S4` bloque ses comparaisons ; les mauvaises associations prévues dans `S5` bloquent les leurs.
Le rendu indépendant prend environ `281.302` secondes ; ce temps de génération ne représente pas un temps d’analyse d’archives.

Les stress gardent aussi leurs admissions biaisées.
Dans `S3`, sept centres sont admis, mais six seulement restent à moins de `0.5` pixel de la réponse.
Le centre `C1` de l’époque `1` est admis avec environ `0.551683` pixel d’erreur.
Dans `S5`, deux profils admis visent une autre étoile, à environ 20 pixels du centre attendu.
Ils concernent `C2` à l’époque `2` et `F2` à l’époque `3` ; leurs comparaisons sont refusées.
Ces résultats ne qualifient aucun domaine de stress supplémentaire et ne confirment aucune identité.

Le succès du nouveau réservé ne réécrit pas l’ancien échec S2D-3.
Les données différentes empêchent d’attribuer le passage de `118/120` à `120/120` à la seule initialisation.
Une passe réelle exige le reçu courant revu et épinglé à son plan, avec sources, paramètres et bibliothèques identiques.
Au point de contrôle du 13 décembre, la passe réelle restait différée avant décodage des pixels.
Son bilan reste distinct du banc fictif.

### Conserver l’incident de ressources du 13 décembre

| Porte | État du 13 décembre | Constat |
|---|---|---|
| Qualification numérique réservée | Admise | Critères, prédictions et empreintes requis satisfaits |
| Import numérique et ressources stables | Bloquée | Échec OpenBLAS lors d’un contrôle d’import |
| Mesure des huit copies réelles | Différée | Aucun FITS réel ouvert, aucune mesure réelle lancée |

Le vérificateur recompte le reçu et les empreintes avec la bibliothèque standard, sans import numérique.
Le moteur avait admis le garde `_receipt` exact avant pixels.
Un autre contrôle d’import s’arrête avec `Memory allocation still failed after 10 retries` dans OpenBLAS.
OpenBLAS est une bibliothèque de calcul numérique ; son import doit fonctionner avant la mesure.
La cause exacte de cette allocation refusée n’est pas établie.
Cet incident ne change pas le verdict mathématique du reçu et ne crée aucun résultat réel.

**Reprise prévue, après stabilisation des ressources :**

1. Vérifier l’environnement préparé et les imports, sans ouvrir de FITS.
2. Revérifier les empreintes, paramètres et bibliothèques du reçu courant.
3. Admettre le plan épinglé sous les mêmes gardes de ressources.
4. Reprendre uniquement la passe bornée sur les huit copies autorisées.

**À vérifier.** Les contrôles restent admis avant tout décodage ; chaque pose conserve ensuite état et intégrité finale.
Les prédictions et réponses déjà scellées ne sont pas rejouées ; aucun seuil ou source n’est modifié.
Ce tableau conserve l’état de l’incident au 13 décembre.
Sa cause d’allocation reste non démontrée, même lorsqu’un import ultérieur fonctionne.

### Reprendre le 14 décembre sans changer le modèle

Le [plan de reprise publié](../ROADMAP.md#reprise-du-14-décembre--terminer-ts2d4-08-sur-huit-copies-locales) fixe les mêmes huit copies et 40 guides.
Les copies actives correspondent maintenant à la version publiée ; le paquet et le module affichent `0.17.0a10`.
Un contrôle sans image importe les bibliothèques de calcul et admet le reçu exact.
Ce contrôle ne décode aucun pixel et ne change aucun paramètre.

Imagine deux vérifications avant un voyage : le trajet est préparé, et le véhicule doit aussi être prêt.
Ici, le reçu vérifie le protocole fictif déclaré ; les ressources permettent au programme de fonctionner.
Un import réussi ne mesure pas encore un centre stellaire réel.

1. Si les ressources suffisent, vérifier les sources gelées et les empreintes du reçu.
2. Si toutes les preuves concordent, admettre le plan épinglé avant pixels.
3. Lancer seulement la passe autorisée sur huit copies sous les gardes existantes.
4. Lire l’intégrité finale et les états des profils avant d’utiliser un centre.

**À vérifier.** Chaque pose doit conserver cinq états de profil ou une raison de traitement explicite.
Exécution terminée, admission et identité restent des constats différents.
La passe locale bornée s’achève avec le code `0` et une intégrité finale vérifiée.
Les profils stellaires ne satisfont pas les critères requis ; les comparaisons dépendantes restent indisponibles.
Comptes détaillés, positions et vues réelles restent privés ; le jalon `T1` reste ouvert.

| Porte du 14 décembre | Constat |
|---|---|
| Ressources et imports sans image | Contrôles admis avant pixels |
| Reçu réservé exact | Admis, avec mêmes sources, paramètres et bibliothèques |
| Exécution de la passe locale | Complète, intégrité finale vérifiée |
| Critères d’admission stellaire | Non satisfaits ; comparaisons dépendantes indisponibles |
| Comète, mouvement, identité, UTC et astrométrie absolue | Non qualifiés |

Le [tutoriel de reprise](TUTORIEL.md#73-reprendre-la-mesure-stellaire-sans-changer-les-règles) explique la lecture de ces états.
Un optimiseur peut annoncer une convergence tout en échouant à la cohérence entre parités ou à un critère de résidu.
Cette règle distingue un arrêt numérique de l’admission du profil.
Un profil de référence refusé rend les comparaisons dépendantes indisponibles.
Aucun résidu de recalage n’est mesuré pour une comparaison indisponible.
Un diagnostic distinct est nécessaire avant une autre expérience ; les critères existants restent fixés.
Aucun seuil, référence ou guide ne change ; le réservé connu n’est pas rejoué.

### Retrouver la procédure générique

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

## 9. Retrouver les références

GNU Astrophotography Recycle. (2026). *T1-S2D-4 — essayer un départ stellaire plus large, avec un autre réservé* [Protocole]. [Feuille de route](../ROADMAP.md#t1-s2d-4--essayer-un-départ-stellaire-plus-large-avec-un-autre-réservé).

GNU Astrophotography Recycle. (2026). *Mesurer cinq étoiles guidées et vérifier leur recalage* [Guide du profil conservé]. [Modèle, variantes et limites S2D-3](MESURER-ETOILES-PRF.md).

Les références primaires des bibliothèques restent dans les guides du [profil stellaire](MESURER-ETOILES-PRF.md#10-retrouver-les-sources) et de la [PRF intégrée](QUALIFIER-PRF.md#7-retrouver-les-sources).
La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA.
Aucun essai débutant, audit global ou revue ISO formelle n’est annoncé.
