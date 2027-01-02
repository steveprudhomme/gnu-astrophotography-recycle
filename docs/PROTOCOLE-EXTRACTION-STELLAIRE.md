# Préparer une comparaison d’extraction stellaire

[English version](en/PROTOCOLE-EXTRACTION-STELLAIRE.md).

**But.** Fixer une expérience fictive avant de comparer deux largeurs de modèle.
L’**extraction stellaire** cherche les centres des sources lumineuses dans une image.
Ce guide accompagne `0.17.0-alpha.58`, équivalent Python `0.17.0a58`.
**État : protocole préparé ; nouveau détecteur et scènes non exécutés.**

Le [plan REG-17](../ROADMAP.md#reg-17--protocole-distinct-dextraction-stellaire-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Ce parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre ce que nous préparons

REG-16 a montré une réserve de contrôles insuffisante sur la fenêtre réelle examinée.
Une **étoile de contrôle** est une source réservée pour vérifier un modèle après son ajustement.
REG-17 prépare une autre extraction dans des fichiers distincts.
Il ne lance pas cette extraction et ne promet pas davantage de centres fiables.

Un **protocole** fixe les paramètres, les données futures et les mesures avant l’expérience.
Son fichier JSON est un texte structuré lisible par le programme.
Une **empreinte** permet de vérifier qu’un fichier source n’a pas changé.
Les sources épinglées sont des fichiers identifiés par leur chemin relatif et leur empreinte.

![Schéma conceptuel fictif : largeur seule variable, scènes futures séparées et protocole figé avant toute détection](images/protocole-extraction-stellaire.svg)

**Lire sans image.** La largeur du modèle passera de deux à trois pixels réduits dans le futur profil expérimental.
Le seuil de cinq fois le bruit et les autres paramètres resteront identiques.
Quatre scènes fictives auront des versions de conception et de réserve distinctes.
REG-17 écrit seulement le protocole ; aucune image de ces scènes n’est créée ou consultée.
Les récupérations, erreurs et refus seront mesurés plus tard, sans réglage après les scènes réservées.
Le schéma ne montre aucune photo, résultat de détection ou donnée réelle.

## 2. Distinguer largeur et seuil

La **FWHM** décrit la largeur d’un profil à la moitié de son maximum.
DAOStarFinder est le détecteur historique utilisé comme référence.
Son **noyau** est le motif de calcul qui recherche des formes lumineuses.
Un pixel réduit résulte ici de la moyenne d’un carré de deux pixels sur deux.
Les distances natives se rapportent à l’image avant cette réduction.

| Élément | Référence conservée | Candidat futur distinct |
|---|---|---|
| FWHM du modèle | 2 pixels réduits | 3 pixels réduits |
| Seuil de luminosité | 5 × bruit | 5 × bruit |
| Réduction | Moyenne 2 × 2 | Identique |
| Saturation | 65 000 | Identique |
| Marge | 10 pixels natifs | Identique |
| Isolation | 8 pixels natifs | Identique |
| Séparation | 4 pixels réduits | Identique |
| Autres règles | Filtres de forme, masques, bruit, ordre par flux et recalage historiques | Identiques |

Le seuil conserve le même multiplicateur de bruit, mais le noyau change.
Cela ne prouve pas la même probabilité de fausse alarme.
Une **fausse alarme** est ici une détection sans source correspondante dans la vérité fictive.
Les comparaisons futures devront conserver ces détections et les scènes contenant seulement du bruit.

## 3. Fixer les scènes avant de voir leurs images

Une **scène fictive** est un ensemble d’images entièrement inventées pour un essai.
La **vérité** contient les positions des sources ajoutées ; elle reste séparée de la détection.
Une **graine** est un nombre qui permet de recréer les mêmes tirages aléatoires.

| Scène future | Sources | Images | Dimensions natives |
|---|---:|---:|---|
| Champ riche | 64 | 8 | 512 × 512 pixels |
| Sources larges | 64 | 8 | 512 × 512 pixels |
| Champ pauvre | 32 | 8 | 512 × 512 pixels |
| Bruit seul | 0 | 8 | 512 × 512 pixels |

Chaque scène possède une graine de conception et une graine de réserve distinctes.
La conception sert à vérifier le fonctionnement ; la réserve sert à mesurer ensuite sans adapter les règles.
Aucune scène n’a été générée ou examinée dans REG-17.
Les graines sont scellées dans le protocole, pas choisies après lecture des résultats.

Les mesures futures comprendront les sources retrouvées, les faux rapprochements, les erreurs de centre et les effectifs.
L’**appariement univoque** autorise au plus une détection par source vraie, et une source vraie par détection.
Le rayon descriptif prévu vaut trois pixels natifs, comme le rayon historique.
Ce rayon compare les détections à la vérité ; il ne crée pas un critère d’admission.

La réserve de contrôle et les six critères historiques seront aussi conservés.
Ils exigent au moins vingt correspondances d’ajustement et dix de contrôle.
Ils exigent une erreur médiane maximale de 0,75 pixel natif et un percentile 95 maximal de 1,5 pixel natif.
Le **percentile 95** est la valeur sous laquelle se trouvent 95 % des erreurs.
La couverture doit atteindre au moins six cellules de grille et les quatre quadrants.
Un **quadrant** est l’un des quatre quarts du champ.

## 4. Écrire le protocole local

**Prérequis.** Utiliser la copie locale du dépôt avec son environnement Python installé.
Le [guide d’installation](../INSTALL.md) explique cet environnement.
La commande suivante s’exécute dans PowerShell, à la racine du dépôt.
Elle ne constitue pas une nouvelle commande publique `gar`.

1. Ouvre le dossier du dépôt dans PowerShell.
   Résultat attendu : les dossiers `examples` et `src` sont visibles.
2. Vérifie que le dossier de sortie n’existe pas.

```powershell
Test-Path local/reg17-protocol-demo
```

   Résultat attendu : `False` pour cette première construction.
3. Lance la construction du protocole.

```powershell
.venv/Scripts/python.exe -B examples/stellar_protocol_demo.py --output local/reg17-protocol-demo
```

   Résultat attendu : un fichier `protocol.json` dans ce dossier neuf.
4. Ouvre le fichier produit comme texte.

```powershell
Get-Content local/reg17-protocol-demo/protocol.json
```

   Résultat attendu : les paramètres, scènes, mesures, budgets et sources épinglées du protocole.

La commande écrit aussi `validation.json`, qui décrit les vérifications du protocole.

| Champ observé | Valeur | Sens |
|---|---|---|
| `protocol.json` : `schema` | `gar-stellar-protocol-1` | Format du protocole |
| `protocol.json` : `status` | `prepared_not_executed` | Expérience préparée, non exécutée |
| `validation.json` : `status` | `valid_prepared_protocol` | Déclarations validées |
| `validation.json` : `source_pins_checked` | `3` | Trois empreintes source vérifiées |
| `experiment_executed` | `false` | Aucun essai du candidat |
| `reserved_scenes_opened` | `false` | Réserve non consultée |
| `real_images_used` | `false` | Aucune image réelle utilisée |
| `recovery_qualified` | `false` | Aucune récupération qualifiée |

Le JSON conserve aussi la recette future, les transformations et les versions des bibliothèques.
La recette déclare un fond de 1 000 ADU et un bruit gaussien de 8 ADU.
Une **ADU** est une unité numérique de l’image ; ces valeurs décrivent seulement la simulation future.
La démonstration valide le contrat et écrit ces deux documents.
Elle n’appelle ni détecteur, ni ajustement de modèle, ni lecture FITS.
Elle ne prouve aucune performance du candidat futur.
Le [programme de démonstration](../examples/stellar_protocol_demo.py) conserve les contrôles exécutables.

## 5. Conserver les budgets et les refus

Chaque essai futur conservera la garde historique : durée maximale de 600 secondes et mémoire du processus inférieure à 4 Gio.
La RAM libre devra dépasser 1 Gio et le disque libre dépasser 3 Gio.
Le traitement restera séquentiel, avec huit poses au maximum par essai.
Ces valeurs sont des limites de travail, pas des prérequis universels du logiciel.
REG-17 ne lance aucun de ces essais.

| Symptôme | Action | Résultat à conserver |
|---|---|---|
| Dossier de sortie déjà présent | Choisir un autre dossier neuf | Ancien protocole préservé |
| Source ou empreinte incohérente | Arrêter la construction et examiner la version locale | Échec expliqué, sans contourner le contrôle |
| Modification hors largeur déclarée | Conserver le refus de validation | Paramètre interdit identifié |
| Aucun résultat de détection | Lire l’état du protocole | Situation normale : aucune détection lancée |
| Besoin de davantage de contrôles réels | Attendre l’évaluation fictive autorisée | Aucune promesse de récupération naturelle |

## 6. Comprendre la portée et la suite

Le résultat est un protocole reconstructible, pas une extraction plus riche démontrée.
Les moteurs historiques, seuils, plafonds et résultats réels restent conservés.
Aucun FITS, USB, catalogue ou nouvel objet n’intervient dans cette étape.
Aucun contrôle indépendant ni conformité globale d’accessibilité n’est annoncé.

**Suite proposée REG-18, non exécutée ici.** Implémenter le candidat distinct selon ce protocole exact.
Essayer d’abord les scènes fictives de conception, puis conserver les résultats réservés sans ajustement.
Les résultats négatifs et les refus devront rester visibles.
Cette suite ne constitue pas une autorisation d’essai sur les photos réelles.
Le [chapitre 123 du tutoriel](TUTORIEL.md#123-préparer-un-protocole-sans-lancer-le-détecteur) reprend le parcours court.
