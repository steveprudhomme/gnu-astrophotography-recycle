# Vérifier les copies et préparer un rejeu local

[English version](en/CONTRAT-REJEU-LOCAL.md).

**But.** Vérifier les huit copies retenues par REG-08 et préparer une recette de recalage reproductible.
Une **pose** est une image prise pendant une exposition.
Une **fenêtre** réunit ici huit poses déjà sélectionnées.
REG-09 garde cette sélection, son ordre et sa première pose comme référence.
Il accompagne `0.17.0-alpha.50`, équivalent du paquet `0.17.0a50`.
**État : huit copies vérifiées et contrat prêt, sans exécution du recalage.**

Le [plan REG-09](../ROADMAP.md#reg-09--vérifier-les-copies-et-sceller-le-rejeu-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu et son lien privé ne sont pas redistribués.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) accompagnent le parcours français et anglais.
L’objectif pédagogique vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant ou niveau scolaire n’est déclaré vérifié.

## 1. Comprendre ce qui est vérifié

Un fichier **FITS** conserve les pixels et des renseignements sur leur acquisition.
Son **en-tête** contient ces renseignements sous forme de champs nommés.
Une **carte** est une entrée de cet en-tête.
Un **HDU** est une partie du fichier FITS ; le HDU primaire porte ici le numéro `0`.

Une **empreinte SHA-256** est un résumé calculé des octets d’un fichier.
Deux empreintes égales permettent de vérifier que la copie correspond au fichier attendu.
Cette vérification ne prouve ni origine certaine, identité stellaire ou exactitude scientifique.
Un **manifeste** liste les fichiers autorisés et leurs empreintes attendues.
Le **workset** est ici un manifeste de copies locales déjà préparées.

REG-09 lit tous les octets nécessaires au calcul des empreintes.
Il ouvre aussi chaque FITS au plus une fois, en lecture seule, pour son en-tête.
Il ne décode pas les valeurs des pixels et n’accède pas à `.data`.
Calculer une empreinte n’est donc pas mesurer une image.

![Schéma entièrement fictif : copies locales, empreintes et en-têtes, compatibilité, puis contrat scellé ou arrêt](images/contrat-rejeu-local.svg)

**Lire sans image.** Huit copies locales entrent dans une vérification d’empreintes et d’en-têtes.
Le programme examine ensuite les identités, la configuration et l’ordre déclaré des poses.
Un accord produit une recette scellée ; un désaccord conserve un arrêt et son motif.
La recette prépare un rejeu distinct ; elle ne calcule aucun recalage.
Le dessin ne représente aucune photo ou sortie réelle.

## 2. Retrouver les copies sans suivre les archives

Un fichier **JSON** conserve des valeurs nommées que le programme peut relire.
REG-09 utilise seulement les JSON et chemins de copies explicitement scellés avant la vérification.
Il conserve la fenêtre, les huit identités, leur ordre et la référence choisis par REG-08.
Il ne remplace aucune pose après un refus.

L’identité associe l’empreinte du fichier au numéro de HDU.
Pour ce contrat, seules les identités du HDU primaire `0` sont admises.
Les trois empreintes enregistrées dans le workset doivent être égales.
Une ressemblance de nom, d’heure ou de position ne remplace pas cette association.

Un **alias local** est un autre chemin de copie possédant la même empreinte.
Les alias restent consignés, sans mélange de contenus.
Le choix suit l’ordre des worksets scellés, puis le chemin local en ordre lexical.
Cet ordre compare les textes selon une règle fixe.
Les huit chemins retenus sont explicites dans le manifeste avant la vérification.

Les anciens chemins source restent des étiquettes.
Le programme ne les résout pas et ne les ouvre pas.
Il n’accède à aucun support USB et ne crée aucun nouveau dossier sur les supports sources.
Les copies vérifiées restent des fichiers locaux réguliers, sans lien symbolique ou jonction.
Un **lien symbolique** ou une **jonction** renvoie vers un autre chemin.
Le contrat les refuse pour garder les lectures dans le dossier prévu.

## 3. Examiner les en-têtes et la compatibilité

REG-09 compare les champs des en-têtes aux cartes conservées dans les manifestes.
Un écart bloque le contrat ; il ne déclenche aucun remplacement de fichier.

| Vérification | Résultat attendu |
|---|---|
| Identité | Empreinte attendue, HDU primaire `0` et ordre REG-08 conservés |
| Structure | Image primaire en deux dimensions, dimensions positives et BITPIX standard |
| Intégrité physique | Taille suffisante pour les données déclarées, sans décodage des pixels |
| Configuration | Instrument, cible, filtre, Bayer, exposition, mode et échelle compatibles |
| Temps déclaré | Huit valeurs lisibles, croissantes et sur une même date déclarée |

**BITPIX** décrit le type et la taille de stockage des valeurs FITS.
**Bayer** désigne l’organisation des filtres colorés devant certains capteurs.
**BSCALE** et **BZERO** décrivent une transformation des valeurs stockées.
Leur comparaison vérifie la compatibilité ; elle n’applique pas cette transformation aux pixels.

La configuration historique conserve les dimensions, `OBJECT`, `INSTRUME`, `FILTER`, `BAYERPAT`, `EXPTIME`, `EQMODE` et `TIMESYS`.
Le contrat compare aussi `GAIN`, `BSCALE`, `BZERO` et la date déclarée.
Ces vérifications ne modifient aucun moteur ou seuil historique.

`DATE-OBS` conserve l’heure déclarée de la pose.
Les huit valeurs doivent être strictement croissantes.
Les écarts entre poses voisines restent au plus `1800` secondes.
Un champ requis absent, illisible ou incompatible conserve son motif de blocage.

Une heure lisible ne prouve pas que l’horloge était exacte.
Un `TIMESYS` déclaré ne qualifie pas à lui seul l’échelle **UTC**, le temps universel coordonné.
REG-09 conserve cette inconnue dans le contrat et les résultats.

## 4. Lire le contrat sans lancer le rejeu

Un **contrat scellé** est une recette qui fixe ses entrées, ses règles et les empreintes de ses sources.
Le **recalage** cherche une rotation et un déplacement pour superposer deux images.
La recette prévoit un futur essai sur cette seule fenêtre, avec la première pose comme référence.
REG-09 ne lance pas cet essai.

| Élément historique | Valeur conservée |
|---|---:|
| Poses de la fenêtre | `8` |
| Centres utilisés pour les triangles | Au plus `80` |
| Tolérance entre longueurs de triangles | `2` pixels |
| Hypothèses | Au plus `1000` |
| Rayon d’association | `3` pixels |
| Paires d’apprentissage | Au moins `20` |
| Paires de contrôle | Au moins `10` |
| Erreur médiane des contrôles | Au plus `0,75` pixel natif |
| Percentile 95 des erreurs | Au plus `1,5` pixel natif |
| Répartition des contrôles | Au moins `6` cellules et `4` quadrants |

Les paires d’**apprentissage** calculent un modèle ; les paires de **contrôle** mesurent ensuite ses erreurs.
La **médiane** sépare les erreurs en deux moitiés.
Le **percentile 95** est une valeur sous laquelle se trouvent 95 % des erreurs considérées.
Une **cellule** est une case de la grille ; un **quadrant** est un quart de l’image.

La recette conserve aussi les autres paramètres et les empreintes exactes des sources historiques.
Un état prêt indique que les vérifications de préparation ont réussi.
Il ne valide ni matrice, identité stellaire, recalage, horloge ou astrométrie absolue.
Il ne permet pas d’annoncer une découverte.
L’exécution de cette recette reste une prochaine étape distincte.

## 5. Refaire l’exercice entièrement fictif

**Public.** Débutants accompagnés qui souhaitent vérifier une recette avant un calcul d’image.
**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement Python décrit dans [INSTALL.md](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Le dossier de sortie doit être neuf ; conserver les résultats précédents.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/replay_contract_demo.py --output local/reg09-demo
```

**Résultat attendu.** Le dossier `local/reg09-demo` contient huit FITS entièrement fictifs et les preuves de leur vérification.
Les fichiers réels de l’utilisateur ne servent pas à cet exercice.
Les pixels fictifs et les métriques des anciens modèles sont des entrées déclarées, pas des sorties de détecteur ou d’ajustement.
Les FITS fictifs sont sous `inputs/copies/` ; les résultats de vérification sont sous `prepared/`.
Le code attendu est `0` si le contrat est prêt, ou `2` si la préparation reste bloquée.
Ce code n’atteste aucun recalage ou résultat astronomique.

2. Ouvrir le résultat sauvegardé.

```powershell
Get-Content -LiteralPath local/reg09-demo/prepared/result.json
```

**Résultat attendu.** Le résultat distingue les vérifications des copies, les métadonnées et la préparation du contrat.
Un blocage conserve sa raison ; aucune pose n’est remplacée pour poursuivre.

3. Comparer les empreintes avant et après.

**Résultat attendu.** Chaque copie conserve son empreinte attendue.
L’ouverture d’un en-tête ne modifie pas le FITS.
Les [sources de démonstration](../examples/replay_contract_demo.py) et les [tests](../tests/test_replay_contract.py) restent consultables.

4. Si l’état vaut `ready_for_future_replay`, afficher l’empreinte du contrat.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath local/reg09-demo/prepared/contract.json
```

**Résultat attendu.** Le champ `Hash` correspond à `contract_sha256`, sans tenir compte des majuscules.
Une différence conserve son motif ; ne pas remplacer l’empreinte attendue.

5. Vérifier la portée du contrat préparé.

**Résultat attendu.** Les règles restent figées, mais aucun détecteur ou ajustement n’a été exécuté.
La version anglaise utilise les mêmes commandes, unités, exemples et limites.

### Retrouver les preuves dans les fichiers produits

Le résultat utilise le schéma `gar-local-replay-preparation-1`.
`status=ready_for_future_replay` indique une préparation conforme ; `status=blocked` conserve un blocage.
`frames` conserve les huit vérifications, leurs `reasons` et leurs alias locaux.
Chaque pose garde `sha256`, `sha256_before` et `sha256_after`, les empreintes attendue, avant et après.
`header_opened` indique si l’en-tête a été ouvert.
`blocking_reasons` conserve les motifs par pose et les incompatibilités entre poses.

`json_inputs_unchanged` et `copies_unchanged` décrivent les contrôles d’intégrité réalisés.
`fits_header_opens` compte les ouvertures d’en-têtes, sans indiquer un décodage des pixels.
`external_source_paths_accessed` et `USB_access` restent `false`.
`pixels_decoded`, `fit_performed`, `new_candidate_search`, `COM01_executed` et `matrix_revalidated` restent aussi `false`.
`clock_qualified` et `absolute_astrometry_qualified` restent `false` ; les heures et positions célestes ne sont pas qualifiées.

Si les huit copies sont conformes, `prepared/contract.json` utilise le schéma `gar-local-replay-contract-1`.
Son état `sealed_not_executed` signifie scellé, mais non exécuté.
Le résultat conserve son empreinte dans `contract_sha256`.
Le contrat fixe `selection`, `frames`, `source_pins`, `registration_parameters`, `criteria`, `processing_parameters` et `execution_limits`.
`operations` conserve `gar.registration.detect` et `gar.archive_processing.fit_registration` pour le futur rejeu.
Ces noms décrivent les fonctions prévues ; ils ne signifient pas qu’elles ont été appelées.
`image_processing_authorized_by_this_file=false` et `next_step_required=true` conservent la séparation avec l’exécution.
Un contrat bloqué ne produit aucun fichier `contract.json`.

## 6. Respecter les limites de lecture

| Élément | Limite REG-09 |
|---|---:|
| JSON autorisés | Ceux du manifeste scellé |
| Taille d’un JSON | Au plus `8` Mio |
| Taille cumulée des JSON | Au plus `32` Mio |
| Copies FITS retenues | `8` |
| Taille d’une copie | Au plus `32` Mio |
| Taille cumulée des copies | Au plus `256` Mio |
| Ouverture FITS | Une fois par fichier, en lecture seule, pour l’en-tête |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Le [lecteur REG-09](../examples/prepare_local_replay.py) garde les chemins et les sorties dans les dossiers locaux autorisés.
Les nouveaux rapports restent privés sous `local/`, dans un dossier neuf sans lien symbolique ou jonction.
Les identifiants, dates, positions, chemins et en-têtes réels ne sont pas publiés.
Aucun moteur historique, seuil, plafond ou ancien résultat n’est remplacé.
REG-09 ne recherche aucun objet mobile et n’exécute pas COM-01.

## 7. Dépanner par symptôme

| Symptôme | Action et résultat vérifiable |
|---|---|
| Commande Python introuvable | Reprendre l’installation ; vérifier la présence de l’environnement local |
| Dossier de sortie déjà présent | Choisir un autre dossier neuf ; conserver les résultats précédents |
| Copie attendue absente | Conserver le blocage ; ne pas chercher sur l’USB |
| Empreinte différente | Garder le refus ; ne pas remplacer la copie ou l’empreinte attendue |
| Plusieurs chemins pour la même empreinte | Lire les alias et la règle fixe de choix |
| En-tête différent des cartes conservées | Garder les deux preuves et le motif du désaccord |
| Temps illisible ou ordre incohérent | Conserver l’incertitude ; ne pas inventer une heure |
| Contrat bloqué | Lire les motifs ; préparer leur résolution dans une étape distincte |
| Contrat prêt | Conserver la recette ; attendre l’étape distincte de rejeu |

## 8. Bilan et vérifications

### Vérification entièrement fictive

La démonstration a été exécutée avec succès sur huit FITS entièrement fictifs.
Les pixels et métriques sont des entrées déclarées, sans détecteur ou ajustement.
Les fichiers fictifs ont des images de `16 × 16` pixels ; cette taille ne teste pas une détection stellaire.

| Champ vérifié | Résultat fictif |
|---|---|
| `status` | `ready_for_future_replay` |
| `fits_header_opens` | `8` |
| `copies_unchanged` | `true` |
| `json_inputs_unchanged` | `true` |
| État du contrat | `sealed_not_executed` |
| Empreinte du contrat | Identique à `contract_sha256` |
| `pixels_decoded` et `fit_performed` | `false` |
| `clock_qualified` | `false`, même avec un `TIMESYS` déclaré |

L’empreinte du contrat a aussi été vérifiée avec `Get-FileHash`.
Ces contrôles exercent la préparation, pas la détection d’une étoile ou la précision du recalage.

### Bilan réel général

La vérification réelle surveillée est terminée ; les `307` tests ciblés et historiques passent.
Les huit copies ont été retrouvées par empreinte et HDU primaire `0` dans les manifestes locaux.
Leurs huit en-têtes sont conformes aux cartes conservées et à la configuration attendue.
Les heures restent sur une même date déclarée, dans un ordre croissant et avec les écarts permis par le contrat.
Les copies et la chaîne JSON restent identiques.

Le résultat vaut `ready_for_future_replay` et ne contient aucun motif de blocage.
Le contrat vaut `sealed_not_executed` ; son empreinte a été vérifiée.
Aucun pixel n’a été décodé et aucun ajustement n’a été exécuté.
Aucune écriture FITS, aucun accès USB ou réseau d’analyse n’a été utilisé.
Les identifiants, dates, chemins, empreintes et autres détails réels restent privés.

Ce résultat ne qualifie ni UTC, matrice, astrométrie ou identité stellaire.
Aucune nouvelle candidature n’a été recherchée ; COM-01 reste non exécuté.
**Suite proposée REG-10, non exécutée.** Exécuter un seul rejeu borné de recalage sur ces huit copies, depuis le contrat scellé.
Conserver les fonctions historiques `detect` et `fit_registration`, leurs paramètres et tous les refus.
Ce prochain essai ne comprendrait aucune recherche de mobile ou exécution de COM-01.

Les contrôles logiciels ne constituent pas une validation scientifique indépendante.
Un schéma ou une traduction ne démontre pas une conformité WCAG, un audit ISO ou un essai débutant.

Le [chapitre 115 du tutoriel](TUTORIEL.md#115-vérifier-les-copies-et-sceller-le-rejeu--reg-09) accompagne l’exercice.
Le [suivi courant](../ROADMAP.md) conserve les étapes proposées, exécutées et encore ouvertes.
