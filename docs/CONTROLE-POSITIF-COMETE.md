# Vérifier si le contrôle positif sur la comète est possible

[English version](en/CONTROLE-POSITIF-COMETE.md).

**But.** Vérifier les conditions nécessaires avant un essai de récupération sur la série locale de comète déjà sélectionnée.
Une **pose** est une image prise pendant une exposition.
Un **contrôle positif** vérifie si une méthode retrouve un signal connu, dans les conditions prévues.
Une **récupération** signifie que la recherche retrouve ce signal avec des preuves suffisantes.
Ce guide accompagne `0.17.0-alpha.55`, équivalent Python `0.17.0a55`.
**État : vérification terminée ; contrôle positif non admissible, sans essai de récupération relancé.**

Le [plan REG-14](../ROADMAP.md#reg-14--admissibilité-du-contrôle-positif-naturel-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu privé n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Distinguer un blocage d’une comète manquée

Une recherche doit pouvoir s’exécuter avant que son résultat ne renseigne sur la récupération d’un objet.
Le **recalage** place les images dans un repère commun, à partir des étoiles.
Un **modèle** conserve la rotation et le déplacement utilisés pour ce repère.
Des étoiles réservées servent de **contrôles** : elles vérifient le modèle sans participer à son calcul.
La première pose définit la référence ; son modèle identité n’est pas un contrôle réussi.

| Situation | Conclusion permise | Conclusion non établie |
|---|---|---|
| Recalage refusé | La recherche dépendante reste bloquée | La comète a été manquée |
| Recherche exécutée sans récupération | Le signal n’est pas retrouvé dans le domaine essayé | Aucun objet n’existe dans les images |
| Proposition compatible | Le signal mérite une vérification | Son identité est confirmée |
| Contrôle positif qualifié | La récupération connue est appuyée par les preuves prévues | Tous les mobiles seront récupérés |

![Schéma fictif : preuves conservées, copies vérifiées, contrôles historiques, admissibilité ou blocage, récupération encore distincte](images/controle-positif-comete.svg)

**Lire sans image.** Le programme relit les preuves locales et contrôle les empreintes des copies.
Il vérifie les critères historiques du recalage.
Un refus ou une valeur inconnue empêche d’admettre la fenêtre comme contrôle positif.
Une fenêtre admissible permet seulement de proposer un essai distinct.
Ce schéma est fictif ; il ne montre aucune observation réelle.

## 2. Garder les preuves et les règles

Les quatre entrées **JSON** sont des fichiers de valeurs nommées.
Elles conservent le plan S36, son résultat aveugle, le rapport de blocage et le résultat technique.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il reste identique.
Le manifeste scellé fixe les entrées attendues avant l’exécution.

La sélection conserve les huit identités, leur ordre, les temps déclarés et les chemins locaux explicites.
Les empreintes sont contrôlées avant et après, sans décoder les pixels.
Lire les octets pour calculer une empreinte ne produit pas une nouvelle mesure d’image.
Le programme n’accède pas à la clé USB et ne consulte aucun catalogue.
Il ne change ni modèle, moteur, seuil, plafond ou résultat historique.

| Critère historique | Valeur conservée |
|---|---:|
| Correspondances d’ajustement | Au moins `20` |
| Correspondances de contrôle | Au moins `10` |
| Médiane des écarts de contrôle | Au plus `0,75` pixel natif |
| Percentile 95 des écarts | Au plus `1,5` pixel natif |
| Cellules occupées | Au moins `6` |
| Quadrants occupés | `4` |

Une **correspondance** relie ici une étoile mesurée à une étoile du repère de référence.
Un **pixel natif** appartient au repère de l’image d’origine.
La **médiane** partage les valeurs ordonnées en deux moitiés.
Le **percentile 95** place 95 % des écarts considérés sous une valeur.
Les cellules et quadrants décrivent la répartition spatiale des contrôles.

Une métrique absente reste inconnue.
Zéro étoile de contrôle ne donne pas un écart nul : aucun écart correspondant n’a été mesuré.
Il faut distinguer un grand écart mesuré d’une valeur non définie.
Le programme n’abaisse aucun critère pour permettre un résultat favorable.

## 3. Refaire un exercice fictif

**Prérequis.** Une copie locale du dépôt, PowerShell et l’environnement du [guide d’installation](../INSTALL.md).
Utiliser la racine du dépôt comme dossier de départ.
Les valeurs de démonstration sont déclarées fictives ; elles ne proviennent pas des photographies de l’utilisateur.

1. Lancer la démonstration suivante.

```powershell
.venv/Scripts/python.exe -B examples/comet_readiness_demo.py | ConvertFrom-Json | Set-Variable -Name reg14Exemple
```

**Résultat attendu.** La variable `reg14Exemple` contient deux cas fictifs ; `synthetic_only` vaut `True`.

2. Afficher le cas fictif admissible.

```powershell
$reg14Exemple.ready | Format-List status, eligible_for_separate_trial, recovery_trial_executed
```

**Résultat attendu.** `status` vaut `ready_for_separate_trial`, l’admissibilité vaut `True` et l’essai exécuté vaut `False`.

3. Afficher le cas fictif bloqué et sa médiane inconnue.

```powershell
$reg14Exemple.blocked | Format-List status, eligible_for_separate_trial, comet_missed
$reg14Exemple.blocked.frames[1].evidence.gates.median_max_pixels | Format-List status, observed
```

**Résultat attendu.** `status` vaut `blocked_prerequisites` et l’admissibilité vaut `False` ; `comet_missed` reste vide (`null`).
La médiane conserve l’état `unknown` et sa valeur reste vide (`null`), plutôt que zéro.

La réussite d’un cas fictif vérifie le logiciel ; elle ne qualifie pas la comète réelle.
Les [sources de démonstration](../examples/comet_readiness_demo.py) et les [tests](../tests/test_comet_readiness.py) expliquent ces cas.
Le [lecteur borné](../examples/run_comet_readiness.py) conserve les contrôles réels dans une sortie locale neuve.
Ses paramètres `--manifest`, `--sha256` et `--output` désignent les entrées scellées et la sortie.
Ne pas remplacer une empreinte différente pour faire passer un refus.

## 4. Dépanner et comprendre le résultat

| Symptôme | Action et résultat vérifiable |
|---|---|
| Python introuvable | Reprendre l’installation ; vérifier l’environnement local |
| Empreinte différente | Conserver le refus ; retrouver l’entrée originale |
| Copie absente | Conserver son état ; ne pas parcourir un support externe |
| Contrôle absent | Garder la valeur inconnue ; ne pas écrire zéro comme écart |
| Modèle refusé | Garder le blocage ; ne pas relancer un ajustement favorable |
| Fenêtre admissible | Préparer l’essai distinct ; ne pas annoncer une récupération |

| Budget conservé | Limite |
|---|---:|
| Poses | `8` |
| JSON | `4`, au plus `8` Mio chacun et `32` Mio cumulés |
| Copies | Au plus `32` Mio chacune et `256` Mio cumulés |
| Durée surveillée | Au plus `600` secondes |
| Mémoire du processus | Moins de `4` Gio |
| RAM libre | Plus de `1` Gio |
| Disque libre | Plus de `3` Gio |

Une interruption conserve sa trace ; aucune relance automatique n’est prévue.
Les rapports, chemins, dates, coordonnées et détails réels restent privés sous `local/`.
Les illustrations et les exemples publics sont fictifs.

## 5. Bilan et prochaine porte

**Exercice fictif exécuté.** Le cas admissible et le cas bloqué donnent les états attendus.
Ils conservent tous deux `recovery_trial_executed=false`, `comet_missed=null` et `natural_recovery_qualified=false`.
Les métriques sont fournies pour l’exercice, sans image ou ajustement.

**Vérification réelle terminée, contrôle positif bloqué.** Les copies et les preuves locales correspondent aux entrées scellées.
Les modèles conservés ne satisfont pas les préconditions strictes du recalage.
Les contrôles absents et leurs écarts non définis restent explicitement conservés.
Les profils dépendants ne sont donc pas évalués comme un essai de récupération exécuté.
Ce résultat ne signifie pas que la comète a été manquée.

Les empreintes avant et après concordent ; les copies et les JSON restent intacts.
Aucun FITS n’est ouvert pour décodage ; aucune nouvelle détection ou aucun ajustement n’est lancé.
Le code de sortie `2` conserve ici le refus attendu ; la garde ne signale aucun dépassement.
Il ne signifie ni erreur scientifique transformée en réussite, ni absence de comète.
Le code `0` décrit une admissibilité complète avec copies intactes, pas une récupération.
Une entrée invalide provoque un échec de code `1`.
Les seuils et plafonds restent inchangés, sans accès USB ou catalogue externe.
Les `85` tests ciblés passent ; ils vérifient le logiciel et la provenance, pas une récupération astronomique.

Les conclusions détaillées et les chemins réels restent privés.
Aucun nouveau candidat, mouvement naturel qualifié ou contrôle positif réussi n’est annoncé.

UTC désigne le temps universel coordonné ; il reste non qualifié ici.
L’**astrométrie absolue** relie une position aux coordonnées célestes ; elle reste aussi non qualifiée.
Une admissibilité logicielle ne confirme aucune identité physique.
Les contrôles et la revue interne ne constituent pas une validation scientifique indépendante.

**Suite proposée REG-15, non exécutée.** Examiner une fenêtre locale de comète plus rapprochée dans le temps, depuis le manifeste existant.
Fixer cette sélection avant l’essai, sans adapter les seuils ou consulter un nouveau catalogue.
Le mandat et le plan de cette étape doivent précéder son exécution.

Le [chapitre 120 du tutoriel](TUTORIEL.md#120-vérifier-le-contrôle-positif-sur-la-comète--reg-14) accompagne cet exercice.
La [feuille de route](../ROADMAP.md) distingue préparation, essais et résultats encore ouverts.
Les phrases courtes et le schéma ne démontrent ni conformité WCAG, certification ISO ou compréhension enfant.
