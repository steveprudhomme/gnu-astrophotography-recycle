# Essayer une fenêtre de comète plus rapprochée

[English version](en/POSES-COMETE-RAPPROCHEES.md).

**But.** Sélectionner huit poses locales proches dans le temps, puis vérifier leur recalage avec les règles historiques.
Une **pose** est une image prise pendant une exposition.
Une **fenêtre** est le groupe ordonné de huit poses utilisé ici.
Le **recalage** place leurs étoiles dans un repère commun, avec une rotation et un déplacement.
Ce guide accompagne `0.17.0-alpha.56`, équivalent Python `0.17.0a56`.
**État : exercice fictif et essai réel terminés ; recalage réel refusé, sans recherche de comète exécutée.**

Le [plan REG-15](../ROADMAP.md#reg-15--fenêtre-de-comète-rapprochée-1er-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu privé n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent au français et à l’anglais.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre la nouvelle question

REG-14 a vérifié les preuves de l’ancienne fenêtre de comète.
Ses modèles enregistrés ne satisfaisaient pas les conditions du contrôle positif.
Ce refus ne signifiait pas que le détecteur avait cherché puis manqué la comète.

REG-15 essaie une sélection différente, définie avant de lire les pixels.
Des poses moins espacées peuvent présenter une géométrie stellaire plus proche.
Cette hypothèse ne garantit ni un bon recalage, ni une récupération de comète.
Les critères d’admission restent les mêmes.

Un **contrôle positif** vérifie si une méthode retrouve un signal connu dans les conditions prévues.
Ici, le recalage doit d’abord être admissible.
Une admission permet seulement de proposer un essai de récupération distinct.

![Schéma fictif : manifeste local, huit premières poses ordonnées, sélection scellée, copies vérifiées et recalage historique](images/poses-comete-rapprochees.svg)

**Lire sans image.** Le programme lit les heures conservées dans le manifeste local.
Il classe les entrées, conserve les huit premières poses distinctes et vérifie leur compatibilité.
Il fixe la sélection avant les pixels.
Il contrôle les copies, puis exécute les fonctions historiques de détection stellaire et de recalage.
Chaque résultat ou refus reste conservé.
Le schéma est fictif ; il ne montre aucune photographie réelle.

## 2. Choisir sans regarder le résultat futur

Le **manifeste**, aussi nommé *workset*, décrit les copies déjà locales et leurs cartes d’en-tête conservées.
Une **carte d’en-tête** associe un nom à une valeur, par exemple `DATE-OBS` pour l’heure déclarée.
Le programme utilise seulement le manifeste de comète déjà connu.
Ses anciens chemins source externes restent des étiquettes ; ils ne sont pas ouverts.

1. Classer les entrées selon `DATE-OBS`, puis selon leur empreinte.

**Résultat attendu.** L’ordre dépend des métadonnées conservées, sans utiliser les scores ou pixels.

2. Retenir les huit premières poses distinctes.

**Résultat attendu.** La règle produit une sélection fixe ; elle ne choisit pas la fenêtre qui réussira le mieux.

3. Vérifier les cartes et les heures de cette sélection.

**Résultat attendu.** Une incompatibilité ou une valeur requise absente conserve un refus explicite.

Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Les alias de même empreinte sont regroupés si leurs en-têtes conservés sont identiques.
L’ordre lexical des chemins de copie départage ces alias, sans consulter leurs pixels.
Les huit identités, leur ordre et leurs chemins locaux sont scellés avant la lecture des images.
Le programme ne change pas la sélection après un refus ou un score défavorable.

Les cartes doivent décrire des images primaires à deux dimensions, avec des côtés pairs et des dimensions communes.
La configuration reste commune : instrument, cible, filtre, motif Bayer, exposition, gain et mode temporel.
Le **motif Bayer** décrit la disposition des filtres de couleur du capteur.
Les heures déclarées doivent être croissantes, sur une même date, avec des écarts d’au plus `1800` secondes.
Une heure lisible ne qualifie pas UTC, le temps universel coordonné.

## 3. Garder les règles historiques

La première pose définit la **référence**, le repère commun.
Son modèle identité ne constitue pas un contrôle indépendant réussi.
Les sept autres poses reçoivent chacune un essai avec le même détecteur et le même ajustement historiques.
Des étoiles réservées servent de **contrôles** ; elles vérifient le modèle sans participer à son calcul.

| Critère historique | Valeur conservée |
|---|---:|
| Correspondances d’ajustement | Au moins `20` |
| Correspondances de contrôle | Au moins `10` |
| Médiane des écarts de contrôle | Au plus `0,75` pixel natif |
| Percentile 95 des écarts de contrôle | Au plus `1,5` pixel natif |
| Cellules occupées par les contrôles | Au moins `6` |
| Quadrants occupés par les contrôles | Les `4` |

Un **pixel natif** appartient au repère de l’image d’origine.
La **médiane** est la valeur centrale des écarts classés.
Le **percentile 95** place 95 % des écarts considérés sous une valeur.
Les cellules et quadrants vérifient que les contrôles sont répartis dans le champ.

Une métrique absente reste inconnue ; elle ne devient pas un écart nul.
Un refus reste conservé avec son motif.
Le programme ne choisit pas une référence plus favorable après le résultat.
Il n’active pas de recalage faible et ne fournit pas de région cible au moteur.
Il ne recherche aucun mobile et ne consulte aucun catalogue.

## 4. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent comprendre une sélection avant essai.
**Prérequis.** Une copie du dépôt, PowerShell et l’environnement du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Choisir un dossier de sortie neuf ; conserver les essais précédents.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/close_comet_window_demo.py --output local/reg15-window-demo
```

**Résultat attendu.** La commande termine avec le code `0` et crée un nouveau dossier de données entièrement synthétiques.
Le champ étoilé est inventé ; aucune photo personnelle ne sert de fond.
Le programme choisit ses huit poses depuis le manifeste fictif, puis exécute réellement les fonctions historiques.
Il n’ajoute aucune comète et ne vérifie aucune récupération naturelle.

2. Afficher les résultats du contrôle fictif.

```powershell
$result = Get-Content -LiteralPath local/reg15-window-demo/run/result.json -Raw | ConvertFrom-Json
$result | Select-Object eligible_for_separate_recovery_trial, copies_unchanged, decoded_frames, comet_recovered, recovery_trial_executed
$result.replay | Select-Object status, detector_calls, fit_calls, registration_passed
```

**Résultat attendu.** Les champs affichent `True`, `True`, `8`, `False` et `False`.
Le rejeu affiche `registration_complete`, `8`, `7` et `True`.
Ces valeurs décrivent une admissibilité au futur essai, huit copies intactes et aucune récupération exécutée.
La première référence ne compte pas comme un contrôle indépendant.

3. Afficher l’empreinte du rejeu figé.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg15-window-demo/run/replay.json
```

**Résultat attendu.** Le champ `Hash` correspond à `replay_sha256` dans le résultat, sans tenir compte des majuscules.
`run/selection.json` conserve la sélection écrite avant pixels.
`run/replay.json` conserve le rejeu figé et `run/progress.json` ses étapes enregistrées.
Le schéma du résultat est `gar-close-comet-run-1`.
Le code `2` conserve un refus de recalage ; une entrée invalide rend le code `1`.

Les [sources de démonstration](../examples/close_comet_window_demo.py) et le [lecteur borné](../examples/run_close_comet_window.py) restent consultables.
Les [tests REG-15](../tests/test_close_comet_window.py) utilisent des données entièrement fictives.
Les mêmes commandes, valeurs, unités et limites s’appliquent au parcours anglais.

## 5. Limiter les ressources et dépanner

| Élément | Limite conservée |
|---|---:|
| Fenêtres essayées | `1` |
| Poses | `8` |
| Manifeste lu | Au plus `8` Mio |
| Taille d’une copie | Au plus `32` Mio |
| Taille cumulée des copies | Au plus `256` Mio |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le chargeur historique vérifie les fichiers avant de décoder les pixels.
Les empreintes des copies sont contrôlées avant et après.
Les copies ne sont jamais modifiées ; les résultats restent dans une sortie locale neuve.
Un arrêt conserve sa trace ; aucune relance automatique n’est prévue.

| Symptôme | Action et résultat vérifiable |
|---|---|
| Python introuvable | Reprendre l’installation ; vérifier l’environnement local |
| Dossier de sortie présent | Choisir un autre dossier neuf ; conserver les anciens résultats |
| Manifeste ou source différent | Conserver le refus ; ne pas remplacer l’empreinte |
| Métadonnées incompatibles | Garder le motif ; ne pas choisir des images selon leur réussite future |
| Copie absente ou empreinte différente | Garder le blocage ; ne pas accéder à l’USB |
| Détection ou recalage refusé | Lire le motif ; ne pas abaisser un seuil |
| Recalage admis | Préparer séparément l’essai de récupération ; ne pas annoncer une comète retrouvée |
| Arrêt de ressources | Conserver la progression et le motif ; ne pas relancer automatiquement |

## 6. Bilan et portée scientifique

**Exercice fictif exécuté.** Les huit détections stellaires et les sept essais de recalage se terminent.
Les sept modèles satisfont les critères historiques et les copies restent intactes.
Cette réussite sur un champ étoilé fictif ne démontre aucune récupération de comète.

**Essai réel terminé, recalage refusé.** La fenêtre rapprochée a été sélectionnée et scellée avant pixels.
Le détecteur stellaire et les essais de recalage historiques ont été exécutés.
Les modèles restent refusés : les effectifs d’ajustement et de contrôle ainsi que leur répartition ne satisfont pas les critères.
Des contrôles sont retrouvés, mais leur effectif reste insuffisant.
Des écarts résiduels admissibles ne compensent pas un effectif ou une couverture insuffisants.
Les copies et le manifeste restent intacts ; aucun seuil ou plafond n’a changé.
Le code `2` conserve ce refus attendu ; la garde ne signale aucun dépassement.
Aucun profil de mobile, recherche de comète ou essai de récupération n’a été exécuté.
Ce résultat ne signifie pas que la comète a été cherchée puis manquée.
Les `115` tests ciblés et historiques passent ; ils vérifient le logiciel, pas une récupération astronomique.

Les modèles, seuils, plafonds et anciens résultats restent conservés.
Les données, chemins, heures, coordonnées et résultats détaillés réels restent privés.
Une admission du recalage ne confirme aucune récupération ou identité physique.
Un refus ne prouve pas l’absence de comète.
La recherche de mobiles, les injections, le recalage faible, les catalogues et COM-01 ne sont pas exécutés ici.
L’**astrométrie absolue** relie des positions aux coordonnées célestes ; elle reste non qualifiée.
UTC reste aussi non qualifié.
Les contrôles logiciels et la revue interne ne constituent pas une validation scientifique indépendante.



**Suite proposée REG-16, non exécutée.** Examiner les effectifs réservés depuis les JSON conservés et les règles historiques.
Vérifier si le nombre d’étoiles de contrôle disponibles permet de satisfaire les critères inchangés.
Ne pas confondre partition des étoiles source et identité des étoiles de référence.
Cette vérification descriptive n’ajoute pas de seuil et ne relance aucun ajustement.
Son mandat et son plan doivent précéder son exécution.

Le [chapitre 121 du tutoriel](TUTORIEL.md#121-essayer-des-poses-de-comète-plus-rapprochées--reg-15) accompagne cet exercice.
La [feuille de route](../ROADMAP.md) distingue préparation, essais et résultats encore ouverts.
Les phrases courtes et le schéma ne démontrent ni conformité WCAG, certification ISO ou compréhension enfant.
