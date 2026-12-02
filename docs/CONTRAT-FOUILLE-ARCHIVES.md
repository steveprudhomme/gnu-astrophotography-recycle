# Contrat de fouille locale expérimentale

[English version](en/CONTRAT-FOUILLE-ARCHIVES.md).

Contrat introduit par `0.17.0-alpha.1` (`0.17.0a1`), applicable à `0.17.0-alpha.3` (`0.17.0a3`).
Les deux commandes ajoutées par C5 restent les mêmes ; la deuxième préversion contrôle mieux les erreurs du registre privé.
Leurs résultats restent exploratoires. Aucun objet réel nouveau n'est confirmé par cette livraison.

R29-D2 précise les profils désactivés lors d’un refus précoce. Sans `--shift-stack`, ce profil reste `not_requested` ; avec activation explicite, un prérequis manquant le garde `unavailable`, avec sa raison. Les calculs et anciens rapports restent intacts. Voir le [guide des états de profil](PROFILS-NON-DEMANDES.md).

## Comprendre le parcours

Une **pose** est une image prise pendant une exposition.
Un **manifeste** est une liste de fichiers et de renseignements.
Une **empreinte SHA-256** est un code calculé à partir du contenu d'un fichier.
Une **fenêtre** regroupe ici au plus huit poses pour une recherche.
Un **candidat** est une proposition à examiner.

![Schéma bilingue fictif : manifestes et copies locales passent les contrôles, puis produisent recherche, reprise et galerie](images/schema-integration-c5.svg)

**Description.** Les listes désignent les copies locales. Le programme vérifie leur provenance et leurs empreintes.
Il contrôle les en-têtes avant les pixels. La recherche enregistre chaque fenêtre et ses refus.
La galerie conserve toutes les fiches et produit seulement les médias demandés.
Ce schéma ne représente aucune observation ou capture d'écran.

## Entrées et confinement

Exécuter les commandes depuis le dossier principal du projet.
La racine privée par défaut est `local/` du **dossier courant**.
Toutes les entrées et sorties doivent rester sous cette racine, sans lien ou jonction.
Les commandes ne parcourent pas les supports d'origine et ne copient pas les observations.

`--local-root` choisit une sous-racine privée ou une racine supplémentaire autorisée.
Une racine extérieure demande une entrée exacte dans `local/private-workspaces.json` :

```json
{"private_workspace_roots": ["D:/dossier-prive-dedie"]}
```

Cet exemple n'autorise aucun nouveau disque ou traitement. Le mainteneur doit avoir choisi cette destination.
Le registre doit être un objet JSON et `private_workspace_roots` une liste de chemins non vides.
UTF-8 avec ou sans BOM est accepté. Une entrée invalide fait refuser toute la liste ; aucun registre n'est modifié automatiquement.
La résolution relative existante est conservée ; préférer des chemins absolus explicites.
Le registre local ne constitue pas une protection du système d'exploitation.
Ne jamais utiliser une racine de disque, un dossier public ou un support source comme destination.

## Commande de recherche

Après l'[installation](../INSTALL.md), ouvrir PowerShell dans le projet :

```powershell
$python = Join-Path (Get-Location).Path '.venv\Scripts\python.exe'
& $python -m gar archive-survey --help
```

**Résultat attendu.** L'aide décrit les options. Aucun FITS n'est ouvert.
Si Python est introuvable, vérifier l'installation et le dossier courant.

```powershell
& $python -m gar archive-survey .\local\atelier\inventory.json --workset .\local\atelier\workset.json --output .\local\atelier\fouille
```

Remplacer ces chemins par ceux de copies préparées. Choisir une sortie neuve.
Le [guide illustré](FOUILLE-ARCHIVES.md) crée d'abord des FITS fictifs pour pratiquer.

| Option | Sens et valeur par défaut |
|---|---|
| `--workset` | Un ou plusieurs manifestes des copies vérifiées ; obligatoire. |
| `--output` | Nouveau dossier privé ; obligatoire. |
| `--source-map` | Table JSON facultative ancien chemin → identifiant source complet. |
| `--maximum-load-mib` | Entier positif, 256 Mio par défaut. |
| `--resume` | Réutiliser les fenêtres vérifiées dans la même sortie. |
| `--exploratory-registration` | Choisir un recalage au contrôle plus faible, explicitement exploratoire. |
| `--shift-stack` | Ajouter le profil collectif sur sa grille de déplacements figée. |
| `--references` | Liste JSON locale d'éphémérides, vérifiée avant analyse ; aucune requête réseau. |
| `--gallery` | Nouveau dossier privé pour les médias après la recherche. |
| `--local-root` | Racine privée ; défaut `local/` du dossier courant. |

Le mode normal exige les contrôles réservés du recalage.
Les profils ponctuel, diffus et traînée restent distincts. Le profil collectif est facultatif.
Les moteurs historiques et leurs seuils ne changent pas.

### Provenance exacte

Un nom identique ne suffit pas à choisir une copie.
Un identifiant source déclaré complet impose sa correspondance exacte.
Un ancien chemin relatif demande une correspondance exacte ou cette table explicite :

```json
{"ancienne-seance/pose.fit": "Z:/archive-declaree/ancienne-seance/pose.fit"}
```

Ce sont des identifiants fictifs. Le programme n'ouvre pas le chemin source `Z:`.
Les clés répétées, y compris après normalisation Windows, sont refusées.
Une table ne remplace pas un identifiant complet contradictoire.
Voir le [guide de provenance](PROVENANCE-COPIES.md).

### Budget avant pixels

Un **Mio** vaut 1 048 576 octets. Un octet est une unité de stockage.
Le modèle estime huit octets par pixel décodé, une copie transitoire de la plus grande pose et 16 Mio de réserve.
La recherche contrôle la somme des entrées d'une fenêtre avant leurs pixels.
Elle accepte au plus huit poses natives, chacune limitée à 20 000 000 pixels.
Les traitements natifs demandent deux dimensions paires d'au moins 64 pixels, communes à la fenêtre.
Seules les images FITS ordinaires 2D non compressées sont prises en charge.

Cette estimation ne borne pas le pic mémoire du processus.
Recalage, recherche, panneaux graphiques, bibliothèques et système peuvent demander davantage.
Une augmentation du budget ne relève aucune limite de géométrie et ne garantit pas une mémoire suffisante.
Voir le [guide du budget](BUDGET-CHARGEMENT.md).

## Résultats et reprise

| Fichier | Contenu |
|---|---|
| `survey.json` | Bilan, état de chaque ligne, poses, fenêtres, candidats, motifs et paramètres. |
| `checkpoint.json` | Signature de reprise et empreinte de chaque fenêtre terminée. |
| `windows/*.json` | Mesures et diagnostics de chaque fenêtre, y compris les refus. |

Les schémas `survey_version` et `gallery_schema_version` valent `1.0`.
Ces numéros sont distincts de la version applicative.
Les coordonnées `x,y` désignent les centres de pixels natifs avec une origine zéro.
Les secondes sont calculées depuis les heures déclarées ; aucune horloge n'est qualifiée implicitement.

La reprise exige les mêmes entrées, copies, paramètres, table normalisée, budget et sources Python.
Chaque résultat conservé possède une empreinte contrôlée. Un changement incompatible refuse la reprise.
Conserver l'ancienne sortie et choisir une nouvelle sortie ; ne pas modifier le point de reprise.

La comparaison aux références est une étape ultérieure. Changer ce fichier peut refaire cette étape après une reprise des pixels.
Son empreinte est inscrite dans `identification_summary.reference_file_sha256`.
Sa modification pendant le traitement est refusée.

`search_complete=True` décrit uniquement les hypothèses configurées.
Le diagnostic `temporal_seed_domain` conserve les paires temporelles admissibles et exclues.
Un passage trop court peut rester manqué. Voir [les explications FR/EN](PASSAGES-COURTS.md).

## Galerie

```powershell
& $python -m gar archive-gallery .\local\atelier\fouille\survey.json --output .\local\atelier\galerie --maximum-load-mib 256
```

La sortie comprend `index.html`, `index.md`, `gallery.json` et une fiche Markdown par candidat.
Une planche PNG et un GIF sont produits pour les médias sélectionnés ; un signal isolé reste statique.
Le contraste et le rééchantillonnage servent uniquement à l'affichage. Les FITS restent intacts.

`--media-limit` vaut 12 par défaut ; `0` crée seulement les fiches.
`--candidate` désigne un ou plusieurs identifiants exacts à illustrer.
La sélection classe par nombre de positions, puis type et identifiant ; elle ne mesure pas la fiabilité.
Toutes les déclarations d'empreinte référencées sont contrôlées, même pour les médias différés.
Seules les copies représentées sont effectivement ouvertes et vérifiées.

Les en-têtes de tous les médias choisis sont contrôlés avant la sortie et les pixels.
Le descripteur est revérifié avant décodage. Le budget est appliqué **par pose**, car la lecture est séquentielle.
Les panneaux conservés restent hors de cette estimation. Une galerie très longue peut encore demander beaucoup de mémoire.
`load_preflights` conserve chaque décision. Une erreur pendant le dessin peut laisser une sortie partielle : choisir une sortie neuve.

## Identification et limites scientifiques

Une éphéméride prédit une position céleste à une date donnée.
Le fichier `--references` contient une liste de références : désignation, source, géométrie et positions.
Chaque position demande `frame_id`, `epoch_key`, `ra_deg` et `dec_deg`.
Les champs source, géométrie et désignation sont des textes non vides ; pose et époque sont des identifiants textuels.

Le traitement général fournit actuellement des positions **en pixels**, sans composition céleste qualifiée automatique.
Ajouter des références seules ne suffit donc pas à identifier ses candidats.
Au moins trois positions célestes mesurées, aux mêmes poses et époques, sont nécessaires à la comparaison.
Les positions prédites collectivement sont exclues de ce minimum.
Un calcul géocentrique reste approximatif pour le lieu réel ; une correspondance peut rester plausible ou ambiguë.
Aucune soumission scientifique ou requête astronomique n'est réalisée par ces commandes.

## Codes de sortie et vérifications

| Code | Lecture correcte |
|---|---|
| `0` | Recherche : toutes les lignes sont analysées dans le domaine configuré. Galerie : création terminée. |
| `2` | Recherche partielle, refusée, indisponible ou vide : lire chaque raison. Argument CLI invalide : l'aide explique l'erreur. |
| `1` | Erreur de chemin, entrée ou sortie : lire le message et corriger avant un nouvel essai. |

Un code `0` ne certifie ni sensibilité, ni astrométrie, ni horloge, ni découverte.
Un registre complet n'est pas une archive sans mobile ; les taux de récupération et de fausses alertes restent inconnus sans vérité indépendante.
La revue du code est interne. Les tests publics utilisent des images fictives.
Les règles de [rédaction accessible](REDACTION-ACCESSIBLE.md) visent une explication dès 10 ans, sans certification ou essai enfant revendiqué.
