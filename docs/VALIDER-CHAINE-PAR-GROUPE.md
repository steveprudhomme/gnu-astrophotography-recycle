# Valider la chaîne guidée sur des images fictives

[English version](en/VALIDER-CHAINE-PAR-GROUPE.md).

Version : `0.17.0-alpha.14`, écrite `0.17.0a14` pour Python.

**But.** Vérifier ensemble la mesure de centres par groupe et leur recalage contrôlé sur de nouveaux tableaux synthétiques.
Le [plan S2D-9](../ROADMAP.md#t1-s2d-9--chaîne-complète-guidée-sur-images-fictives-nouvelles) fixe la recette et les cibles avant le code.
L’entrée est une image numérique au format NPY, pas un fichier FITS.
Le parcours utilise des guides fournis avant l’ajustement ; il ne cherche pas automatiquement les étoiles.
Les modèles de mesure, l’adaptateur et le recalage antérieurs restent figés.
Les [centres par groupe](MESURER-PARITES-INDEPENDANTES.md) et le [recalage de coordonnées](RECALER-PAR-GROUPE.md) conservent leurs anciens résultats.

Le parcours vise un débutant, dès 10 ans avec de l’aide pour préparer les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.
Imagine une feuille quadrillée avec cinq taches lumineuses inventées.
On mesure les taches, puis on rapproche les positions de plusieurs feuilles.
Les contrôles servent à vérifier ce rapprochement sans participer à son calcul.

## 1. Comprendre chaque étape et chaque compte

| Terme | Sens dans cet atelier |
|---|---|
| Image NPY | Tableau de nombres NumPy représentant ici des pixels fictifs |
| Guide | Position de départ fournie avant l’ajustement |
| Profil | Ajustement décrivant une étoile fictive dans une image |
| Groupe de mesure | Une parité du profil, avec son centre et sa forme propres |
| Parité | Groupe d’indices pairs ou impairs de ligne et de colonne |
| Variante | Ajustement de vérification prévu à l’avance pour un groupe |
| Époque | Une image comparée à la référence dans une scène |
| Recalage de groupe | Rotation et déplacement calculés avec trois repères F de ce groupe |
| Contrôle C | Point qui vérifie un recalage sans participer à son calcul |
| Réponse | Valeur vraie inventée, conservée pour vérifier la prédiction |
| Manifeste | Fichier décrivant les entrées et leur provenance |
| Empreinte | Code calculé sur les octets pour contrôler leur conservation |
| Sceau | Liste d’empreintes liant les prédictions aux fichiers décrits |

Les groupes sont `parity_00`, `parity_01`, `parity_10`, `parity_11`.
Ils utilisent `(ligne modulo 2, colonne modulo 2)`, avec indices commençant à zéro.
Modulo `2` donne le reste après division par deux : `0` pour pair, `1` pour impair.
Ces noms ne démontrent aucune couleur physique ou identité stellaire.

| Objet compté | Calcul dans la recette | Total prévu |
|---|---|---:|
| Images | `3` scènes × `8` époques | `24` |
| Profils d’étoile | `24` images × `5` étoiles | `120` |
| Groupes de mesure | `120` profils × `4` groupes | `480` |
| États de variante | `480` groupes × `5` variantes | `2400` |
| États de recalage | `24` époques × `4` groupes | `96` |

Un groupe de mesure concerne une étoile ; un recalage utilise plusieurs étoiles dans une époque.
Ces deux comptes ne doivent donc pas être confondus.
Les anciens nombres des chapitres 76 et 77 ne deviennent pas les résultats de ce nouveau banc.

![Schéma explicatif : images NPY et guides alimentent quatre mesures, puis les repères F calculent des R/T vérifiés par C](images/chaine-par-groupe.svg)

**Lire sans image.** Les images fictives et les guides fournis entrent dans l’ajustement.
Chaque étoile conserve quatre groupes, avec cinq variantes chacun.
L’adaptateur transmet les centres et admissions, sans refaire l’ajustement.
Dans chaque groupe, `F1/F2/F3` calculent `R/T` ; `C1/C2` vérifient ensuite les résidus.
Les quatre transformations restent séparées.
L’encart représente uniquement un anneau de fond masqué, pas le disque central.
Ce dessin décrit le traitement ; il ne représente aucune image générée, admission ou capture d’application.

## 2. Lire la nouvelle recette d’images

Les trois scènes `A/B/C` contiennent chacune huit images de `384 × 384` pixels et cinq étoiles isolées.
`F1/F2/F3` sont les repères de calcul ; `C1/C2` sont les contrôles.
Les rôles et les guides sont fixés avant analyse.
Les guides utilisent seulement le mouvement de base prévu, arrondi au pixel avec `floor(v+0.5)`.
Cette expression arrondit ici vers l’entier le plus proche en relevant les demi-unités.
Aucun centre ajusté ou moyenne entre groupes ne fournit ces guides.
Les ancres, mouvements et graines exacts sont dans le plan lié en tête de page.
Une graine est un nombre permettant de reproduire un tirage de bruit.

| Paramètre fixé | Recette |
|---|---|
| Fond | Constant, `8000` ADU |
| Flux | Coefficient intégré `200000` ADU par groupe et étoile |
| Scène `A` | Largeur gaussienne `2` pixels partout ; sans bruit ajouté |
| Scènes `B/C` | Largeurs `1.6,2.1,2.8,2.3` pixels dans l’ordre des quatre groupes |
| Bruit de `B/C` | Normal indépendant, écart type `250` ADU ; un tableau tiré par image |
| Corrélation x/y | Nulle dans les profils générés |
| Intégration indépendante | Gauss–Legendre `32/64` ; ordre `64` conservé |
| Écart d’intégration maximal | `<=0.0001` ADU après somme des cinq étoiles, avant bruit et masque |

ADU est l’unité numérique de l’image ; elle ne représente pas directement un nombre de photons.
Le coefficient intégré n’est pas la somme des seuls pixels échantillonnés d’un groupe.
Gaussien, ou normal, décrit ici une forme en cloche ; l’écart type décrit son étalement.
L’intégration additionne la lumière sur la surface de chaque pixel.
Le générateur indépendant ne réutilise ni le PRF de production, ni un ancien générateur ou tableau.
PRF désigne ici le modèle de réponse intégré dans les pixels.
Les différences entre groupes et leurs mouvements sont inventés, sans modèle physique des couleurs du Seestar.

### Comprendre le défaut volontaire de C/E0

Un masque indique quels pixels ne doivent pas participer au calcul.
`NaN` est une valeur numérique indéfinie ; elle n’est pas remplacée par zéro.
Dans `C/E0`, seuls les pixels de `parity_10` sont masqués dans l’anneau de fond de `F2`.
Cet anneau comprend les rayons `16` à `24` pixels autour du guide.
Le disque central n’est pas masqué.
Un disque masqué ferait aussi bloquer des groupes sains par la dilatation historique.
Dilater un masque élargit la zone exclue autour des pixels concernés.
Le but est de rendre le fond insuffisant pour ce seul groupe de cette étoile de référence.

Le lecteur NPY accepte exactement le masque déclaré.
Il refuse tout autre `NaN`, infini, saturation `>=65000`, type, forme ou longueur de fichier incorrects.
Cette vérification NPY ne qualifie aucun lecteur FITS.

## 3. Relier les parents sans les modifier

Le traitement appelle les fonctions figées `fit_star`, `adapt_profiles` et `register_epoch`.
La première mesure les groupes ; la deuxième extrait leurs résultats ; la troisième recale les coordonnées.
Les modèles conservent cinq variantes par groupe, leurs critères et leurs refus.
Un primaire refusé laisse ses quatre sensibilités non exécutées ; une sensibilité est une variante de vérification.
Un état non exécuté ne vaut pas une mesure nulle.
Un profil complet exige quatre groupes admis.

Chaque recalage utilise trois repères F et vérifie deux contrôles C, sans remplacement ou recherche d’association.
La hauteur du triangle doit rester à `>=20` pixels, son RMS à `<=1.5` pixel et chaque contrôle à `<=1.5` pixel.
RMS est la racine de la moyenne des carrés des résidus des repères.
Un résidu est la distance entre un point transformé et sa référence.
`C1` est intérieur au triangle de référence ; `C2` est extérieur et porte un marqueur descriptif d’extrapolation.
Ce marqueur ne crée aucun nouveau seuil de refus.
La formule est `référence = R × courant + T`, avec rotation et déplacement sans changement d’échelle.
Chaque groupe garde son propre `R/T`, sans moyenne entre groupes.
Le centroïde interne des trois repères est une moyenne au sein d’un groupe, pas une position globale entre groupes.

`E0` réutilise exactement ses propres mesures comme référence.
Ses identités admissibles sont construites et ne sont pas des contrôles indépendants.
La référence refusée de `C/parity_10` bloque ce recalage aux huit époques, sans repère de secours.
Les groupes sains restent examinés ; aucun résultat refusé ne disparaît.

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



## 4. Distinguer les cibles et les résultats

| Domaine | Cibles fixées avant calcul, sans réussite présumée |
|---|---|
| Mesures de `A/B` | `80` profils, `320` groupes et `1600` variantes admis |
| Erreurs de centre de `A/B` | Maximum `<=0.5` pixel et norme du biais médian `<=0.15` pixel par scène et groupe |
| Recalages de `A/B` hors `E0` | `56/56` groupes, `14/14` époques et erreur maximale `<=0.5` pixel sur `280` sondes vraies |
| Mesures de `C` | `F2/parity_10/E0` refusé, quatre variantes non exécutées ; `39` autres profils et `159` autres groupes admis |
| Recalages de `C` | Huit états `parity_10` indisponibles ; `24` autres états admis |
| Totaux de mesure | `119` profils et `479` groupes admis |
| Totaux de recalage | `88` admis, `8` indisponibles ; `11` identités `E0` construites |

Une erreur de centre compare le centre ajusté à la réponse inventée de son propre groupe.
Une erreur de transformation compare des positions vraies transformées aux positions vraies de référence.
Les résidus des repères et contrôles utilisent les mesures ; ils ne sont pas ces deux erreurs de vérité.
Le biais médian réunit les médianes des erreurs `x` et `y` ; sa norme est la longueur de ce vecteur.
Les erreurs et biais restent séparés par scène et groupe.
Une petite statistique mélangée ne prouve pas un biais physique nul.
Aucune covariance entre groupes ou incertitude physique complète n’est qualifiée.

## 5. Dépanner et lire la portée

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Garder l’essai ; choisir une sortie neuve |
| Mauvais masque ou empreinte différente | Conserver l’incident ; ne pas interpréter un bilan normal |
| Fond insuffisant dans C/E0/F2 | Lire le groupe concerné et les quatre états non exécutés |
| Mesures ultérieures admises, recalage indisponible | Vérifier la référence ; elle n’est pas remplacée |
| E0 paraît parfait | Garder le marqueur d’identité non indépendante |
| Comparaison de code `2` | Lire `complete`, les cibles et le message avant de conclure à une interruption |

`complete` décrit l’exécution ; les cibles scientifiques sont un autre état.
`synthetic_image_pipeline_targets_passed` rapporte les cibles de ce domaine fictif guidé précis.
`synthetic_image_pipeline_qualified` reprend le même verdict, avec cette seule portée.
Les marqueurs limités des parents restent inchangés ; ils ne contredisent pas le verdict d’assemblage.
`fits_reader_qualified=false` et `real_images_authorized=false` restent explicites, sans reçu réel.
Un succès ne qualifie ni détection automatique, précision de ciel, horloge UTC, mobile ou cause des refus réels.
UTC est une référence de temps ; ce banc ne vérifie pas une horloge.
Une future passe sur copies réelles demande encore un périmètre et des critères séparés.
Le jalon `T1` et la grande fouille restent ouverts.

**Petite vérification.** Une chaîne NPY admise qualifie-t-elle la lecture FITS ? Réponse : non.
Ce sont deux périmètres différents.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent dans les deux langues.
Aucun essai débutant, audit d’accessibilité ou certificat de conformité n’est annoncé.
