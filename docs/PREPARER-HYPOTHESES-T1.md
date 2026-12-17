# Préparer des hypothèses vérifiables pour T1

[English version](en/PREPARER-HYPOTHESES-T1.md).

**But.** Préparer des comparaisons avant de chercher une explication aux refus de T1.
Cette étape prépare un protocole ; aucun essai prévu ici n’est exécuté.
Elle ne génère aucune image et ne réalise aucun ajustement.
La version applicative reste `0.17.0-alpha.16` ; son équivalent de paquet reste `0.17.0a16`.
Le schéma documentaire `1.0` ne constitue pas une nouvelle version du logiciel.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut lire les commandes avec elle, puis lui demander de reformuler le résultat attendu.
L’objectif accompagné et le repère du début du secondaire restent distincts.
Aucun essai débutant, niveau scolaire vérifié ou conformité d’accessibilité n’est annoncé.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues.

**Conditions.** Utiliser les documents publics du projet, sans observation, USB, catalogue ou service astronomique.
Ouvrir PowerShell à la racine du projet pour les seules lectures de la section 4.
Python et les outils de mesure ne sont pas nécessaires à ces lectures.
Le [protocole détaillé](PROTOCOLE-HYPOTHESES-T1.md) fait référence pour les grilles, témoins, portes de contrôle et arrêts.
Le [plan S2D-12](../ROADMAP.md#t1-s2d-12--préparer-des-hypothèses-vérifiables-sans-les-exécuter) fixe le périmètre.

## 1. Séparer trois questions

| Question | Ce que nous pouvons dire | Ce qui reste à vérifier |
|---|---|---|
| Que contient le rapport ? | Une valeur, une décision et sa raison sont enregistrées. | Une valeur absente reste absente, jamais zéro. |
| Quelle règle explique le refus ? | Le logiciel applique ses critères conservés. | Cette explication ne démontre pas une cause physique. |
| Quelle hypothèse comparer ? | Une explication possible prévoit des résultats différents selon une intervention précise. | Un résultat contraire ou indécidable doit aussi être prévu. |

Une hypothèse est une explication possible que des contrôles peuvent mettre à l’épreuve.
Un témoin est un cas de comparaison prévu avant l’essai.
Un témoin négatif doit rester stable ; un témoin positif doit présenter le changement volontaire prévu.
Une intervention change un seul élément identifié, pendant que les autres restent fixes.

**Exemple de papier entièrement fictif.** Une carte déclare une longueur de `9 mm` et une règle limite de `7 mm`.
Son refus explique une règle ; il ne prouve pas que la règle graduée était inclinée.
Cette inclinaison serait une hypothèse, avec une comparaison à préparer avant une nouvelle lecture.
Une longueur inchangée serait un résultat contraire ; une graduation illisible rendrait la comparaison indécidable.
Ces nombres servent uniquement à apprendre ; ils ne décrivent ni T1 ni une mesure effectuée ici.

![Schéma conceptuel bilingue : distinguer valeur déclarée, règle et hypothèse, puis conserver les trois issues possibles](images/hypotheses-t1.svg)

**Lire sans image.** La carte fictive porte `9 mm`, pour une règle fictive de `7 mm`.
Trois cases séparent la déclaration, la règle de refus et une hypothèse à examiner.
Le parcours passe ensuite par un plan fixé avant essai, avec une intervention et des témoins.
Les trois issues prévues sont : compatible avec la prédiction, contraire, ou indécidable dans le domaine étudié.
La dernière case indique « préparé, non exécuté » pour H1 à H5.
Les flèches montrent un ordre de réflexion, sans résultat mesuré ou capture d’application.

## 2. Prévoir aussi les résultats contraires

Les cinq hypothèses peuvent coexister.
Le tableau présente des mécanismes à comparer sur des contrôles futurs, sans attribuer une cause aux observations réelles.

| ID et question | Comparaison préparée | Observation compatible | Observation contraire ou limite |
|---|---|---|---|
| H1 — Le départ numérique influence-t-il l’ajustement ? | Changer seulement le départ interne du centre ; conserver guide, fenêtre, masque, poids et bornes. | Des départs donnent des centres ou objectifs différents au-delà des tolérances. | L’accord dans cette grille ne démontre pas un optimum unique partout. |
| H2 — Le centre est-il peu contraint par les données ? | Explorer le centre en réoptimisant la forme et le fond, appelés paramètres de nuisance. | Plusieurs centres ont des objectifs voisins et une faible courbure locale. | Une courbure nette limite cette hypothèse dans ce domaine ; une optimisation instable rend la lecture indécidable. |
| H3 — Le proxy de bruit change-t-il l’incertitude formelle ? | Examiner d’abord la branche algébrique, puis prévoir une variation uniforme du proxy. | La covariance suit la branche attendue à optimum fixe. | Un plancher résiduel peut empêcher sa baisse ; un centre déplacé exige aussi un examen H1. |
| H4 — Le masque ou une forme asymétrique changent-ils le résultat ? | Croiser quatre états de masque et deux états d’asymétrie ; comparer un facteur en gardant l’autre fixe. | Chaque intervention a un effet reproductible dans ses propres contrôles. | Un effet partagé ne sépare pas les mécanismes ; aucun défaut instrumental n’est établi. |
| H5 — La géométrie amplifie-t-elle un écart au contrôle ? | Perturber un seul repère, puis le contrôle seul, sur des coordonnées fictives. | Les vecteurs au contrôle suivent les perturbations géométriques prévues. | Un désaccord local ou du modèle rigide peut rester possible ; aucune cause réelle n’est déduite. |

Un objectif mesure l’écart du modèle aux données selon une règle de calcul.
Un ajustement cherche des paramètres qui réduisent cet objectif.
Pour H2, chaque cellule repart des mêmes paramètres de nuisance que la base, sans reprendre une cellule voisine.
Le profil au déplacement nul doit reproduire l’objectif de base avant toute interprétation.
La covariance décrit ici une incertitude formelle du modèle, sans garantir une incertitude absolue sur le ciel.
Un proxy est un indicateur ; il ne remplace pas une qualification instrumentale.

H3 utilise un seul proxy scalaire par groupe, conservé entre variantes historiques.
Un changement uniforme de poids conserve l’optimum en arithmétique exacte.
Sous le plancher résiduel, diminuer le proxy ne réduit pas la covariance.
Une erreur formelle plus petite, seule, ne prouve donc aucune amélioration.

Pour H4, la dilatation `3×3` concerne le masque invalide natif complet, avant sélection de parité.
Elle peut retirer des voisins appartenant à un autre groupe.
Cet effet seul ne prouve ni saturation ni mélange de sources.
Pour H5, le marqueur d’extrapolation reste descriptif, sans nouveau seuil.

## 3. Garder les critères séparés

| Repère | Valeur conservée | Utilisation |
|---|---:|---|
| Incertitude formelle du centre | `0.5 pixel` | Critère historique d’admission |
| Distance de sensibilité | `0.5 pixel` | Critère historique d’admission |
| Proxy de résidu pondéré | `5`, sans unité pixel | Critère historique d’admission |
| Résidu de contrôle du recalage | `1.5 pixel` | Critère historique d’admission |
| Distance entre centres comparés | `1e-3 pixel` | Tolérance diagnostique préparatoire |
| Différence relative d’objectif | `1e-6`, sans unité | Tolérance diagnostique préparatoire |

Les autres critères historiques restent également intacts.
Les deux tolérances diagnostiques ne remplacent aucun critère d’admission et n’ont pas de portée instrumentale.
La différence relative d’objectif est `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
Tout désaccord numérique doit être rapporté avant interprétation.
Aucun meilleur départ ne sera sélectionné pour réadmettre un ancien refus.
Aucune étoile ou référence ne sera remplacée pour obtenir un résultat favorable.
Aucun seuil ne sera ajusté après lecture des essais.
Une petite grille n’établit ni probabilité de cause ni signification statistique.

Le banc commun futur prévoit `8` conditions et `8` réalisations bruitées par condition, plus un témoin sans bruit par condition.
Cela représente `72` images de base synthétiques prévues, de `81×81` pixels ; aucune n’est créée dans cette livraison.
H4 prévoit aussi `32` cellules sur quatre bases, dont `28` dérivés supplémentaires ; ces nombres ne s’ajoutent pas tous aux bases.
Ses quatre états de masque sont croisés avec deux états d’asymétrie ; chaque comparaison appariée change un seul facteur.
Le centre cible reste celui de la composante principale, sans le remplacer par le centre total du mélange.
Pour H5, l’enveloppe géométrique préparée est un diagnostic, sans valeur d’erreur instrumentale.
PCG64 désigne le générateur prévu ; sa graine fixe une suite reproductible.
La formule est `2026121612 + 100*c + r`, avec `c=0..7` et `r=0..7`.
Les détails et sous-ensembles de chaque intervention restent dans le protocole détaillé et son JSON.
Toutes les réalisations futures devront rester comptées, y compris les refus et les incidents.

## 4. Lire le protocole sans lancer un essai

JSON est un format texte qui organise des valeurs et des listes.
Les commandes ci-dessous lisent seulement `docs/protocols/t1-hypotheses.json`.
Elles ne suivent aucun chemin présent dans ce document.
Elles ne génèrent aucune image et n’appellent aucun calculateur d’ajustement.

1. Charger le protocole public.

```powershell
$protocole = Get-Content .\docs\protocols\t1-hypotheses.json -Raw | ConvertFrom-Json
```

**À vérifier.** La commande termine sans erreur de lecture ou de syntaxe JSON.
Une lecture réussie ne constitue pas une validation scientifique du protocole.

2. Lire le statut et les versions.

```powershell
$protocole | Select-Object schema, schema_version, status, application_version, experiments_executed, synthetic_images_generated | ConvertTo-Json
```

**À vérifier.** `schema` vaut `gar-t1-hypotheses-protocol` et `schema_version` vaut `1.0`.
`status` vaut `not_executed`, soit « non exécuté » ; `application_version` vaut `0.17.0-alpha.16`.
`experiments_executed` vaut `false` et `synthetic_images_generated` vaut `0`.
Ce sont les déclarations du protocole préparé, pas des résultats d’essais.

3. Lire les cinq identifiants et leurs statuts.

```powershell
$protocole.hypotheses | Select-Object id, status | Format-Table -AutoSize
```

**À vérifier.** La liste contient exactement `H1`, `H2`, `H3`, `H4`, `H5`, tous avec `not_executed`.

4. Lire le banc commun et les interventions prévues.

```powershell
$protocole.common_bank | ConvertTo-Json -Depth 12
$protocole.hypotheses | ConvertTo-Json -Depth 20
$protocole.numerical_comparison | ConvertTo-Json -Depth 8
$protocole.execution_gates | ConvertTo-Json -Depth 12
```

**À vérifier.** Distinguer les `72` images de base prévues du compteur `0` d’images générées.
Les `28` dérivés supplémentaires de H4 restent eux aussi non générés.
Comparer les interventions et leurs contrôles au protocole détaillé, avant toute future exécution séparément autorisée.
Une porte de contrôle est une condition obligatoire avant de poursuivre.
Un champ manquant ou un statut différent exige une explication ; ne pas lui inventer une valeur attendue.

## 5. S’arrêter lorsque la comparaison ne répond pas

| Symptôme documentaire | Action utile |
|---|---|
| Fichier introuvable | Vérifier la racine du projet et le chemin exact ; ne pas rechercher une observation de remplacement. |
| Erreur de syntaxe JSON | Conserver le message et signaler le document illisible avant toute interprétation. |
| Identifiant, statut ou valeur inattendus | Comparer la révision au plan publié et demander une revue du protocole. |
| Témoin ou champ requis indisponible | Conserver l’absence et arrêter l’interprétation correspondante. |
| Plusieurs hypothèses restent possibles | Écrire « indécidable dans ce domaine », avec les limites observées. |

Une future exécution nécessite un lot distinct, avec entrées et procédures figées avant les résultats.
Les moteurs, guides, rôles, alias, référence `E0`, scores et décisions historiques restent conservés.
Cette préparation ne qualifie ni UTC, orientation physique, identité, mobilité ou cause instrumentale.
Les détails réels restent privés ; le statut public est uniquement celui d’une préparation.
T1, la fouille générale, la photométrie et les soumissions restent des travaux distincts.

**Petite vérification.** Expliquer une règle ne démontre pas une cause.
Un témoin contraire doit rester visible.
`not_executed` signifie qu’aucun résultat de l’essai préparé n’est disponible.
Si les témoins ne départagent pas les mécanismes, la conclusion reste indécidable dans ce domaine.

## 6. Contrôles documentaires réalisés le 16 décembre 2026

Les commandes PowerShell de la section 4 ont été exécutées sur le protocole public.
Elles retrouvent cinq identifiants non exécutés, `experiments_executed=false`, `synthetic_images_generated=0` et `72` bases prévues.
Les quatre blocs de commandes sont identiques en français et en anglais.
Les dix cibles locales des liens des deux guides existent, y compris les deux protocoles détaillés.
Les deux tutoriels conservent exactement leurs octets précédents avant l’ajout du chapitre 81.

Le SVG est un XML bien formé, avec titre, description et texte de remplacement dans les deux langues.
Son rendu Chrome local de `760×1280` pixels a été examiné visuellement, sans texte coupé.
Une page de contrôle locale dispose aussi l’image et sa description dans une colonne de `380` pixels.
La description garde sa taille de texte lorsque l’image rétrécit.
Le premier cadrage étroit coupait le contenu ; la colonne explicite a corrigé le rendu de contrôle.
Les contrastes calculés du texte valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Cette vérification porte sur les couleurs du SVG, sans audit global.

Les traces et rendus restent dans `local/s2d12-control/docs/`, sans observation privée.
Ces contrôles documentaires ne constituent pas des essais scientifiques, une revue du lecteur GitHub ou un essai débutant.
La figure statique ne comporte aucune commande interactive ; aucun essai clavier de lecteur n’est revendiqué.
