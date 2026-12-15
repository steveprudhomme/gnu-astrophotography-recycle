# Examiner la géométrie déclarée des parités

[English version](en/EXAMINER-GEOMETRIE-PARITES.md).

**But.** Lire les renseignements géométriques disponibles sans charger un tableau de pixels ni modifier une image.
Le [plan T1-S2D-5](../ROADMAP.md#t1-s2d-5--examiner-la-géométrie-déclarée-des-parités) conserve le lecteur, les sources et les critères existants.
La version reste `0.17.0-alpha.10`, écrite `0.17.0a10` pour Python.
Les exemples et la grille de cette page sont entièrement fictifs.
Les en-têtes, résultats et chemins réels restent privés.

Imagine un cahier quadrillé : les cases alternent selon leur ligne et leur colonne.
Numéroter ces cases permet de former quatre groupes.
Le nom d’un groupe ne mesure pas encore la lumière qu’il reçoit.
Le parcours vise les débutants, dès 10 ans avec de l’aide pour les outils.
Ce but ne constitue pas un essai enfant ou un niveau scolaire vérifié.

## 1. Distinguer groupe, déclaration et réponse physique

| Terme | Sens dans ce guide |
|---|---|
| Indice | Numéro utilisé pour repérer une ligne ou une colonne |
| Pair | Indice divisible par deux : `0`, `2`, `4`… |
| Impair | Autre indice entier : `1`, `3`, `5`… |
| Parité | Groupe défini par le caractère pair ou impair des deux indices |
| Origine | Position choisie pour commencer les indices à zéro |
| Décalage | Écart entre cette origine et le début du motif déclaré |
| En-tête | Renseignements stockés avec les pixels dans le fichier FITS |
| HDU | Unité FITS avec son propre en-tête et ses données |
| Carte | Entrée d’en-tête portant un mot-clé, une valeur et parfois un commentaire |
| Empreinte | Code calculé sur les octets d’un fichier pour contrôler leur conservation |
| Motif Bayer | Déclaration de l’agencement des filtres de couleur dans une mosaïque |
| Réponse physique | Manière dont le dispositif reçoit et transforme réellement la lumière |

Ici, les indices commencent à `0`.
La paire `(ligne modulo 2, colonne modulo 2)` décrit les quatre groupes.
Modulo `2` désigne le reste après division par deux : `0` pour pair, `1` pour impair.
Le code emploie les coordonnées de tableau `y` pour la ligne et `x` pour la colonne.
Cette convention d’indices ne prouve aucune orientation du capteur ou du ciel.

![Grille entièrement fictive de quatre lignes et quatre colonnes : les paires de parité se répètent depuis l’origine choisie du dessin](images/parites-geometrie.svg)

**Lire sans image.** La grille place son origine choisie en haut à gauche, avec colonnes vers la droite et lignes vers le bas.
Ses groupes sont `(0,0)`, `(0,1)`, `(1,0)` et `(1,1)`.
La ligne `0` alterne `(0,0)` et `(0,1)` ; la ligne `1` alterne `(1,0)` et `(1,1)`.
Les lignes `2` et `3` répètent ces groupes.
Chaque case donne aussi ses indices ; la couleur complète ces libellés.
Les directions appartiennent au dessin fictif ; elles ne sont pas déduites d’un FITS réel.

## 2. Lire les mots-clés sans compléter les inconnues

| Renseignement | Ce qu’il peut décrire | Ce qu’il ne prouve pas seul |
|---|---|---|
| `BAYERPAT` | Lettres du motif déclaré | Réponse physique mesurée ou origine complète |
| `XBAYROFF`, `YBAYROFF` | Décalages déclarés du motif | Décalage nul quand la valeur manque |
| `ROWORDER` | Convention déclarée de sens des lignes | Contenu d’une clé non reprise par le résumé |
| `dimensions_fits_order` | Dimensions relevées dans l’ordre FITS | Orientation physique ou validité astrométrique |

La documentation Siril distingue orientation d’affichage et modification des données.
Elle décrit `ROWORDER` et les décalages `XBAYROFF`/`YBAYROFF`. [Lire la référence Siril](https://siril.readthedocs.io/en/stable/file-formats/FITS.html#retrieving-the-bayer-matrix).
Cette lecture ne demande aucun retournement, dématriçage ou autre transformation des pixels.
Le dématriçage reconstruit une image couleur à partir d’une mosaïque ; ce diagnostic ne l’exécute pas.

Une lettre `R`, `G` ou `B` conserve le sens de la déclaration consultée.
Elle ne mesure pas la sensibilité spectrale d’une case.
Spectral désigne ici le lien avec les différentes longueurs d’onde de la lumière.
Une correspondance de couleur reste conditionnelle si l’origine, le sens ou le décalage n’est pas établi.
Une valeur absente ou non renseignée reste inconnue ; elle ne devient pas `0`.

## 3. Connaître la portée du lecteur

Le lecteur existant `gar.inventory.inspect_file` ouvre le fichier en lecture seule.
Il calcule une empreinte et relève la structure et les en-têtes, sans accéder au tableau `.data`.
Calculer l’empreinte lit tous les octets, y compris la zone contenant les pixels.
Lire ces octets pour leur empreinte ne constitue pas leur décodage en image.

Le résumé `metadata` contient seulement les mots-clés prévus par le lecteur.
La liste `raw_cards` est également filtrée ; ce n’est pas un en-tête complet.
`BAYERPAT`, `XBAYROFF` et `YBAYROFF` sont couverts par ce lecteur.
`ROWORDER` ne figure pas dans sa liste actuelle.
Une clé non reprise ne permet donc pas de conclure à son absence dans le FITS.
Pour chaque HDU, lire son propre résumé ; ne pas emprunter les cartes d’une autre HDU.

Le champ `pixels_loaded=false` est une déclaration de la commande.
Un contrôle dynamique distinct de `inspect_file` vérifie l’absence d’appel au décodeur.
Ce contrôle séparé ne place pas toute la commande CLI sous les mêmes gardes.
Ni ce champ ni une empreinte identique ne démontrent une calibration physique.

## 4. Refaire l’inventaire de l’exemple fictif

**Prérequis.** Préparer l’environnement selon [INSTALL](../INSTALL.md).
L’atelier fictif du [chapitre 72](TUTORIEL.md#72-essayer-une-largeur-de-départ-plus-grande) fournit huit fichiers dans `local/etoiles-prf-large-demo/inputs/copies`.
Sa création antérieure possède ses propres opérations ; la lecture décrite ici reste séparée.
Ouvrir PowerShell à la racine du projet.
Choisir une sortie encore inexistante, extérieure au dossier de ces fichiers.
Ne pas remplacer ce dossier fictif par une archive personnelle pour suivre cet exercice.

1. Inventorier seulement le dossier fictif préparé.

```powershell
.\.venv\Scripts\gar.exe inventory local/etoiles-prf-large-demo/inputs/copies --output local/parites-geometrie-inventaire
$LASTEXITCODE
```

**À vérifier.** La commande exécutée rend `0` et produit `manifest.json` dans la sortie.
Elle compte huit fichiers fictifs et huit HDU ; ce compte ne décrit pas les archives réelles.
Le coordinateur réutilise les dépendances préparées ; aucune nouvelle installation Windows n’est démontrée.
L’essai utilise une copie de travail modifiée, marquée `working_tree_dirty=true`, avec les sources du lecteur et du contrat figées.
Il ne constitue pas une reproduction depuis un export propre.
La commande publique ne reproduit pas toutes les gardes privées du diagnostic ciblé.

2. Lire les états de ce manifeste.

```powershell
$inventaire = Get-Content .\local\parites-geometrie-inventaire\manifest.json -Raw | ConvertFrom-Json
$inventaire | Select-Object program_version, read_mode, pixels_loaded | ConvertTo-Json
$inventaire.summary | Select-Object files, hdus, duplicates | ConvertTo-Json
```

**À vérifier.** Le programme indique `0.17.0a10`, le mode `readonly` et `pixels_loaded=false`.
L’exemple conserve `files=8`, `hdus=8` et `duplicates=0`.
Un code `0` termine l’inventaire ; il ne qualifie pas les mesures des pixels.
Les refus, avertissements et fichiers modifiés conservent leurs états dans le manifeste.

3. Lire le résumé de la première HDU fictive.

```powershell
$hdu = $inventaire.files[0].hdus[0]
$hdu.dimensions_fits_order
$hdu.metadata | Select-Object BAYERPAT, XBAYROFF, YBAYROFF | ConvertTo-Json
```

| Champ de cette HDU fictive | Valeur observée |
|---|---|
| `dimensions_fits_order` | `512`, `512` |
| `BAYERPAT` | `RGGB` |
| `XBAYROFF` | `null` |
| `YBAYROFF` | `null` |

`null` est la valeur JSON indiquant ici qu’aucune valeur de décalage n’est fournie par le résumé.
Elle ne signifie pas un décalage mesuré de zéro.
Pour un autre fichier, identifier la HDU concernée avant d’utiliser son indice.

4. Vérifier si le résumé expose `ROWORDER`.

```powershell
$hdu.metadata.PSObject.Properties.Name -contains 'ROWORDER'
```

**À vérifier.** Cet exemple rend `False` parce que le lecteur ne reprend pas ce mot-clé.
Ce résultat ne démontre pas que la carte manque dans l’en-tête complet.
Les captures complètes réelles restent privées ; elles doivent être liées au même fichier par son empreinte.

## 5. Dépanner selon le symptôme

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Garder l’essai ; choisir une sortie neuve |
| Décalage `null` | Garder l’inconnu ; ne pas remplacer par zéro |
| Clé non exposée | Lire la portée du lecteur avant de conclure à une absence |
| Plusieurs HDU | Identifier l’unité concernée ; conserver ses propres cartes |
| Empreinte différente | Conserver l’incident ; ne pas interpréter le rapprochement |
| Motif déclaré mais origine inconnue | Garder une interprétation conditionnelle |
| Lettres de couleur disponibles | Séparer ces noms d’une réponse physique démontrée |

L’inventaire ne refait aucun profil stellaire et ne change aucun résultat antérieur.
Il ne confirme ni cause atmosphérique, capteur défectueux ou erreur logicielle.
Aucune mesure de mouvement, horloge UTC ou astrométrie n’est qualifiée ici.
Les nouvelles vues et mesures réelles restent privées ; le jalon `T1` reste ouvert.

**Petite vérification.** Une valeur absente pour `XBAYROFF` permet-elle d’écrire `0` ? Réponse : non.
Garder l’inconnu et préciser la preuve supplémentaire nécessaire.
Les objectifs de langage clair et d’accessibilité ne constituent pas une certification ou un essai débutant.

## 6. Retrouver la référence et le protocole

Siril Developers. (s. d.). *FITS — Siril 1.4.4 documentation*. Consulté le 14 décembre 2026, sur [la récupération de la matrice Bayer](https://siril.readthedocs.io/en/stable/file-formats/FITS.html#retrieving-the-bayer-matrix).

Les versions et limites de cette référence restent distinctes du code exécuté dans le projet.
Le [plan du diagnostic](../ROADMAP.md#t1-s2d-5--examiner-la-géométrie-déclarée-des-parités) précise ses entrées, ses gardes et ses limites.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) restent applicables dans les deux langues.
