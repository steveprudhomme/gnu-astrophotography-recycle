# Essayer le raccord FITS par groupe avec des fichiers fictifs

[English version](en/ESSAI-FITS-PAR-GROUPE.md).

**But.** Vérifier la lecture native FITS, puis mesurer et recaler un atelier entièrement fictif avec les parents figés.
Le [plan S2D-10](../ROADMAP.md#t1-s2d-10--essai-guidé-limité-sur-copies-fits-réelles) fixe le périmètre avant le code.
La présente procédure utilise seulement les fichiers créés par `qualify-reader` et `demo`.
Elle ne demande aucun FITS personnel, accès USB ou service astronomique.
Les nouveaux résultats, vignettes, en-têtes, coordonnées et chemins de l’essai réel restent privés.
Les anciennes exceptions de données publiques ne s’étendent pas à ces nouveaux produits.

Le parcours vise un débutant, dès 10 ans avec de l’aide pour préparer les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.
Le début du secondaire reste un repère de rédaction distinct, sans niveau validé.
Imagine une feuille quadrillée rangée dans une enveloppe.
Avant de mesurer ses dessins, il faut vérifier que la lecture conserve les cases et leurs valeurs.
On vérifie ensuite les mesures et le rapprochement entre plusieurs feuilles, sans changer les méthodes antérieures.

## 1. Distinguer trois preuves et une autorisation

| Élément | Ce qu’il signifie | Ce qu’il ne signifie pas |
|---|---|---|
| Bilan S2D-9 | Domaine guidé NPY fictif testé selon ses critères | Reçu autorisant des observations réelles |
| Rapport `qualify-reader` | Quatre cas logiciels FITS vérifiés avec sources et dépendances courantes | Tous les formats FITS ou un instrument qualifiés |
| Atelier `demo` mesuré | Exécution ouverte sur des FITS inventés | Nouveau réservé indépendant ou réussite présumée |
| Autorisation limitée du plan | Permission explicite pour les seules copies déjà sélectionnées | Autorisation de fouille générale ou de publication des nouveaux détails réels |

NPY est un format de tableaux NumPy ; FITS est un format astronomique contenant des en-têtes et des données.
Un en-tête contient des renseignements décrivant le fichier.
Une empreinte est un code calculé sur les octets pour contrôler leur conservation.
Le nouveau raccord exige des preuves courantes et intactes ; il ne réécrit pas le verdict historique NPY.
Les parents `fit_star`, `adapt_profiles` et `register_epoch` restent figés.
Ils mesurent, transmettent les groupes, puis recalent leurs coordonnées.
Aucune commande `gar` n’est ajoutée.

## 2. Comprendre la lecture native

| Mot ou convention | Sens dans cet atelier |
|---|---|
| `x` | Indice de colonne, en commençant à zéro |
| `y` | Indice de ligne, en commençant à zéro |
| Forme NumPy | `[NAXIS2,NAXIS1]` : lignes, puis colonnes |
| `BSCALE`, `BZERO` | Échelle et décalage déclarés pour convertir les valeurs stockées |
| Valeur décodée | `BSCALE × valeur stockée + BZERO`, appliqué une seule fois |
| `float64` | Représentation numérique à virgule flottante sur 64 bits |
| Parité | Groupe d’indices pairs ou impairs de ligne et de colonne |
| Alias | Autre nom pour une même mesure ou étoile, sans changer son rôle |

Le lecteur reprend les fonctions historiques de prélecture d’en-tête et de lecture d’image.
Il effectue la prélecture avant les pixels, puis une lecture de pixels par pose, en lecture seule.
Il n’utilise pas de memmap, une liaison directe entre un tableau et le fichier.
Astropy applique l’échelle une fois ; le raccord copie ensuite les valeurs en `float64`.
Il ne faut pas appliquer cette échelle une deuxième fois.
Aucun retournement, transposition, dématriçage, interpolation, rotation ou conversion de couleur n’est ajouté.
Transposer échange lignes et colonnes ; dématricer reconstruit une image couleur depuis une mosaïque.
La lecture conserve les indices natifs au lieu de déduire une orientation physique depuis l’en-tête.

Les quatre groupes sont `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Ils utilisent `(ligne modulo 2, colonne modulo 2)`.
Modulo `2` donne le reste de la division par deux : `0` pour pair, `1` pour impair.
Ces noms ne démontrent aucune couleur physique ou identité stellaire.
`BAYERPAT` et l’orientation physique ne sont pas qualifiés par ce raccord.

![Schéma fictif : quatre contrôles du lecteur, atelier FITS ouvert, puis mesures et recalages par groupe sans publication de résultats réels](images/essai-fits-par-groupe.svg)

**Lire sans image.** Quatre petits fichiers fictifs vérifient axes, valeurs et parités.
L’atelier ouvert produit ensuite huit FITS fictifs et leurs guides.
Le lecteur conserve les valeurs natives et applique l’échelle une seule fois.
Les quatre groupes passent ensuite dans les modèles figés, sans centre ou transformation globale.
La branche de l’essai limité reste privée ; aucun résultat réel n’est représenté.
Ce dessin n’est ni une photo, un résultat mesuré ou une capture d’application.

## 3. Vérifier quatre petits cas avant l’atelier

Les quatre fichiers de contrôle ont `64` lignes et `80` colonnes.
Le motif asymétrique distingue les deux axes ; une inversion ne doit pas produire le même tableau.
Les formules suivantes décrivent uniquement ces contrôles inventés.

| Cas fictif | Valeurs stockées ou motif | Valeurs décodées attendues |
|---|---|---|
| Entier signé, échelle neutre | `p=3*x+181*y-5000`, échelle `(1,0)` | `p` |
| Entier signé, échelle active | Même `p`, échelle `(2,100)` | `2*p+100` |
| Flottant | `3*x+181*y+0.125` | Même formule |
| Entier non signé sur 16 bits | `3*x+181*y+32768` | Même formule, sans seconde application du décalage |

Les valeurs choisies sont représentables exactement dans ces cas.
Le rapport vérifie leur égalité, les dimensions, les axes, les parités et les descripteurs avant/après.
Un descripteur rassemble les renseignements de structure utilisés pour contrôler la lecture.
Ces contrôles ne remplacent ni une calibration instrumentale ni l’examen d’autres variantes FITS.
Ils ne modifient aucun seuil de mesure.

## 4. Mesurer l’atelier ouvert, sans présumer les admissions

`demo` crée huit FITS de `288 × 288` pixels, chacun avec cinq étoiles et des guides fournis.
Le fond vaut `7000` ADU et le coefficient de flux intégré `230000` ADU.
ADU est l’unité numérique de l’image, sans conversion directe en photons.
Ce coefficient n’est pas la somme des seuls pixels échantillonnés.
La largeur gaussienne vaut `2.2` pixels ; le bruit normal a un écart type de `150` ADU.
Gaussien, ou normal, décrit une forme en cloche ; l’écart type décrit son étalement.
Les graines, ancres et mouvements sont fixés dans le plan.
Une graine permet de reproduire un tirage de bruit.
Le générateur utilise une intégrale séparable par `erf`, indépendante du PRF de production.
`erf` est une fonction mathématique employée ici pour intégrer la gaussienne sur chaque pixel.

| Objet du périmètre | Calcul | Nombre prévu, sans admission présumée |
|---|---|---:|
| Poses | `8` fichiers | `8` |
| Profils | `8 × 5` étoiles | `40` |
| Groupes de mesure | `40 × 4` | `160` |
| États de variante | `160 × 5` | `800` |
| États de recalage | `8 × 4` | `32` |

Un profil décrit une étoile dans une pose ; chaque groupe possède son centre et sa forme propres.
Une variante est un ajustement de vérification prévu à l’avance.
Un état non exécuté n’est pas une mesure nulle.
Les trois repères `F1/F2/F3` calculent chaque recalage ; les contrôles `C1/C2` le vérifient sans participer au calcul.
Un recalage rapproche des coordonnées par rotation et déplacement, sans changer l’échelle.
Les quatre groupes gardent leur propre `R/T` ; aucune moyenne entre groupes n’est produite.
Le centroïde des trois repères reste une moyenne interne au groupe, sans position globale entre groupes.

Le triangle doit garder une hauteur minimale de `20` pixels, son RMS `<=1.5` pixel et chaque contrôle `<=1.5` pixel.
RMS est la racine de la moyenne des carrés des résidus des repères.
Un résidu est la distance entre un point transformé et sa référence.
Les critères du modèle de mesure restent eux aussi inchangés.
Une référence refusée bloque son groupe sans remplacement, même si les mesures suivantes sont admises.
`E0` réutilise ses propres mesures ; son identité est construite et non indépendante.
Le marqueur d’extrapolation d’un contrôle est descriptif, sans nouveau seuil de refus.

### Garder les alias et les rôles

Le plan conserve une table entre les labels sources et les labels canoniques exigés par les parents.
Les alias ne changent ni le guide, ni l’étoile, ni le rôle de calcul ou de contrôle.
Ils sont enregistrés pour permettre le retour aux labels sources.
Le raccord ne modifie pas les variables globales des anciens modèles.
Les noms d’un exemple fictif ne servent pas à sélectionner des remplaçants dans des données personnelles.

## 5. Exécuter les trois phases sur des fichiers fictifs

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

### Résultats fictifs vérifiés le 16 décembre 2026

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






## 6. Dépanner et garder les résultats à leur portée

| Symptôme | Action et résultat à vérifier |
|---|---|
| Code `2` à une étape | Arrêter l’atelier ; conserver le message et les fichiers partiels |
| Rapport du lecteur non courant ou différent | Conserver l’incident ; ne pas contourner le contrôle |
| Qualification NPY absente ou non positive | Revenir aux preuves existantes du chapitre 78, sans inventer un reçu |
| Empreinte différente, plan incomplet ou sortie existante | Garder l’incident ; utiliser un plan valide et une sortie neuve |
| Profil scientifique refusé, code `0` | Lire son groupe, ses causes et les états non exécutés |
| Référence refusée | Lire les groupes indisponibles ; ne pas changer la référence après résultat |

Un incident technique invalide les produits ; les poses non traitées gardent leur raison, sans faux profil.
Un bilan complet peut rendre `0` avec des refus scientifiques.
Ce code ne constitue ni qualification physique ou autorisation de publier les détails réels.
Les nouveaux nombres d’admission réels, vignettes, en-têtes, coordonnées et chemins personnels restent privés.
Une mise à jour publique se limite à la procédure, aux résultats fictifs et au statut autorisé de l’essai.

Les résidus de contrôle sont internes ; ils ne mesurent pas une erreur absolue sur le ciel.
UTC, l’instant représentatif et le milieu d’exposition ne sont pas qualifiés.
UTC est une référence de temps ; une heure déclarée ne suffit pas pour en déduire une vitesse.
Aucune identité, comète, nouveau candidat, trajectoire, WCS ou photométrie n’est qualifié.
WCS relie des pixels aux coordonnées du ciel ; la photométrie mesure la lumière.
Le jalon `T1` et la grande fouille restent ouverts.

**Petite vérification.** Astropy a appliqué `BSCALE/BZERO` ; faut-il les appliquer de nouveau ? Réponse : non.
Les quatre contrôles du lecteur servent précisément à vérifier cette lecture native.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucun audit d’accessibilité, essai débutant ou certificat de conformité n’est annoncé.
