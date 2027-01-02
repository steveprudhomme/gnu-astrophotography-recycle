# Surveiller le vrai processus Python sans image

[English version](en/SURVEILLANCE-PROCESSUS.md).

**But.** Vérifier quel programme utilise la mémoire et arrêter son groupe si une limite est dépassée.
Ce guide accompagne `0.17.0-alpha.60`, équivalent Python `0.17.0a60`.
**État : correctif et démonstration vérifiés sans image ; nouveaux essais scientifiques toujours suspendus.**

Le [plan REG-18-G](../ROADMAP.md#reg-18-g--surveillance-du-vrai-processus-1er-janvier-2027) a été publié avant le correctif.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre le problème

Un **processus** est un programme en cours d’exécution.
Son **PID** est le numéro que Windows lui attribue.
Un **lanceur** démarre un autre programme.
Dans cet environnement Windows, le lanceur Python et le programme de calcul ont des PID différents.

La première garde REG-18 mesurait le lanceur.
Ses relevés d’environ 4 Mio ne décrivent donc pas la mémoire du calcul.
Les [résultats fictifs REG-18](ESSAI-STELLAIRE-FICTIF.md#6-lire-le-bilan-et-ses-limites) restent conservés avec cette limite.
Le correctif ne répare pas leurs anciennes mesures.

![Schéma conceptuel : lanceur suspendu, groupe Windows, identité du vrai processus, mesure avant tâche et arrêt du groupe](images/surveillance-processus.svg)

**Lire sans image.** Le coordinateur crée un groupe Windows avant de libérer le lanceur suspendu.
Le vrai programme Python transmet son PID dans un échange propre à ce lancement.
La garde vérifie que ce programme appartient au groupe avant d’autoriser sa tâche.
Elle mesure ensuite sa mémoire, puis effectue un contrôle final avant sa sortie.
Un dépassement ou une erreur entraîne l’arrêt du groupe, y compris ses membres encore actifs.
Ce schéma explique le fonctionnement ; il ne montre ni photo, capture d’écran ou mesure réelle.

## 2. Garder les mêmes limites

Un **groupe Windows**, appelé *Job Object*, rassemble les processus surveillés.
Sa fermeture permet d’arrêter ses membres.
La **mémoire résidente** est la mémoire physique associée au processus.
La **RAM libre** est la mémoire de travail encore disponible sur l’ordinateur.
Un **Mio** vaut 1 048 576 octets ; un **Gio** vaut 1 073 741 824 octets.

| Contrôle de production | Valeur conservée |
|---|---|
| Durée maximale | 600 secondes |
| Mémoire résidente | Strictement inférieure à 4 Gio |
| RAM libre | Strictement supérieure à 1 Gio |
| Disque libre | Strictement supérieur à 3 Gio |
| Intervalle de mesure | 0,1 seconde |

Ces limites restent identiques ; les essais ne les abaissent pas pour provoquer un arrêt.
La surveillance est **échantillonnée** : elle lit l’état à intervalles réguliers.
Elle ne garantit pas une limite matérielle instantanée d’allocation.
Le contrôle final conserve une dernière mesure avant la sortie du vrai processus.

## 3. Préparer un essai sans image

**Prérequis.** Utiliser Windows et PowerShell à la racine du dépôt, avec son environnement Python installé.
Le [guide d’installation](../INSTALL.md) décrit cette préparation.
Cet exemple ne constitue pas une nouvelle commande publique `gar`.

L’essai utilise seulement une allocation fictive de 64 Mio, des attentes et des messages de contrôle.
Une **allocation** réserve de la mémoire pour le programme.
L’exemple touche les pages réservées pour rendre leur utilisation observable.
Il ne génère ni image, FITS, source stellaire, détection ou recalage.

1. Ouvre le dossier du dépôt dans PowerShell.
   Résultat attendu : les dossiers `examples` et `src` sont visibles.
2. Vérifie que le dossier de sortie n’existe pas.

```powershell
Test-Path local/reg18g-demo
```

   Résultat attendu : `False` pour une première exécution.
3. Lance la démonstration sans image.

```powershell
.venv/Scripts/python.exe -B examples/process_guard_demo.py --output local/reg18g-demo
```

   Résultat attendu : un rapport local, avec les contrôles réussis ou leurs erreurs expliquées.
4. Ouvre le rapport comme texte.

```powershell
Get-Content local/reg18g-demo/result.json
```

   Résultat attendu : les identités, les mesures disponibles, les arrêts et l’état de chaque essai.

Le [programme de démonstration](../examples/process_guard_demo.py) conserve les cas exécutables.
Le [composant de surveillance](../src/gar/process_guard.py) contient les contrôles de processus.
Choisis un autre dossier neuf pour un nouvel essai documentaire ; ne supprime pas les preuves précédentes.

## 4. Distinguer les essais et les mesures

| Cas sans image | Contrôle attendu | Portée |
|---|---|---|
| Allocation de 64 Mio | Vrai PID reconnu et hausse de mémoire observée | Mesure réelle sur une tâche fictive |
| Fin normale | Contrôle final et sortie terminée | Aucun processus de la tâche restant |
| Erreur du programme | Erreur conservée et groupe fermé | Pas de succès inventé |
| Dépassement mémoire simulé | Arrêt réel du groupe | Valeur de contrôle simulée, pas allocation de 4 Gio |
| Identité absente ou douteuse | Tâche refusée | Aucune substitution silencieuse par le lanceur |

Une simulation transmet au contrôle une valeur qui atteint la limite conservée.
Elle vérifie la décision et l’arrêt réel ; elle ne mesure pas une consommation réelle de 4 Gio.
Les rapports doivent distinguer clairement ces deux choses.
Les essais ne qualifient aucune observation astronomique.

## 5. Résoudre un problème

| Symptôme | Action | Vérification |
|---|---|---|
| Dossier déjà présent | Choisir un autre dossier sous `local` | Anciennes preuves conservées |
| Windows ou mesure indisponibles | Conserver le refus | Aucun résultat mémoire inventé |
| PID absent ou incohérent | Conserver l’arrêt expliqué | Aucune tâche autorisée sous une identité douteuse |
| Allocation non visible | Lire les mesures et l’état du contrôle | Essai signalé incomplet, sans changer de limite |
| Arrêt de limite simulé | Lire le cas de démonstration | Arrêt attendu, clairement distingué d’une mesure réelle |
| Commande stellaire bloquée | Lire le mandat courant | Aucun nouveau calcul scientifique autorisé |

Une erreur de surveillance doit interrompre la tâche et conserver sa raison.
Ne contourne pas ce refus en retirant le groupe ou en relevant les plafonds.

## 6. Lire le bilan et la suite

**Correctif vérifié sans image.** La démonstration exécutée par le coordinateur donne `status: pass` et six contrôles vrais.
Son rapport utilise le schéma `gar-process-guard-demo-1`.
L’agent documentaire a relu ce rapport ; il n’a pas relancé les cas.

| Cas observé | État | Preuve conservée |
|---|---|---|
| Allocation de 64 Mio | `complete` | Vrai processus identifié, hausse mémoire observée, contrôle final et groupe vide |
| Erreur fictive | `worker_error` | Code de retour `1`, erreur conservée et groupe vide |
| Limite simulée | `stopped` | Raison `resident_limit`, valeur simulée distinguée et groupe arrêté |

Dans le cas d’allocation, les PID du lanceur et du programme sont distincts.
La mémoire mesurée passe d’environ 16,53 Mio à une pointe de 82,11 Mio.
La hausse observée est donc d’environ 65,58 Mio ; ces valeurs décrivent cet essai, pas un minimum universel.
Les trois cas ont un contrôle d’identité réussi et un groupe vide après fermeture.
Les durées et les pointes exactes peuvent varier sur un autre ordinateur.

| Champ du rapport | Valeur observée | Sens |
|---|---|---|
| `checks.actual_worker_identified` | `true` | Vrai processus identifié dans les trois cas |
| `checks.memory_growth_observed` | `true` | Allocation fictive visible dans les mesures |
| `checks.limit_stops_job` | `true` | Dépassement simulé suivi d’un arrêt réel |
| `checks.all_groups_empty` | `true` | Aucun membre restant après fermeture |
| `original_memory_evidence_requalified` | `false` | Anciennes mesures REG-18 toujours incomplètes |
| `images_used` | `false` | Aucune image utilisée |
| `reserved_replayed` | `false` | Aucun rejeu de réserve |

La limite simulée garde la valeur de production de 4 294 967 296 octets.
Le champ `simulated_readings` vaut `true` dans ce cas ; la pointe réellement mesurée reste conservée séparément.
Aucune allocation réelle de 4 Gio n’est faite pour provoquer cet arrêt.
La démonstration comprend trois cas ; les autres refus sont vérifiés dans les tests ciblés.

La mesure finale suit le message de fin et précède l’autorisation de sortie du processus.
Le champ `final_reading_after_completion` vaut `true` pour la fin normale et l’erreur fictive.
Il reste `false` pour le cas de limite arrêté, qui n’atteint pas une fin normale.
**16 tests ciblés passent sans image.** Les [tests de processus](../tests/test_process_guard.py) couvrent identité, mesure, refus et fermeture.
Les 95 anciens tests avec images fictives n’ont pas été relancés pour ce mandat.
La démonstration du code final reste dans `local/reg18g-verified/result.json`.
La sortie `local/reg18g-demo` de la procédure est un exemple de chemin ; elle doit être neuve à son utilisation.
Le message scientifique reste `Nouvel essai scientifique non autorisé. / New scientific trial not authorized.`
L’appel direct du processus interne est aussi refusé sans contexte surveillé.

Le correctif ne répare pas les anciennes preuves mémoire REG-18.
Les commandes scientifiques restent suspendues ; aucun nouveau calcul ou rejeu n’est autorisé par cette livraison.
Les moteurs, seuils, plafonds, résultats historiques et verrou réservé restent conservés.
Les essais de processus n’ont lu ou généré aucune image ; aucun FITS, détecteur, recalage, USB ou catalogue n’a été utilisé.
Ce travail ne démontre ni gain d’étoiles, récupération naturelle, découverte ou validation scientifique indépendante.
L’essai débutant et la conformité globale d’accessibilité restent distincts.

Le [chapitre 125 du tutoriel](TUTORIEL.md#125-surveiller-le-vrai-processus-sans-image) reprend le parcours court.
Une décision scientifique devra précéder tout autre essai sur les scènes ou les copies Seestar.

## Références

Microsoft. (s. d.). *GetProcessMemoryInfo function (psapi.h)*. Microsoft Learn. [Fonction de lecture des statistiques mémoire](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-getprocessmemoryinfo).

Microsoft. (s. d.). *Process memory usage information*. Microsoft Learn. [Mémoire résidente et autres statistiques](https://learn.microsoft.com/en-us/windows/win32/psapi/process-memory-usage-information).

Python Software Foundation. (s. d.). *venv — Creation of virtual environments*. Python 3.13 documentation. [Environnements virtuels et lanceurs Windows](https://docs.python.org/3.13/library/venv.html).
