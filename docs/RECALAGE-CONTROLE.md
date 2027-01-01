# Construire un recalage, puis le contrôler

[English version](en/RECALAGE-CONTROLE.md).

**But.** Construire un placement des images avec des étoiles d’apprentissage, puis le vérifier avec des témoins séparés.
Ce contrat REG-01 conserve les six critères historiques et fournit un arrêt explicite lorsque les conditions ne suffisent pas.
Il accompagne `0.17.0-alpha.42`, équivalent de paquet `0.17.0a42`.
**État : composant livré ; contrôle réel bloqué avant ajustement.** Aucun nouveau recalage réel ou succès de récupération de comète n’est annoncé.

Ce parcours vise les débutants dès 10 ans avec accompagnement.
Cet objectif n’est pas un niveau scolaire vérifié ou un essai enfant.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) restent applicables, sans annonce de conformité globale.
Le [plan REG-01 du 1er janvier 2027](../ROADMAP.md#reg-01--contrat-de-recalage-contrôlé-1er-janvier-2027) précède le code.
Le coordinateur a relu le guide de projet privé le 1er janvier 2027.
Aucun lien Drive privé ou contenu de ce guide n’est redistribué.

## 1. Comprendre le calque et les témoins

Imagine deux feuilles portant les mêmes points.
Un premier groupe aide à tourner et déplacer un calque pour superposer les feuilles.
Un autre groupe vérifie ensuite le placement, sans déplacer le calque pour améliorer son propre résultat.
Si ces témoins échouent, nous conservons le refus.

Un **recalage** place les étoiles de deux images dans un même repère.
Un **recalage rigide** utilise une rotation et un déplacement, sans étirer le calque.
Une **paire** associe deux positions supposées représenter la même étoile, dans l’image source et l’image de référence.
Un **identifiant** est une étiquette qui distingue une étoile déclarée dans chaque image.
Les paires d’**apprentissage** construisent le modèle ; les **témoins de contrôle** le vérifient ensuite.
Un **pixel natif** est une case de l’image d’origine, avant agrandissement pour regarder.

![Schéma conceptuel : paires fournies, apprentissage et témoins disjoints, modèle rigide puis contrôles et décision conservée](images/recalage-controle.svg)

**Lire sans image.** Les paires fournies sont vérifiées avant l’ajustement, puis séparées en apprentissage et témoins.
Seul l’apprentissage construit la rotation et le déplacement.
Le modèle et les témoins entrent ensuite dans les contrôles ; aucun témoin ne retourne dans l’ajustement.
La décision conserve un modèle contrôlé ou un refus expliqué.
Les nombres indiquent les conditions du contrat, pas un résultat mesuré sur des photos.
Le dessin est conceptuel, sans capture d’écran ou donnée d’observation.

## 2. Lire le contrat avant le calcul

| Champ | Contrat REG-01 |
|---|---|
| Objectif | Empêcher qu’un placement sans contrôles suffisants soit présenté comme utilisable |
| Livrable | Module distinct, tests fictifs, exemple reproductible et bilan des rapports conservés |
| Critère de fin | Six critères satisfaits, ou arrêt expliqué avant ajustement si une condition nécessaire échoue |
| Étapes | Vérifier les paires, séparer les rôles, ajuster, contrôler, conserver la décision |
| Responsable | Coordinateur pour le code, les essais et la publication ; agent documentaire pour ce guide |
| Dépendances | Paires fournies avec provenance et rôles déclarés avant calcul |

Le nouveau module `src/gar/controlled_registration.py` ne détecte pas les étoiles et ne les apparie pas automatiquement.
Il reçoit des paires déjà fournies ; leur identité physique reste une hypothèse à vérifier.
Il ne fabrique pas une vérité de position depuis le modèle qu’il évalue.
Les identifiants source et référence doivent être uniques ; apprentissage et témoins ne partagent aucune étoile déclarée.

Des étiquettes distinctes ne prouvent pas, à elles seules, l’indépendance physique des étoiles ou la justesse des correspondances.
La provenance des paires doit expliquer comment elles ont été obtenues.
Une paire issue du modèle évalué ne devient pas une vérité indépendante par simple changement d’étiquette.
Une image comparée à elle-même ne fournit pas un contrôle indépendant du recalage.

Avant l’ajustement, les positions doivent être finies et situées dans leurs deux images.
Une valeur finie est un nombre ordinaire, sans valeur infinie ou indéfinie.
Les points nécessaires à la géométrie ne doivent pas être tous alignés sur une seule droite.
Les témoins doivent être répartis dans l’image ; un petit groupe serré ne contrôle pas tout le champ.
Aucun témoin n’est retiré après son résultat et aucune variante n’est choisie grâce à ses erreurs.

## 3. Garder les six critères historiques

Un **résidu** est l’écart entre deux positions associées après recalage.
La **médiane** partage les écarts triés en deux groupes égaux.
Le **P95** est une valeur que `95` % des écarts ne dépassent pas.
Les distances restent en pixels natifs ; elles ne donnent pas une précision absolue sur le ciel.
Une association est comptée si son écart reste dans le rayon historique de `3` pixels.
Les résidus de tous les témoins sont conservés, y compris hors de ce rayon.
Le comptage ne retire pas les mauvais témoins du calcul des erreurs.

| Critère | Limite conservée |
|---|---|
| Associations d’apprentissage dans le rayon historique | Au moins `20` |
| Associations de contrôle dans le rayon historique | Au moins `10` |
| Médiane des résidus de contrôle | Au plus `0.75` pixel natif |
| P95 des résidus de contrôle | Au plus `1.5` pixel natif |
| Cases occupées dans la grille `3×3` | Au moins `6` |
| Quadrants occupés | Les `4` |

Une grille `3×3` partage l’image en neuf cases.
Les quadrants sont ses quatre grandes zones : haut gauche, haut droit, bas gauche et bas droit.
La couverture vérifie la répartition des témoins, sans remplacer les contrôles d’erreur.
Tous les critères restent nécessaires ; un petit résidu ne compense pas un manque de témoins.
Les détecteurs, seuils de luminosité, masques et moteurs historiques restent inchangés.

### Pourquoi compter avant d’ajuster ?

Le producteur est le programme qui enregistre la liste des détections.
Une détection est un point signalé par le détecteur, sans identité d’étoile automatiquement confirmée.
Les deux groupes disjoints demandent au moins `20 + 10 = 30` associations distinctes.
Si le catalogue complet du producteur contient moins de `30` détections, cette partition est impossible avec ses seules positions.
Atteindre `30` ne garantit pas les bonnes correspondances, la géométrie ou les erreurs admissibles.
Cette borne est une condition nécessaire, pas une qualification du modèle.
Le nouveau contrat conserve les minima des groupes, sans imposer l’ancienne fraction de répartition.
Un arrêt avant ajustement ne signifie pas qu’un nouveau modèle a été calculé puis refusé.

## 4. Refaire l’exemple entièrement fictif

Suivre le [guide d’installation](../INSTALL.md), puis ouvrir PowerShell à la racine de cette copie du projet.
L’exemple utilise des positions inventées, sans photo Seestar, FITS ou catalogue externe.
Le script reste un exemple ; il ne constitue pas une nouvelle sous-commande de `gar`.
Choisir un dossier de sortie neuf sous `local/`, puis conserver les anciens essais.

1. Exécuter la démonstration fictive.

```powershell
$ErrorActionPreference = 'Stop'
& .\.venv\Scripts\python.exe examples/controlled_registration_demo.py --output local/reg01-demo
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` lorsque l’exemple est produit.
La sortie contient `result.json`, avec un cas accepté et des témoins perturbés entraînant un refus.
Les positions d’apprentissage restent identiques entre ces cas ; les témoins ne choisissent pas le modèle.
Le rapport global indique `input_kind: synthetic` ; chaque résultat suit le schéma `gar-controlled-registration-1`.
Ses cas sont `accepted` et `perturbed_controls`.
Les témoins du second cas sont décalés de `2` pixels, sans déplacer les positions d’apprentissage.

2. Lire les états et les métriques du rapport.

```powershell
Get-Content -LiteralPath local/reg01-demo/result.json
```


**À vérifier.** L’acceptation exige les six critères ; les témoins perturbés restent conservés avec leurs écarts.
Un refus expliqué est un résultat attendu dans cet exercice.
Le succès fictif ne qualifie pas l’identité des étoiles ou le recalage des photos réelles.
`model_usable` décrit l’acceptation conditionnelle ; `fit_performed` indique si l’ajustement a réellement eu lieu.
`criteria` conserve les limites ; `metrics` conserve les écarts et `gates` les six décisions.
Si l’arrêt précède l’ajustement, des métriques peuvent manquer ; leur absence n’est pas un zéro mesuré.

3. Conserver la sortie avant tout nouvel essai.

**À vérifier.** Une destination existante est refusée ; aucun ancien rapport n’est supprimé ou remplacé.
Utiliser un nouveau nom de dossier pour une autre démonstration autorisée.
Cette règle ne permet pas de répéter les essais réels après leur résultat pour choisir le meilleur cas.

## 5. Lire la portée du volet réel

Le volet réel relit seulement les effectifs des modèles S36 déjà conservés dans leurs rapports JSON.
JSON est un format texte qui organise les données par champs.
Les indices doivent former la partition complète et continue enregistrée par le producteur.
Continue signifie ici sans trou, depuis l’indice `0` jusqu’au dernier enregistrement.
Des listes arbitraires ne prouvent pas cette complétude ; la provenance doit l’établir.
Cette borne porte sur les détections enregistrées, pas sur toutes les étoiles du ciel.
Aucun nouveau FITS, catalogue, détecteur ou ajustement réel n’est nécessaire pour cette borne.
Les empreintes du rapport avant et après lecture vérifient qu’il reste intact.
Une empreinte est un code calculé depuis les octets d’un fichier.

Le bilan sépare borne nécessaire, modèle réellement mesuré et qualification.
Une identité de référence et une métrique manquante ne deviennent pas des contrôles réussis.
Les positions ne sont pas reconstruites depuis les anciens modèles pour inventer des témoins.
Les nouveaux détails réels restent privés ; seul leur statut général peut être publié après revue.
Cette mission ne lance ni COM-01, nouvelle lecture d’image de comète ou fouille d’archives.
Le [bilan S36](CLORE-DIAGNOSTIC-ESSAYER-COMETE.md) garde ses recherches indisponibles et ses vues brutes privées.

## 6. Dépanner sans modifier les critères

| Symptôme | Action et résultat à vérifier |
|---|---|
| Sortie déjà présente | Choisir un dossier neuf ; conserver la sortie précédente |
| Identifiant répété ou groupes mélangés | Garder le refus ; vérifier la provenance et les rôles avant un autre contrat |
| Position hors image ou non finie | Conserver l’erreur ; ne pas inventer une position valable |
| Témoins concentrés ou points alignés | Conserver le refus géométrique ; ne pas déclarer le champ contrôlé |
| Pas assez de détections | Garder l’arrêt nécessaire avant ajustement |
| Résidu trop grand | Garder le refus ; ne pas retirer un témoin après résultat |
| Identité de la paire inconnue | Conserver l’hypothèse ; ne pas annoncer une correspondance confirmée |
| Cas fictif accepté | Lire sa portée ; ne pas conclure à une récupération naturelle |

Aucune modification de seuil, nouveau profil faible ou réadmission historique n’est effectuée par ce guide.
Les [règles de la feuille de route](REVISION-ROADMAP.md) distinguent livraison, essai fictif, essai réel et qualification scientifique.
La présence de positions fournies ne prouve pas leur indépendance physique.

## 7. Bilan du 1er janvier 2027

**Composant livré ; contrôle réel bloqué avant ajustement.** Les `50` tests du nouveau composant et du recalage historique passent.
Ce bilan conserve la distinction entre positions fictives connues et identités de paires réelles à établir.

### Exemple fictif reproduit

`result.json` indique `input_kind: synthetic`.
Le cas `accepted` porte le statut `accepted_conditional_on_pairs` ; les six critères passent sous l’hypothèse des paires fournies.
Le cas `perturbed_controls` porte le statut `refused` après le décalage de `2` pixels des témoins.
Les matrices du modèle restent identiques entre les deux cas : les témoins n’ont pas participé à l’ajustement.
Tous leurs écarts restent conservés ; aucun mauvais témoin n’est masqué pour améliorer les statistiques.

Cette réussite vérifie le cas fictif et le refus attendu.
Elle ne prouve pas l’indépendance physique de paires fournies, une précision absolue ou une aptitude sur les photos réelles.

### Bilan réel limité aux effectifs conservés

Sous l’hypothèse de complétude du producteur, les effectifs enregistrés restent sous la borne nécessaire d’une partition `20 + 10`.
Le contrôle réel est donc bloqué avant tout nouvel ajustement ; aucun nouveau modèle réel n’est calculé.
Cette insuffisance d’effectif ne prouve pas une absence d’étoiles dans le ciel.
La référence est distinguée des poses à contrôler ; une comparaison à elle-même ne vaut pas contrôle indépendant.
Les métriques manquantes restent inconnues, sans être remplacées par des zéros.
Les effectifs détaillés, rapports et chemins réels restent privés ; le rapport d’entrée reste intact.

Aucun FITS n’a été relu pour ce bilan et les moteurs et seuils historiques restent inchangés.
COM-01 n’est pas exécuté ; la récupération naturelle de la comète reste bloquée et non qualifiée.
Le critère de livraison du contrat REG-01 est satisfait par le composant et l’arrêt documenté, sans qualification du recalage réel.

### Suite proposée, non exécutée

`REG-02` propose d’obtenir assez d’étoiles réellement mesurées, avec des positions qui ne sont pas fabriquées depuis le modèle évalué.
Son futur contrat conserve les moteurs et seuils historiques.
Cette proposition ne constitue ni nouvelle sélection exécutée, nouveau détecteur ou autorisation implicite de relancer COM-01.
Le [suivi courant](../ROADMAP.md) garde ses conditions et ses dépendances.
