# Lire les indicateurs natifs sans changer les coûts

[English version](en/ASYMETRIE-NATIVE-T1.md).

**But.** Accepter les représentations numériques natives prévues, puis examiner les coûts conservés sans convertir les anciens journaux.
Ce guide accompagne `0.17.0-alpha.33`, équivalent de paquet `0.17.0a33`.
Le [plan S29](../ROADMAP.md#t1-s2d-29--compatibilité-des-indicateurs-numériques-natifs) fixe ce contrat distinct avant code.
**État : analyses JSON fictive et réelle terminées.** Les nouveaux détails réels restent privés ; aucune qualification instrumentale n’est déduite.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Comprendre le changement de représentation

Le [bilan S28](ASYMETRIE-COUTS-T1.md) reste bloqué et conservé, avec son lecteur, ses tests, son erreur et son arrêt.
Son validateur exigeait des entiers là où les journaux natifs fictifs contenaient aussi des flottants.
Un entier comme `0` et un flottant comme `0.0` ont la même valeur, avec des types numériques différents.
Le nouveau lecteur `inspect_cost_asymmetry_v2.py` accepte les deux représentations prévues, sans réécrire ces journaux.
Il ne relance pas l’ancien lecteur bloqué et ne modifie aucune garde historique.

Un indicateur de borne est une valeur conservée décrivant l’état des limites du calcul précédent.
Le nouveau contrat concerne seulement sa représentation numérique, pas les bornes physiques ou les résultats.
Il garde les longueurs historiques des listes d’indicateurs.
Il n’autorise aucune valeur proche, conversion, arrondi ou correction d’un ancien relevé.

![Schéma conceptuel : entiers et flottants exacts admis, autres types refusés, journaux préservés et formules inchangées](images/asymetrie-native-t1.svg)

**Lire sans image.** Les entiers et flottants finis exactement égaux aux valeurs prévues sont acceptés.
Zéro entier et zéro flottant ont la même valeur, sans imposer de conversion.
Les booléens, textes, valeurs non finies ou seulement proches sont refusés.
Aucun indicateur ou journal n’est converti, arrondi ou réécrit ; les formules et les zéros séparés restent conservés.
Le dessin représente le contrat, pas des résultats calculés ou une capture d’application.

## 2. Lire le domaine numérique exact

Un domaine est l’ensemble des entrées admises par une fonction.
Une valeur finie n’est ni une infinité ni une valeur indéfinie.
Un booléen représente vrai ou faux ; il reste distinct d’un indicateur numérique.

| Représentation de l’indicateur | Décision du nouveau contrat |
|---|---|
| Entiers `-1`, `0`, `1` | Admis exactement |
| Flottants `-1.0`, `0.0`, `1.0` | Admis exactement, sans conversion |
| Booléens `true` ou `false` | Refusés dans les listes d’indicateurs |
| Textes comme `"0"` | Refusés |
| Valeurs non finies comme `NaN` ou une infinité | Refusées |
| Valeur seulement proche d’une valeur admise | Refusée, sans arrondi |

Ce tableau ne change pas les booléens légitimes du reçu d’autorisation ; il concerne les indicateurs de bornes seulement.
Une égalité de valeur ne suffit pas pour admettre un texte ou un booléen.
Les trois valeurs autorisées restent identiques ; aucune tolérance n’élargit leur domaine.
La correction appartient au nouveau lecteur, pas aux fichiers historiques.

## 3. Garder les mêmes paires et les mêmes formules

Un coût résume les écarts pondérés entre modèle et données ; les poids conservés donnent leur importance aux écarts.
Un décalage déplace le centre imposé au modèle ; ses autres paramètres sont déjà ajustés dans S27.
`h=(dx,dy)` est un déplacement ; `-h` est son opposé exact.
`dx` est horizontal ; `dy` est vertical ; un pixel est une case de l’image.
Les deux côtés partagent le même niveau, rôle, groupe et leur propre référence `Qref`.
Le rôle distingue référence et témoin ; le groupe distingue leurs références conservées.
Les variations brutes restent `ΔQ(+h)=Q(+h)-Qref` et `ΔQ(-h)=Q(-h)-Qref`.
Les coûts absolus de références différentes ne sont jamais soustraits.

| Composante | Formule conservée | Sens simple |
|---|---|---|
| Impaire | `O=(ΔQ(+h)-ΔQ(-h))/2` | Demi-différence, change de signe quand les côtés sont échangés |
| Paire | `E=(ΔQ(+h)+ΔQ(-h))/2` | Demi-somme, inchangée quand les côtés sont échangés |
| Quotient directionnel | `D=O/r`, avec `r=sqrt(dx²+dy²)` | Composante impaire divisée par la longueur du déplacement |

`sqrt` signifie racine carrée ; « impaire » et « paire » décrivent un changement de signe, pas un nombre d’objets.
Le quotient directionnel n’est pas un gradient mesuré ; aucune pente n’est ajustée.
Un gradient décrit les variations locales selon les directions ; ce quotient fini ne fournit pas cette qualification.
Les rapports `abs(O)/abs(E)` et `E/GN` restent conditionnels ; `abs` indique une taille sans son signe.
`GN` désigne la prévision Gauss–Newton conservée, une approximation mathématique et non une nouvelle mesure indépendante.
Une division impossible ou un prérequis manquant reste inconnu avec sa raison, jamais remplacé par zéro.

Les `192` paires attendues couvrent les `384` cellules non nulles ; les `16` zéros restent séparés.
Ces objets proviennent des `400` cellules S27 ; aucun nouvel ajustement n’est demandé.
Les zéros ne sont ni soustraits ni utilisés pour recentrer les variations.
Les répétitions gardent leur filiation et ne deviennent pas des observations indépendantes.
La filiation relie les résultats à leurs sources, chemins et empreintes conservés.
La cohérence numérique relative `1e-10` ne devient pas une admission scientifique ou une précision instrumentale.
L’identité AST des formules et de l’association des paires est vérifiée séparément.
Une AST est une structure représentant les instructions du programme.
Aucun seuil, meilleur déplacement, covariance, domaine de localité ou cause physique n’est choisi ou démontré.

## 4. Analyser les mêmes JSON fictifs avec le nouveau lecteur

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur ne charge aucun ancien module, paquet numérique ou modèle.
Il n’ouvre aucun FITS ou pixel et ne calcule aucun nouveau gradient, ajustement ou covariance.
Une covariance décrit les variations liées entre paramètres ; aucune nouvelle covariance n’est produite.

Le [parcours fictif S27](ESSAI-SEESTAR-PETITS-PAS-T1.md) doit déjà exister avec tous ses JSON cités.
Ces produits viennent de `0.17.0-alpha.31` ; ils sont relus sans exécuter une ancienne commande à version figée.
Si l’atelier manque, le produire dans une copie distincte de cette version, selon son guide et avec son environnement propre.
Conserver synthèse, protocole, reçu, chemins relatifs et empreintes ; déplacer seulement la synthèse ne suffit pas.
Ne pas convertir les journaux pour satisfaire l’ancien lecteur S28.
Le chemin d’image peut rester une métadonnée ; il n’est pas inspecté ou ouvert par ce lecteur.

La base contient l’atelier conservé ; par défaut, c’est la racine du dépôt courant sur C:.
`GAR_BENCHMARK_BASE` désigne cette base ; entrées, références et sorties restent sous `local/`.
Pour une autre copie conservée sur C:, remplacer la première ligne définissant `$baseAtelier` par son chemin absolu.
Le nouveau lecteur et son environnement restent ceux de la version actuelle.
Choisir une sortie neuve, distincte de S28, sans USB, D:, catalogue, lien symbolique ou point de réanalyse.
Ces liens redirigent vers d’autres emplacements.

Faire surveiller le vrai processus avant de commencer avec un accompagnateur ; les commandes ne mesurent pas seules ses ressources.
Garder `600` secondes maximum, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
Garder plus de `3` Gio libres sur C: ; Gio est une unité de taille.
Au premier incident, conserver la raison et les produits partiels, sans retouche ou nouvelle tentative pour obtenir une réussite.

1. Fixer les trois entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$sortie = Join-Path $baseAtelier 'local/asymetrie-native-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Les mêmes JSON S27 et leur filiation complète restent accessibles ; aucun ancien résultat n’est modifié.
Une empreinte SHA-256 est un identifiant calculé depuis les octets d’un fichier.

2. Analyser les coûts opposés avec le lecteur distinct.

```powershell
& .\.venv\Scripts\python.exe examples/inspect_cost_asymmetry_v2.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `analysis.json` et `report.md` bilingue si l’analyse termine.
Le code `0` indique une analyse complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans lancer l’ancien lecteur.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'analysis.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-cost-asymmetry-v2-analysis-1` ; les compteurs distinguent cellules, paires et zéros.
Une réussite du lecteur ne qualifie pas l’instrument, un minimum global ou l’identité d’un objet.

4. Lire le rapport bilingue et ses inconnues.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Les formules, quotients conditionnels, zéros séparés et raisons d’inconnue sont conservés sans réécriture des entrées.
Le schéma de ce guide reste conceptuel ; aucun nouveau média réel n’est publié.

## 5. Dépanner sans élargir le contrat

| Symptôme | Action et résultat à vérifier |
|---|---|
| Un indicateur est seulement proche d’une valeur admise | Garder le refus ; ne pas arrondir |
| Un texte ou booléen apparaît dans un masque | Garder le refus ; ne pas convertir |
| La taille d’une liste est différente | Conserver l’erreur ; ne pas reconstruire le masque |
| Une paire manque ou une empreinte diffère | Garder le refus ; ne pas substituer une autre preuve |
| Un quotient reste inconnu | Conserver sa raison ; ne pas inventer zéro |
| Une composante impaire semble importante | Garder les deux côtés ; ne pas déduire une cause ou meilleure direction |

**Petite vérification.** Accepter `0` et `0.0` ne demande pas de transformer l’un dans l’autre.
Le lecteur S28 et son échec restent conservés ; seul le nouveau lecteur applique ce contrat distinct.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cette analyse ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 6. Bilan du 29 décembre 2026

**Analyse fictive complète.** La copie propre passe `52` tests.
La couverture comprenait d’abord `51` cas ; un contrôle des catégories mixtes porte le total à `52` avant le gel.
Les représentations natives sont acceptées sans conversion, arrondi ou réécriture des journaux.
Deux revues internes fictives sont terminées sans blocage signalé ; ce n’est pas une validation scientifique externe.
Les sources `ac7b97e6cec098557c0dd3684264ef439e39029e` sont publiées avant les analyses sélectionnées et restent gelées pendant celles-ci.

| Résultat observé sur les JSON fictifs | Nombre ou état |
|---|---:|
| Code de sortie de l’analyse | `0` |
| Paires opposées analysées | `192` |
| Zéros gardés séparément | `16` |
| Nouveaux ajustements | `0` |
| Nouveaux décodages de pixels | `0` |
| Empreintes liées contrôlées et inchangées | `143` |

L’identité AST confirme les mêmes formules et la même association des paires que S28.
Les variations restent brutes, avec leur propre référence ; les zéros ne sont ni soustraits ni recentrés.
Les quotients restent conditionnels et les raisons d’inconnue sont conservées.
Cette réussite concerne la lecture du contrat natif et l’arithmétique prévue, sans nouveau modèle ou gradient mesuré.
Elle ne démontre ni cause physique, minimum global, covariance correcte ou précision instrumentale.
L’ancien lecteur S28, son erreur et son arrêt restent conservés, sans nouvelle tentative historique.

**Statut réel public : analyse des JSON terminée.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Les anciennes décisions, références et seuils restent inchangés ; aucune mesure n’est réadmise ou qualifiée par ce statut.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.
