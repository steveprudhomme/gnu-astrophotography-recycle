# Suivre les directions nominales et les paramètres conservés

[English version](en/SUIVRE-DIRECTIONS-T1.md).

**But.** Comparer les paramètres déjà enregistrés aux quatre niveaux, sans recalculer un modèle ou choisir une meilleure direction.
Ce guide accompagne `0.17.0-alpha.34`, équivalent de paquet `0.17.0a34`.
Le [plan S30](../ROADMAP.md#t1-s2d-30--suivre-les-directions-et-les-paramètres-conservés) fixe le contrat avant code.
**État : suivis JSON fictifs et réels terminés.** Les nouveaux détails réels restent privés ; aucune qualification instrumentale n’est déduite.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer suivi nominal et trajectoire céleste

Un modèle représente la lumière par un calcul ; ses paramètres décrivent sa forme et le fond de l’image.
S30 lit seulement les paramètres déjà enregistrés dans S27 et les comparaisons S29.
Ces suivis ne sont pas des trajectoires d’objets célestes et ne créent pas de nouveaux candidats.

`h=(dx,dy)` est un déplacement du centre imposé ; `dx` est horizontal et `dy` vertical.
Un pixel est une case de l’image ; aucun pixel n’est lu ici.
Le facteur S24, appelé `alpha`, réduit les déplacements à chacun des quatre niveaux.
L’identifiant nominal est `n=h/alpha`, calculé avec le côté positif conservé et le facteur exact.
« Nominal » désigne ici une étiquette du déplacement de départ, pas une direction de longueur un.
Diviser par le facteur ne normalise pas la longueur du vecteur.

![Schéma conceptuel : identifiants colinéaires distincts, quatre niveaux, paramètres conservés, différences signées et occurrences répétées](images/suivre-directions-t1.svg)

**Lire sans image.** Les identifiants nominaux `(0.5,0.5)` et `(0.25,0.25)` ont la même orientation mais restent distincts.
Chaque suivi garde ses quatre niveaux, ses deux côtés et les paramètres enregistrés.
Les différences sont signées, sans nouveau score ou seuil.
Les occurrences répétées restent présentes et sont comparées sans rejet.
Le dessin représente le contrat, pas une trajectoire céleste, une capture d’application ou des paramètres mesurés inventés.

## 2. Garder les identifiants et les occurrences

Deux vecteurs sont colinéaires lorsqu’ils suivent la même ligne ; leurs longueurs peuvent être différentes.
Le lecteur ne fusionne donc pas les identifiants colinéaires.
Ils peuvent atteindre un même déplacement à des niveaux différents ; leurs occurrences restent conservées.
Une répétition ne devient pas une observation indépendante.

| Élément du contrat | Nombre ou ordre |
|---|---|
| Niveaux | `1 / 2 / 3 / 4` |
| Facteurs correspondants | `1/2 / 1/4 / 1/8 / 1/16` |
| Directions nominales positives par rôle/groupe | `12` |
| Suivis rôle/groupe/identifiant nominal | `48` |
| Niveaux par suivi | `4` |
| Paires conservées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Occurrences de positions, zéros compris | `400` |
| Clés distinctes rôle/groupe/déplacement | `292` |
| Occurrences répétées conservées | `108` |

Un rôle distingue référence et témoin ; un groupe distingue leurs références conservées.
Le côté positif reste fixé par `dx>0`, ou par `dx=0` et `dy>0`.
Ce choix range les paires ; il ne choisit pas une meilleure direction physique.
Chaque côté est associé à son opposé exact au même niveau, rôle et groupe.
Les coûts des zéros restent bruts, sans soustraction, correction ou recentrage.

## 3. Lire les paramètres sans les transformer en mesures nouvelles

| Paramètres conservés | Lecture simple et limite |
|---|---|
| `sigma_x`, `sigma_y` | Paramètres de largeur du profil selon ses axes |
| `rho` | Paramètre décrivant une liaison entre les axes de la forme |
| Premier coefficient | Multiplie le profil PRF, sans flux ou magnitude calibré |
| Trois autres coefficients | Correction constante et deux pentes du fond |
| Indicateurs de contraintes | État des limites conservé, sans nouvelle borne |
| Arrêt, optimalité et compteurs | Diagnostics du calcul précédent, sans nouvelle qualification |

Une PRF décrit le profil de lumière du modèle ; elle n’est pas recalculée ici.
Les trois termes du fond multiplient `1`, `x-xguide` et `y-yguide` ; la médiane historique est ajoutée séparément.
Le guide est la position de référence du calcul ; il reste conservé.
L’amplitude du profil et les termes du fond restent des paramètres du modèle, sans photométrie calibrée.
La photométrie calibrée relie des valeurs à une mesure de luminosité vérifiée ; cette analyse ne la fournit pas.
Une magnitude est une mesure astronomique de luminosité ; aucune magnitude nouvelle n’est calculée.

Les valeurs finales et les valeurs initiales propres sont toutes conservées.
Une différence signée garde l’ordre de soustraction ; son signe ne classe pas une cause.
Les comparaisons portent sur les côtés opposés, leur référence propre et les niveaux d’un même suivi.

| Comparaison enregistrée | Ordre de soustraction |
|---|---|
| `differences_plus_minus` | Côté positif moins côté négatif |
| `differences_from_baseline` | Chaque côté moins sa référence propre |
| `differences_previous_level` | Niveau courant moins précédent, même côté et même suivi |

Au premier niveau, aucune comparaison précédente n’existe ; l’absence garde sa raison et ne devient pas zéro.
Les différences ne deviennent ni un score de saut, ni un seuil ou une classification de changement de branche.
Une comparaison peut orienter une hypothèse ; elle ne démontre pas une cause physique ou numérique.

Le lecteur reprend les composantes `O`, `E`, le quotient directionnel `D` et les rapports conditionnels [décrits dans S29](ASYMETRIE-NATIVE-T1.md).
`O` est la demi-différence des variations opposées ; `E` est leur demi-somme.
`D` divise `O` par la longueur du déplacement ; ce n’est pas un gradient mesuré.
Aucune pente, covariance ou meilleure direction n’est ajustée.
Une covariance décrit des variations liées entre paramètres ; aucune covariance nouvelle n’est calculée.
Les champs absents et divisions impossibles gardent leur raison, sans zéro inventé ou remplacement d’une donnée.

Pour les positions répétées, les valeurs enregistrées sont comparées exactement dans leur propre problème.
Une différence entre occurrences reste un constat, pas un motif de rejet.
Les seuils, références, sources, erreurs et anciens refus restent inchangés.

## 4. Analyser les rapports fictifs déjà conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur n’exécute aucun ancien module, paquet numérique ou modèle.
Il n’inspecte aucun FITS ou chemin d’image et ne calcule aucun ajustement ou gradient nouveau.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) et l’[analyse S29](ASYMETRIE-NATIVE-T1.md) doivent déjà exister.
Conserver leurs JSON, protocoles, reçus, chemins relatifs et empreintes ; déplacer un seul rapport ne suffit pas.
La filiation relie les résultats à toutes leurs sources conservées.
Ces produits viennent des versions `0.17.0-alpha.31` et `0.17.0-alpha.33`.
Ils sont relus sans exécuter une ancienne commande à version figée.
Si un atelier manque, suivre son guide dans une copie distincte de sa version, avec son environnement propre.
Ne pas relancer le lecteur S28 bloqué ou convertir un ancien journal.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau lecteur et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison et les produits partiels, sans retouche ou nouvelle tentative pour obtenir une réussite.

1. Fixer les quatre entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$sortie = Join-Path $baseAtelier 'local/suivre-directions-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Synthèse, protocole, reçu, analyse S29 et tous les JSON cités restent accessibles sans modifier les anciens résultats.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Suivre les paramètres enregistrés avec le nouveau lecteur.

```powershell
& .\.venv\Scripts\python.exe examples/trace_recorded_directions.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `tracks.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans chercher une autre sélection.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'tracks.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-recorded-direction-traces-1` ; les compteurs distinguent suivis, niveaux, paires et zéros.
Une sortie complète ne qualifie ni l’instrument, la photométrie ou l’identité d’un objet.

4. Lire le rapport bilingue et ses inconnues.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les paramètres, différences signées, diagnostics et répétitions restent décrits sans nouveau score, cause ou décision.
Le schéma du guide reste conceptuel ; aucun média réel nouveau n’est publié.

## 5. Dépanner sans choisir un résultat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Deux identifiants sont colinéaires | Garder les deux suivis ; ne pas les fusionner |
| Un champ est absent | Garder sa raison ; ne pas remplacer par zéro |
| Une empreinte diffère | Conserver le refus ; ne pas substituer une autre preuve |
| Deux occurrences répétées diffèrent | Conserver les valeurs et le constat, sans rejet ou classement causal |
| Une différence semble grande | Garder tous les côtés ; ne pas fixer un seuil après lecture |
| Un coefficient semble lumineux | Garder le paramètre du modèle ; ne pas annoncer une magnitude calibrée |

**Petite vérification.** Un identifiant nominal n’est ni une direction unitaire ni une trajectoire céleste.
Une différence conservée n’est pas un score ou une cause démontrée.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du 29 décembre 2026

**Suivis fictifs complets.** La copie propre passe `69` tests.
Les contrôles de tests concernant l’inspection des chemins sont renforcés avant le gel.
Les sources `fe944f7ff401dd64a6133292c3120df7933ed700` sont publiées avant les analyses sélectionnées et restent gelées pendant celles-ci.
L’analyse fictive termine avec le code `0` ; deux revues internes fictives sont terminées sans blocage signalé.
Ces revues ne constituent pas une validation scientifique externe.

| Résultat observé sur les JSON fictifs | Nombre |
|---|---:|
| Suivis nominaux conservés | `48` |
| Niveaux par suivi | `4` |
| Paires comparées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Clés distinctes rôle/groupe/déplacement | `292` |
| Occurrences conservées, zéros compris | `400` |
| Occurrences répétées | `108` |
| Différences entre champs fictifs répétés comparés | `0` |
| Empreintes liées contrôlées et inchangées | `145` |

Ces résultats décrivent les champs effectivement comparés sur ce jeu fictif, pas une identité générale pour toutes les données.
Les identifiants colinéaires restent distincts ; aucune occurrence répétée ne devient une observation indépendante.
Les formes, coefficients, contraintes et diagnostics sont relus depuis les rapports, sans nouveau modèle ou ajustement.
Les différences signées restent descriptives, sans score de saut, changement de branche classé ou cause démontrée.
Les coefficients ne deviennent pas une photométrie calibrée ; aucun gradient ou covariance nouvelle n’est calculé.
Les zéros restent bruts et séparés ; aucun seuil, meilleur déplacement ou nouvelle admission n’est choisi.
Les sources, erreurs, résultats et anciens refus S27/S28/S29 restent conservés.

**Statut réel public : suivis des JSON terminés.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Aucune précision instrumentale, trajectoire céleste ou identité d’objet n’est qualifiée par ce statut.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.
