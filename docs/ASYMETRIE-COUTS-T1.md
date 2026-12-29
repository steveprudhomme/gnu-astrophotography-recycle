# Examiner les deux côtés des coûts conservés

[English version](en/ASYMETRIE-COUTS-T1.md).

**But.** Comparer des coûts déjà enregistrés pour des déplacements opposés, sans ouvrir une image ou relancer un ajustement.
Ce guide accompagne `0.17.0-alpha.32`, équivalent de paquet `0.17.0a32`.
Le [plan S28](../ROADMAP.md#t1-s2d-28--examiner-lasymétrie-des-coûts-enregistrés) fixe les calculs avant l’analyse sélectionnée.
**État : analyse fictive bloquée avant les formules ; essai réel non lancé.** Aucun coût opposé nouveau n’est analysé.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre ce qui est comparé

Un modèle représente la lumière par un calcul ; son coût résume les écarts pondérés avec les données.
Les poids conservés donnent leur importance aux écarts.
Un décalage déplace le centre imposé du modèle ; ses autres paramètres ont déjà été ajustés dans S27.
S28 lit seulement ces résultats enregistrés, sans nouveau modèle ou ajustement.

`h=(dx,dy)` désigne un déplacement ; `-h=(-dx,-dy)` est son déplacement exactement opposé.
`dx` est horizontal ; `dy` est vertical ; un pixel est une case de l’image.
Les deux côtés doivent appartenir au même niveau, rôle et groupe, avec leur propre référence initiale `Qref`.
Un rôle distingue référence et témoin ; un groupe distingue leurs références conservées.
Les variations brutes sont `ΔQ(+h)=Q(+h)-Qref` et `ΔQ(-h)=Q(-h)-Qref`.
Le symbole `Δ` indique un changement ; ces valeurs viennent des rapports, sans correction nouvelle.
On ne soustrait jamais les coûts absolus de références différentes.

![Schéma conceptuel : demi-différence impaire, demi-somme paire, zéros séparés et quotients conditionnels, sans coût mesuré inventé](images/asymetrie-couts-t1.svg)

**Lire sans image.** Les deux variations opposées partagent leur propre référence.
Leur demi-différence donne `O`, qui change de signe quand on échange les côtés.
Leur demi-somme donne `E`, inchangée par cet échange.
Les zéros restent séparés, sans soustraction ou recentrage ; une division impossible reste inconnue.
Le schéma explique des formules, pas une image observée ou des valeurs de coût mesurées.

## 2. Lire les composantes impaire et paire

Les mots « impaire » et « paire » décrivent ici un changement de signe, pas des nombres d’objets.

| Nom | Formule | Lecture simple |
|---|---|---|
| Composante impaire | `O=(ΔQ(+h)-ΔQ(-h))/2` | Moitié de la différence entre les côtés |
| Composante paire | `E=(ΔQ(+h)+ΔQ(-h))/2` | Moitié de la somme des côtés |
| Longueur du déplacement | `r=sqrt(dx²+dy²)` | Distance au centre imposé, en pixels |
| Quotient directionnel | `D=O/r` | Composante impaire divisée par la longueur |
| Rapport d’asymétrie | `abs(O)/abs(E)`, si `E` est non nul | Taille impaire comparée à la taille paire |

`sqrt` signifie racine carrée ; `abs` indique une valeur absolue, une taille sans son signe.
Le quotient `D` n’est pas un gradient mesuré ; aucune pente n’est ajustée à plusieurs points.
Un gradient décrit les variations locales selon les directions ; ce quotient fini ne fournit pas cette qualification.
Une composante impaire peut motiver une hypothèse ; elle ne démontre pas une cause physique ou numérique.

La composante paire est comparée à la prévision Gauss–Newton conservée seulement si cette prévision est disponible et symétrique.
Cette prévision est une approximation mathématique du changement de coût, pas une nouvelle mesure indépendante.
Le rapport `E/GN` reste conditionnel ; un prérequis absent ou dénominateur nul garde sa raison d’inconnue.
Un rapport inconnu n’est jamais remplacé par zéro.
Aucun seuil d’asymétrie, domaine de localité ou meilleur déplacement n’est choisi après les résultats.

## 3. Garder les zéros et les répétitions séparés

Le côté appelé positif est fixé par `dx>0`, ou par `dx=0` et `dy>0`.
Ce choix range les paires ; il ne choisit pas une meilleure direction physique.
Les douze paires d’un problème couvrent ses vingt-quatre cellules non nulles.

| Objet conservé dans le contrat | Nombre |
|---|---:|
| Cellules source | `400` |
| Paires opposées | `192` |
| Cellules non nulles couvertes | `384` |
| Zéros gardés séparément | `16` |
| Paires par problème | `12` |
| Problèmes niveau/rôle/groupe | `16` |

Les coûts des zéros restent présents ; ils ne sont ni soustraits ni utilisés pour recentrer les variations.
Les positions répétées entre niveaux gardent leur filiation ; elles ne deviennent pas des observations indépendantes.
La filiation relie chaque résultat à ses sources, chemins et empreintes conservés.
La tolérance relative `1e-10` vérifie seulement la cohérence numérique des preuves.
Elle ne devient pas un seuil d’admission scientifique ou une précision instrumentale.
Sources, références, coûts, paramètres, statuts et anciens refus restent inchangés.

## 4. Analyser les rapports fictifs conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau pilote ne charge aucun ancien module ou paquet numérique.
Il n’ouvre aucun FITS, pixel ou modèle et ne calcule aucun gradient ou covariance.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est produite.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) doit déjà être conservé avec tous ses JSON cités.
Ces produits proviennent de `0.17.0-alpha.31` ; ils sont relus sans exécuter une ancienne commande à version figée.
Si l’atelier manque, suivre ce guide dans une copie distincte de cette version, avec son environnement propre.
Déplacer seulement la synthèse ne conserve pas sa filiation complète.
Le protocole et son reçu restent inchangés ; aucun nouveau mandat d’image n’est créé.
Le chemin d’image peut rester une métadonnée, sans que l’image soit ouverte.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau pilote et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, garder la raison et les produits partiels, sans retouche ou nouvelle analyse pour obtenir une réussite.

1. Fixer les trois entrées fictives et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-couts-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** La synthèse, le protocole, le reçu et tous les JSON cités restent accessibles dans la base conservée.
Une empreinte SHA-256 est un identifiant calculé depuis les octets du fichier.

2. Analyser les coûts opposés depuis les JSON vérifiés.

Avec cette version, la commande reproduit un refus de métadonnées avant les formules et la création du rapport.
Après ce refus, conserver le message ; ne pas relancer l’analyse ou modifier la source.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `analysis.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une analyse complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut survenir avant la création du dossier ; conserver son message.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-cost-asymmetry-analysis-1` ; les compteurs distinguent les cellules, paires et zéros.
Un code de réussite ne qualifie ni l’instrument, un minimum global ou l’identité d’un objet.

4. Lire le rapport bilingue.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les composantes, quotients, inconnues et zéros séparés restent décrits sans nouvelle mesure ou correction de coût.
Aucun nouveau SVG scientifique n’est produit ; le schéma de ce guide reste conceptuel.

## 5. Dépanner sans réinterpréter un refus

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une paire manque ou apparaît deux fois | Conserver le refus ; ne pas chercher un autre voisin |
| Une empreinte diffère | Conserver le refus ; ne pas substituer une autre preuve |
| Un type numérique de métadonnée est refusé | Garder l’arrêt ; ne pas convertir le journal ou retirer la garde |
| Une valeur est non finie | Garder le refus et sa raison, sans inventer zéro |
| `E` est nul | Garder le rapport d’asymétrie inconnu |
| La prévision manque ou n’est pas symétrique | Garder la raison ; ne pas calculer un rapport forcé |
| Une composante impaire semble importante | Garder les deux côtés ; ne pas déduire une cause ou meilleure direction |

**Petite vérification.** La composante paire reste inchangée quand les côtés sont échangés ; la composante impaire change de signe.
Un zéro conservé n’est pas une correction ; un quotient directionnel n’est pas un gradient mesuré.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan bloqué du 29 décembre 2026

**Analyse fictive bloquée.** Le parcours sélectionné s’arrête avec le code `2` avant tout calcul de paire, de `O` ou de `E`.
Le fichier `analysis.json` n’est pas créé ; aucun rapport d’analyse réussi n’est disponible.
Les `192` paires et `16` zéros du contrat restent attendus, sans analyse effectuée dans ce lot.
L’essai réel n’est pas lancé.

**Tests et limite de couverture.** La copie propre passe `26` tests.
Le prototype comportait `24` cas ; deux contrôles supplémentaires ont renforcé la petite prévision Gauss–Newton et la validation relative stricte.
Ces ajouts précèdent le gel ; ils ne couvrent pas le type numérique qui bloque le journal natif.
Les sources `40c199616792996d5b5dcd52b688cf6f0e99307b` sont publiées avant l’essai sélectionné.
Elles restent conservées avec l’erreur, sans correction après sélection ou nouvelle tentative.

**Cause observée sur les métadonnées fictives.** Les journaux natifs S27 contiennent des flottants, comme `0.0`, dans `linear_active_bounds`.
Un flottant est ici un type numérique différent de l’entier `0`, même lorsque leurs valeurs sont égales.
Le nouveau validateur exige des entiers ; les jeux de tests utilisaient seulement quatre zéros entiers.
Ils n’exerçaient donc pas la représentation native qui provoque ce refus.
Ce blocage de format ne fournit aucun résultat sur l’asymétrie des coûts ou le comportement physique du Seestar.

Aucun FITS, modèle, paquet numérique, nouvel ajustement ou quotient n’est utilisé dans cet essai interrompu.
Les archives, seuils, références, coûts et sources historiques restent inchangés.
Le code d’échec préserve la frontière ; il ne constitue pas une analyse partielle réussie.
Il ne faut ni convertir les anciens journaux, ni contourner la garde pour relancer la sélection.

**Suite à planifier.** Un nouveau fichier distinct pourra traiter ce contrat de métadonnées dans une étape future.
Cette correction exige son propre plan avant code, des tests du type natif et une nouvelle sélection explicitement autorisée.
Elle n’est pas réalisée ici ; aucune régression, nouvelle pente, covariance, direction ou candidature n’est produite.
Les trois associations plausibles du journal restent non confirmées ; aucun détail réel nouveau n’est publié.
