# Chercher des passages dans huit poses locales

[English version](en/RECHERCHE-PASSAGES-BORNEE.md).

**But.** Chercher des propositions de passage dans la fenêtre de huit poses dont REG-10 a vérifié le recalage relatif.
Une **pose** est une image prise pendant une exposition.
Une **fenêtre** réunit ici les huit poses retenues, dans leur ordre conservé.
Une **proposition** est un signal à examiner, pas un objet identifié ou une découverte.
Ce guide accompagne `0.17.0-alpha.52`, équivalent du paquet `0.17.0a52`.
**État : exercice fictif et essai réel limité terminés ; propositions réelles non confirmées conservées en privé.**

Le [plan REG-11](../ROADMAP.md#reg-11--recherche-bornée-de-passages-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu privé n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre la nouvelle question

REG-10 a vérifié comment superposer les étoiles de cette fenêtre.
REG-11 demande si des signaux respectent les règles de recherche historiques.
Les **modèles figés** sont les rotations et déplacements conservés après REG-10.
Ils fournissent le repère commun, sans nouvel ajustement stellaire.
La première pose reste la **référence**, l’image qui définit ce repère.

| Recherche historique | Signal proposé | Limite essentielle |
|---|---|---|
| `point` | Petites sources reliées sur plusieurs poses | Mouvement linéaire dans un domaine borné |
| `diffuse` | Sources plus étendues reliées sur plusieurs poses | Profil lissé distinct du profil `point` |
| `streak` | Segment allongé dans une seule pose | Satellite, avion ou artefact à examiner |

Un **profil** fixe une méthode et ses paramètres avant le calcul.
Un **artefact** est un signal produit par l’image ou le traitement, plutôt que par l’objet recherché.
Deux profils peuvent proposer le même phénomène ; leur somme ne compte pas des objets physiques distincts.

![Schéma fictif : huit copies et modèles figés, champ commun, trois profils historiques, résultats et refus conservés](images/recherche-passages-bornee.svg)

**Lire sans image.** Les huit copies et les modèles REG-10 sont vérifiés.
Le programme réduit les images, puis calcule leur zone géométrique commune.
Les profils `point` et `diffuse` associent des centres présents dans cette zone.
Le profil `streak` examine chaque pose dans son propre repère.
Les propositions, les absences de proposition et les refus sont conservés séparément.
Ce dessin explique la méthode ; il ne montre aucune photographie ou détection réelle.

## 2. Conserver les entrées et le recalage

Le programme vérifie quatre fichiers **JSON**, des fichiers contenant des valeurs nommées.
Il relie le résultat REG-10, son rejeu figé, son manifeste et le contrat REG-09.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Les liens entre empreintes fixent les entrées attendues.

L’ordre des huit copies, leurs identités et la première référence restent inchangés.
Le programme utilise seulement les chemins locaux déjà sélectionnés.
Il ne parcourt pas d’archive et ne suit pas les anciens chemins source externes.
Les copies sont lues, jamais modifiées ; aucun accès USB n’est nécessaire.

Le chargeur historique vérifie les en-têtes avant de décoder les pixels.
**Décoder** signifie transformer les octets du FITS en valeurs utilisables pour le calcul.
L’essai REG-11 décode chaque copie une fois.
Une ouverture vérifie l’en-tête ; une autre charge les pixels.
Les empreintes des copies sont contrôlées avant et après.

Les modèles de REG-10 entrent explicitement dans cette nouvelle recherche.
Ils ne sont ni recalculés, ni choisis selon le nombre de propositions.
La réussite du recalage relatif ne qualifie pas l’heure ou les coordonnées célestes absolues.

## 3. Définir la zone réellement parcourue

Un **pixel natif** appartient au repère de l’image d’origine.
Le programme moyenne des blocs `2 × 2` pour former le plan réduit historique.
Si un bloc contient une valeur non finie ou un pixel saturé, ce bloc reste masqué.
**Saturé** signifie ici que la valeur atteint au moins `65000`.
Le masque exclut ces blocs du calcul ; il ne remplace pas une calibration instrumentale.

Le centre réduit `(x, y)` correspond au centre natif `(2*x + 0.5, 2*y + 0.5)`.
Une **transformation inverse** indique où une position commune tombe dans chaque image d’origine.
Le **champ commun** contient les positions restant dans toutes les images après cette vérification.
Une marge de `16` pixels natifs écarte les bords, comme dans le pipeline historique.

Le programme conserve la taille et la fraction de cette intersection géométrique.
Il n’ajoute pas de seuil pour accepter cette fraction.
La géométrie seule ne garantit pas que chaque pixel est exploitable.
Les blocs saturés ou non finis restent exclus dans chaque image.
Si l’intersection est vide, les profils multiposes sont bloqués.
Le profil `streak` conserve alors ses résultats ou refus individuels.

## 4. Garder les règles de recherche historiques

Les profils `point` et `diffuse` détectent des centres dans les plans réduits.
Le programme transforme analytiquement ces centres vers le repère commun.
Il ne déplace pas les pixels par interpolation.
Les centres communs servent à relier des positions entre les poses.
Le programme conserve aussi le retour aux coordonnées natives.
Une position transformée ne devient pas une nouvelle mesure indépendante.

| Règle d’association | Valeur historique conservée |
|---|---:|
| Poses nécessaires | Au moins `3` |
| Positions par pose | Au plus `500` |
| Hypothèses | Au plus `100000` |
| Vitesse | De `0,0001` à `0,15` pixel réduit par seconde déclarée |
| Déplacement | Au moins `1,5` pixel réduit |
| Rayon d’association | `1,5` pixel réduit |
| Erreur quadratique moyenne | Au plus `0,75` pixel réduit |
| Percentile 95 des erreurs | Au plus `1,5` pixel réduit |
| Séparation de la paire d’amorçage | Au moins la moitié de la durée totale |

Une **hypothèse** est un trajet possible essayé par le programme.
La **paire d’amorçage** fournit le premier mouvement essayé.
Trois détections proches dans le temps peuvent rester hors du domaine d’amorçage.
L’**erreur quadratique moyenne** résume les écarts au trajet calculé.
Le **percentile 95** place 95 % des erreurs considérées sous une valeur.

Les seuils de luminosité restent à cinq fois le bruit selon chaque statistique historique.
Le lissage du profil `diffuse` change sa statistique ; les deux seuils ne représentent pas une sensibilité identique.
Tous les autres paramètres, filtres et plafonds historiques restent inchangés.
Les étoiles fixes ne sont pas retirées avant l’association.
Une seconde déclarée vient de l’horodatage enregistré ; elle n’est pas une seconde UTC qualifiée.

Un pixel réduit vaut deux pixels natifs pour les distances et vitesses de cette recherche.
Par exemple, `1,5` pixel réduit vaut `3` pixels natifs.
Les modèles de recalage restent exprimés en pixels natifs.
Ne pas mélanger les deux unités lors de la lecture d’un rapport.

`streak` cherche des composantes positives allongées dans chaque plan réduit.
Un segment isolé reste non identifié.
Le programme n’active ni addition décalée, ni nouveau profil, ni identification externe.
L’**addition décalée**, ou *shift-and-stack*, cumule des images suivant un mouvement essayé.
Cette recherche distincte n’est pas exécutée dans REG-11.

## 5. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent suivre une recherche sans ouvrir les photographies de l’utilisateur.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf ; conserver les résultats précédents.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/passage_search_demo.py --output local/reg11-passage-demo
```

**Résultat attendu.** Le dossier contient huit poses entièrement synthétiques et les rapports de recherche.
Aucune photo de l’utilisateur ne sert à cet exercice.
La réponse connue reste séparée de la prédiction.
Le fichier `truth.json` est écrit après le calcul.
Le programme de recherche ne lit pas cette réponse pour choisir un trajet.
Le point artificiel est placé à distance des étoiles pour cet exercice favorable.
Ce choix ne mesure pas la sensibilité dans un champ réel encombré.

2. Afficher un résumé du résultat.

```powershell
$result = Get-Content -LiteralPath local/reg11-passage-demo/search/result.json -Raw | ConvertFrom-Json
$result.search | Select-Object status, proposal_count, search_complete, stellar_detector_calls, registration_fit_calls
```

**Résultat attendu.** Le résumé affiche `complete`, `1`, `True`, `0` et `0` pour cet exercice fictif vérifié.
Ces valeurs indiquent une proposition, une recherche terminée et aucun nouvel appel stellaire ou ajustement dans la recherche REG-11.
Le résultat complet conserve aussi le champ commun, les états des profils et leurs propositions ou refus.
Une recherche incomplète reste visible ; elle ne devient pas un résultat négatif complet.

3. Afficher l’empreinte du résultat figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg11-passage-demo/search/search.json
```

**Résultat attendu.** Le champ `Hash` correspond à `search_sha256` dans le résultat complet, sans tenir compte des majuscules.
Le rapport de progression reste dans `search/progress.json`.
Les [sources de démonstration](../examples/passage_search_demo.py) et les [tests](../tests/test_passage_search.py) restent consultables.
Les mêmes commandes, unités et limites s’appliquent au parcours anglais.

### Retrouver les preuves dans le JSON

`search/result.json` utilise le schéma `gar-bounded-passage-run-1`.
Le champ `search` contient la recherche figée, aussi conservée dans `search/search.json`.
Le champ `search_sha256` conserve son empreinte.
`search/progress.json` garde les étapes enregistrées ou la dernière étape atteinte.

`search.common_field` donne `reference_reduced_pixels`, `reference_reduced_shape` et `fraction_of_reference`.
`native_margin_pixels` reste `16` ; `saturation_excluded_separately` distingue géométrie et pixels invalides.
`search.profiles.point`, `diffuse` et `streak` gardent leurs états, compteurs et lignes par pose.
Leurs détails d’association et motifs de refus restent consultables dans le résultat complet.

`search.candidates` conserve les propositions avec `kind`, `proposal_id`, `review_status` et leurs points.
Les coordonnées natives sont `x` et `y` ; les propositions multiposes gardent aussi les coordonnées communes.
`detection` conserve le résultat brut du moteur historique.
`proposal_count` compte les propositions ; `proposals_are_distinct_objects=false` interdit de les présenter comme autant d’objets distincts.

`stellar_detector_calls=0` et `registration_fit_calls=0` concernent uniquement cette recherche REG-11.
La préparation fictive exécute séparément REG-10 pour fournir les modèles nécessaires.
`pixels_interpolated=false` et `shift_stack_requested=false` précisent les traitements non exécutés.
`decoded_frames=8`, `copies_unchanged` et `copy_hashes_before/after` consignent le chargement et l’intégrité.
`json_inputs_unchanged` consigne le contrôle des quatre entrées JSON.

Un code de sortie `0` indique une recherche complète avec copies intactes.
Le code `2` conserve une recherche partielle/refusée ou des entrées changées.
Une entrée invalide provoque un échec de code `1`.
Aucun de ces codes n’identifie un objet naturel.

## 6. Limiter les ressources et dépanner

| Élément | Limite conservée |
|---|---:|
| Fenêtres | `1` |
| Poses | `8` |
| JSON scellés | `4` |
| Taille d’un JSON | Au plus `8` Mio |
| Taille cumulée des JSON | Au plus `32` Mio |
| Taille d’une copie FITS | Au plus `32` Mio |
| Taille cumulée des copies | Au plus `256` Mio |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le [lecteur REG-11](../examples/run_passage_search.py) conserve la progression dans une sortie locale neuve.
Une interruption conserve les états déjà enregistrés ; aucune relance automatique n’est prévue.
Les modèles, images, centres, propositions et renseignements d’observation réels restent privés sous `local/`.
Les figures publiques sont fictives et disposent d’une description textuelle.

| Symptôme | Action et résultat vérifiable |
|---|---|
| Python introuvable | Reprendre l’installation ; vérifier l’environnement local |
| Dossier de sortie déjà présent | Choisir un autre dossier neuf ; conserver les anciens résultats |
| Empreinte ou source différente | Garder le refus avant pixels ; ne pas remplacer l’empreinte |
| Recalage REG-10 refusé | Conserver le blocage ; ne pas recalculer un modèle plus favorable |
| Champ commun vide | Garder le refus multiposes et lire séparément les résultats `streak` |
| Plafond de détections ou d’hypothèses | Conserver l’état incomplet et son motif ; ne pas relever le plafond |
| Aucune proposition | Lire les domaines réellement terminés ; ne pas conclure à l’absence d’objets |
| Proposition conservée | Examiner sa provenance et ses limites ; ne pas annoncer une découverte |
| Arrêt de ressources | Conserver la progression et le motif ; ne pas relancer automatiquement |

## 7. Bilan et portée scientifique

**Exercice fictif exécuté.** Les trois profils terminent ; `point` conserve une proposition, tandis que `diffuse` et `streak` n’en proposent aucune.
La proposition correspond au point connu dans les huit poses.
L’écart maximal à la réponse connue est inférieur à `0,14` pixel natif pour cet exercice.
Cette comparaison intervient après la prédiction ; elle ne règle aucun seuil.
Une récupération artificielle vérifie un cas logiciel ; elle ne mesure pas seule la sensibilité sur les photos réelles.

**Essai réel limité terminé.** Les trois recherches historiques ont terminé sur les huit copies locales retenues.
Des propositions non confirmées sont conservées dans les rapports privés.
Elles ne sont pas présentées comme des objets identifiés ou des découvertes.
Les propositions reproduisent celles déjà enregistrées pour cette fenêtre ; aucun nouveau signal distinct n’est établi.
Cette comparaison porte sur les enregistrements bruts, pas sur une identification astronomique.
Les copies et les entrées JSON restent intactes ; les moteurs, seuils et plafonds restent inchangés.
La recherche n’a relancé aucun détecteur stellaire ou ajustement de recalage.
La surveillance des ressources est terminée sans accès USB ou réseau d’analyse.
Les `489` tests ciblés et historiques passent ; ils vérifient le logiciel, pas une qualification astronomique indépendante.
Un lancement de garde a été refusé avant le programme et les FITS, puis son chemin de sortie a été corrigé.
Le calcul scientifique n’a été exécuté qu’une fois, sans changement de paramètres.
Une vérification des JSON a recompté le champ commun depuis les matrices figées.
Elle a contrôlé les coordonnées et les résidus, sans nouvelle lecture des FITS.

Une proposition naturelle nécessite une revue des images et de ses mesures.
Une absence de proposition concerne seulement les profils, domaines et conditions effectivement parcourus.
Les refus et les zones non traitées restent dans le bilan.

UTC désigne le temps universel coordonné ; il n’est pas qualifié ici.
L’**astrométrie absolue** relie une mesure aux coordonnées célestes ; elle reste aussi non qualifiée.
Aucune comparaison orbitale, identification physique ou exécution COM-01 n’appartient à cet essai.
Les propositions ne sont ni des probabilités calibrées, ni des découvertes annoncées.
Les contrôles logiciels et la revue interne ne constituent pas une validation scientifique indépendante.

**Suite proposée REG-12, non exécutée.** Examiner les propositions figées, leurs traces antérieures et les artefacts possibles dans une revue visuelle bornée.
Ne pas relancer le détecteur, changer les seuils ou identifier les objets.
Cette suite demande son propre mandat et plan publié.

Le [chapitre 117 du tutoriel](TUTORIEL.md#117-chercher-des-passages-dans-huit-poses--reg-11) accompagne cet exercice.
Le [suivi courant](../ROADMAP.md) distingue étapes proposées, exécutées et encore ouvertes.
Le vocabulaire simple, les traductions et le schéma ne démontrent ni conformité WCAG, audit ISO ou compréhension enfant.
