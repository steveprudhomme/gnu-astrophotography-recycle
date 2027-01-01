# Rejouer le recalage historique sur huit copies

[English version](en/REJEU-RECALAGE-HISTORIQUE.md).

**But.** Mesurer les centres stellaires et vérifier sept recalages vers la première pose d’une fenêtre déjà sélectionnée.
Une **pose** est une image prise pendant une exposition.
Une **fenêtre** réunit ici huit poses dont les copies et en-têtes ont été vérifiés dans REG-09.
REG-10 conserve cette fenêtre, son ordre et sa première référence.
Il accompagne `0.17.0-alpha.51`, équivalent du paquet `0.17.0a51`.
**État : rejeu limité terminé ; sept recalages relatifs acceptés, modèles historiques reproduits exactement.**

Le [plan REG-10](../ROADMAP.md#reg-10--rejeu-borné-du-recalage-historique-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu et son lien privé ne sont pas redistribués.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) accompagnent le parcours français et anglais.
L’objectif pédagogique vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant ou niveau scolaire n’est déclaré vérifié.

## 1. Comprendre ce qui change

Le **recalage** cherche une rotation et un déplacement pour superposer deux images.
Un **centre stellaire** est une position mesurée dans l’image ; ce n’est pas une étoile identifiée dans un catalogue externe.
Une **référence** est l’image qui fournit le repère commun.

| Étape | Travail effectué | Limite conservée |
|---|---|---|
| REG-09 | Vérifier les octets et les en-têtes des copies | Aucun pixel décodé et aucun recalage exécuté |
| REG-10 | Décoder les images, mesurer leurs centres et calculer les recalages | Aucune recherche de mobile ou exécution de COM-01 |
| Étape future | Examiner un signal astronomique selon son contrat | Aucun résultat naturel annoncé par ce rejeu seul |

**Décoder** signifie ici transformer les octets du FITS en valeurs de pixels utilisables pour le calcul.
Un fichier **FITS** conserve ces pixels et leurs renseignements d’acquisition.
Le **contrat scellé** fixe les fichiers, leurs empreintes, les paramètres et les sources attendus.
Une **empreinte** est un résumé calculé des octets permettant de vérifier qu’un fichier reste identique.

![Schéma entièrement fictif : huit copies fixes, détection, sept recalages, résultats gelés puis comparaison au rapport conservé](images/rejeu-recalage-historique.svg)

**Lire sans image.** Huit copies et une référence fixe entrent dans le rejeu.
Le chargeur vérifie leurs en-têtes, puis décode chaque image une fois.
Le détecteur mesure les centres des huit poses.
Si une détection échoue, les ajustements restent bloqués.
Sinon, sept recalages indépendants sont essayés vers la première pose.
Les nouveaux résultats sont figés avant la comparaison aux anciens modèles.
Une réussite des critères concerne seulement le recalage relatif des étoiles.
Le dessin explique cette méthode ; il ne représente aucune photo ou sortie réelle.

## 2. Garder les entrées et les fonctions historiques

REG-10 relit quatre JSON explicitement scellés : contrat, rapport de préparation, manifeste de préparation et rapport historique de la fenêtre.
Un fichier **JSON** contient des valeurs nommées que le programme peut relire.
Le programme vérifie leurs empreintes et les liens entre leurs identités.
Les huit identités associent une empreinte au numéro du **HDU**, une partie du FITS.
Pour cette fenêtre, le HDU primaire porte le numéro `0`.

L’ordre, les chemins locaux, les métadonnées et la première référence restent ceux du contrat.
Aucune pose, référence ou méthode n’est remplacée après un refus.
Les chemins source externes restent des étiquettes ; ils ne sont pas suivis.
Aucun accès USB ou catalogue astronomique externe n’est nécessaire.

Le contrat REG-09 reste intact avec l’état historique `sealed_not_executed`.
Le mandat REG-10 autorise ce nouveau rejeu distinct ; il ne réécrit pas ce fichier ancien.
Les empreintes exactes des sources empêchent de présenter un moteur modifié comme le moteur conservé.
Les anciens rapports et modèles restent intacts.

## 3. Suivre le calcul sans recherche de mobile

Le chargeur historique `_load_images` effectue son précontrôle avant les tableaux de pixels.
Il vérifie les dimensions natives communes et son budget de chargement.
Un **pixel natif** est un pixel dans le repère de l’image d’origine.

Chaque FITS est ouvert une fois pour contrôler l’en-tête, puis une fois pour décoder les pixels.
Il y a donc deux ouvertures FITS par copie, mais un seul décodage de son image.
Les fichiers sont ouverts en lecture seule ; aucun FITS n’est écrit.
Les empreintes des copies sont contrôlées avant et après.

La fonction historique `gar.registration.detect` est appelée une fois pour chaque pose.
Les centres et leurs statistiques restent conservés dans leur ordre de luminosité.
Si une détection est refusée, aucun ajustement n’est lancé.
Le refus ne déclenche pas un essai avec un autre profil.

Si les huit détections réussissent, `gar.archive_processing.fit_registration` est appelée une fois pour chacune des sept autres poses.
La première pose reste une référence identité, pas un contrôle réussi.
Les sept essais sont prévus avant le calcul ; ils ne cherchent pas une fenêtre plus favorable.
Une exception par pose reste consignée sans second essai de profil ou de référence.
Une erreur de ressources interrompt la mission ; les états non exécutés restent visibles dans la progression.

Le programme n’appelle pas `process_window`.
Il ne recherche pas de points mobiles, de formes diffuses ou de traînées.
Il ne déplace pas les pixels par interpolation et n’exécute pas COM-01.
L’**interpolation** calcule des valeurs entre des pixels ; cette étape ne l’utilise pas.

## 4. Vérifier les critères sans les assouplir

Les paires d’**apprentissage** calculent le modèle ; les paires de **contrôle** mesurent ensuite ses erreurs.
La méthode historique réserve ses contrôles avant la recherche du modèle.
Ils ne participent pas à son ajustement.
Ces contrôles ne constituent pas une validation indépendante de l’identité physique des étoiles.

| Élément historique | Valeur conservée |
|---|---:|
| Centres utilisés pour les triangles | Au plus `80` |
| Tolérance entre longueurs de triangles | `2` pixels |
| Hypothèses | Au plus `1000` |
| Rayon d’association | `3` pixels |
| Paires d’apprentissage | Au moins `20` |
| Paires de contrôle | Au moins `10` |
| Erreur médiane des contrôles | Au plus `0,75` pixel natif |
| Percentile 95 des erreurs | Au plus `1,5` pixel natif |
| Cellules occupées par les contrôles | Au moins `6` |
| Quadrants occupés par les contrôles | `4` |

La **médiane** sépare les erreurs en deux moitiés.
Le **percentile 95** est une valeur sous laquelle se trouvent 95 % des erreurs considérées.
Une **cellule** est une case de la grille spatiale ; un **quadrant** est un quart de l’image.
Les autres paramètres historiques restent aussi inchangés.
Un résultat refusé conserve ses erreurs et ses motifs ; aucun seuil n’est relevé pour le faire passer.

Une réussite des six critères porte sur le recalage relatif stellaire de cette fenêtre.
Elle ne qualifie ni les heures en **UTC**, ni l’astrométrie absolue, ni un objet naturel.
UTC désigne le temps universel coordonné.
L’**astrométrie absolue** relie des mesures aux coordonnées célestes ; ce rejeu ne la valide pas.
Aucun résultat de ce seul essai n’annonce une découverte.

## 5. Comparer après le gel des nouveaux résultats

Les anciens modèles ne servent pas au nouveau calcul.
Les centres proviennent des pixels décodés ; les fonctions historiques calculent les sept nouveaux résultats.
Ces résultats sont figés avant la comparaison au rapport conservé de la même fenêtre.

Le bilan distingue l’égalité exacte, les différences numériques maximales et les changements de verdict.
Une différence ne provoque ni nouvel ajustement ni sélection du meilleur résultat.
Un accord avec le cache vérifie la reproductibilité du rejeu ; il ne crée pas une vérité astronomique indépendante.
Les anciens résultats ne sont jamais remplacés.

## 6. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent suivre un recalage sans utiliser les photographies de l’utilisateur.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python décrit dans [INSTALL.md](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf ; conserver les résultats précédents.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/registration_replay_demo.py --output local/reg10-demo
```

**Résultat attendu.** Un dossier local contient huit FITS étoilés entièrement synthétiques et les rapports du rejeu.
Les huit images de `512 × 512` pixels contiennent `64` sources gaussiennes fictives et du bruit.
Une **source gaussienne** est ici une petite tache dont l’éclat diminue autour du centre.
Les positions et déplacements vrais appartiennent uniquement à cette simulation.
Ils restent séparés des réponses calculées et ne sélectionnent pas un résultat réel.
Le fichier `truth.json` est sauvegardé après le résultat ; il ne sert pas au détecteur ou au recalage.
Les anciens modèles comparateurs sont déclarés pour simuler un rapport conservé ; ils ne proviennent pas d’un ancien ajustement.
L’exercice ne contient aucune photo ou nouvelle mesure astronomique.
La préparation fictive lit huit en-têtes avant le rejeu ; ces lectures restent distinctes des seize ouvertures FITS du rejeu.

2. Afficher les états des huit poses.

```powershell
(Get-Content -LiteralPath local/reg10-demo/run/result.json -Raw | ConvertFrom-Json).replay.frames |
    Select-Object epoch, detection_status, model_status
```

**Résultat attendu.** Chaque pose conserve ses centres mesurés ou son motif de refus.
Un état manquant ne devient pas un succès.

3. Afficher le résultat complet.

```powershell
Get-Content -LiteralPath local/reg10-demo/run/result.json
```

**Résultat attendu.** La première pose reste une référence identité séparée.
Les sept autres poses possèdent un résultat ou un refus explicite.

4. Afficher l’empreinte du résultat figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg10-demo/run/replay.json
```

**Résultat attendu.** Le champ `Hash` correspond à `replay_sha256`, sans tenir compte des majuscules.
Une différence reste conservée ; ne pas remplacer l’empreinte attendue.

5. Lire `comparison.frames` dans le résultat complet affiché.

**Résultat attendu.** Le bilan indique les accords et différences sans remplacer le calcul nouveau ou ancien.
Les mêmes commandes, unités et limites s’appliquent au parcours anglais.
Les [sources de démonstration](../examples/registration_replay_demo.py) et les [tests](../tests/test_registration_replay.py) restent consultables.

### Retrouver les preuves dans le JSON

`run/result.json` utilise le schéma `gar-bounded-registration-run-1`.
Il conserve `replay`, la comparaison et les contrôles d’intégrité.
`replay.status=registration_complete` indique que les essais prévus ont été comptabilisés, pas qu’ils réussissent tous.
`replay.registration_passed` indique si les sept résultats satisfont les critères conservés.
`detector_calls` compte les appels de détection ; `fit_calls` compte les appels d’ajustement.

Dans `replay.frames`, chaque pose conserve `detection_status` et `model_status`.
`native_centres` et `statistics` décrivent les centres mesurés par le détecteur historique.
`reference_identity` distingue la référence des états `accepted`, `refused` et `refused_exception` des autres poses.
`criteria_check.gates` conserve les six critères relus, sans changement des seuils.
`fit_performed=null` signifie que la réalisation d’un ajustement reste inconnue après une exception.
Cette valeur n’est ni un succès ni un zéro.

`run/replay.json` conserve le résultat figé avant la comparaison.
Son empreinte est enregistrée dans `replay_sha256`.
`comparison.frames` décrit `exact_model_equal`, `maximum_numeric_difference` et `numeric_leaves_compared`.
Les drapeaux anciens et nouveaux restent séparés ; aucune différence ne choisit un meilleur résultat.
La différence maximale résume des valeurs numériques communes ; ce nombre mélange leurs unités et ne mesure pas seul une erreur en pixels.
`run/progress.json` conserve les états successifs ou l’arrêt, sans reprise automatique.

`eligible_for_next_step` décrit seulement la porte logicielle de cette étape.
Il n’autorise pas à lui seul une recherche astronomique supplémentaire.
`new_candidate_search`, `COM01_executed`, `clock_qualified` et `absolute_astrometry_qualified` restent `false`.
Le contrat REG-09 reste intact ; `old_contract_unchanged` et `copies_unchanged` consignent les vérifications.

## 7. Respecter les limites et dépanner

| Élément | Limite REG-10 |
|---|---:|
| Fenêtres exécutées | `1` |
| Poses | `8` |
| JSON scellés | `4` |
| Taille d’un JSON | Au plus `8` Mio |
| Taille cumulée des JSON | Au plus `32` Mio |
| Taille d’une copie FITS | Au plus `32` Mio |
| Taille cumulée des copies | Au plus `256` Mio |
| Décodage de pixels | Une fois par copie |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le [lecteur REG-10](../examples/run_registration_replay.py) conserve la progression et les résultats dans une sortie locale neuve.
Les états non exécutés gardent leur raison ; aucune relance automatique n’est prévue.
Les rapports, images, centres et détails d’observation réels restent privés sous `local/`.
Les illustrations publiques sont fictives et décrites en texte.

| Symptôme | Action et résultat vérifiable |
|---|---|
| Commande Python introuvable | Reprendre l’installation ; vérifier la présence de l’environnement local |
| Dossier de sortie déjà présent | Choisir un autre dossier neuf ; conserver les résultats précédents |
| Copie ou source différente du contrat | Conserver le refus avant pixels ; ne pas remplacer son empreinte |
| Budget de chargement refusé | Garder le motif ; ne pas relever les limites |
| Détection refusée | Lire le motif ; vérifier que les ajustements restent non exécutés |
| Ajustement refusé | Conserver les métriques ; ne pas changer de profil ou de référence |
| Arrêt de ressources | Conserver la progression ; ne pas relancer automatiquement |
| Modèle différent du cache | Lire la comparaison ; conserver les deux résultats |
| Six critères réussis | Limiter la conclusion au recalage relatif ; ne pas annoncer un objet découvert |

## 8. Bilan et vérifications

**Essai fictif exécuté.** Huit détections et sept ajustements ont réussi sur les huit images synthétiques.
Chaque image fournit les `64` centres fictifs ; les sept modèles calculés sont acceptés.
La première pose reste une référence identité.
Les comparateurs anciens sont déclarés pour cet exercice ; leurs différences ne constituent pas une régression sur les photos réelles.

**Essai réel limité terminé.** Huit copies locales ont été décodées une fois chacune.
Les huit appels au détecteur et sept appels au recalage ont terminé ; les sept modèles satisfont les six critères historiques.
La première pose reste une référence identité, sans compter comme contrôle réussi.
Les modèles reproduisent exactement les valeurs et les types du rapport historique ; les écarts numériques sont nuls.
Le nouveau résultat a été figé avant cette comparaison.
Copies, entrées JSON, ancien contrat, moteurs, seuils et plafond restent intacts.
Les limites surveillées de temps et de mémoire sont respectées.
Les `388` tests ciblés et historiques passent.
Ces tests logiciels ne constituent pas une qualification astronomique.
Les rapports détaillés, images et renseignements d’observation réels restent privés.
Aucun nouveau candidat, accès USB, catalogue externe, déplacement de pixels ou traitement COM-01 n’appartient à cet essai.

**Prochaine porte proposée : REG-11.** Vérifier le champ commun, puis réaliser un essai limité de recherche de passages sur cette fenêtre.
Le **champ commun** est la zone du ciel présente dans toutes les poses retenues.
Cette proposition conserve les moteurs et seuils historiques, sans catalogue externe.
L’essai exige un nouveau mandat et un plan publié ; aucune recherche de passages supplémentaire n’est encore exécutée.
Les contrôles logiciels et la revue interne ne constituent pas une validation scientifique indépendante.
Un schéma ou une traduction ne démontre pas une conformité WCAG, un audit ISO ou un essai débutant.

Le [chapitre 116 du tutoriel](TUTORIEL.md#116-rejouer-le-recalage-historique--reg-10) accompagne l’exercice.
Le [suivi courant](../ROADMAP.md) distingue étapes proposées, exécutées et encore ouvertes.
