# Auditer les preuves des conditions d’incertitude

[English version](en/AUDITER-INCERTITUDES-T1.md).

**But.** Relier les conditions déclarées à leurs preuves JSON conservées, sans recalculer une incertitude ou certifier une covariance.
Ce guide accompagne `0.17.0-alpha.35`, équivalent de paquet `0.17.0a35`.
Le [plan S31](../ROADMAP.md#t1-s2d-31--auditer-les-preuves-des-conditions-dincertitude) fixe le contrat avant code.
**État : audits JSON fictif et réel terminés.** Les nouveaux détails réels restent privés ; aucune covariance n’est certifiée.

Ce parcours vise une personne débutante dès 10 ans avec accompagnement.
Ce but diffère du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

## 1. Distinguer une déclaration d’une preuve

Une incertitude décrit une marge de doute associée à une mesure ; cet audit n’en produit aucune nouvelle.
Une covariance est un tableau de variations liées entre paramètres ; sa présence ne suffit pas à établir sa validité.
Un modèle représente la lumière par un calcul ; ses paramètres et diagnostics sont déjà conservés dans les rapports.
S31 lit ces JSON, sans ouvrir une image ou relancer le modèle.

Une déclaration historique, comme `met`, `not_met`, `unknown` ou `success=true`, décrit ce qu’un ancien rapport a enregistré.
Elle reste séparée des preuves effectivement disponibles aujourd’hui.
Chaque valeur citée doit garder son fichier JSON, son empreinte SHA-256 et un pointeur de champ.
Une empreinte identifie les octets du fichier ; le pointeur indique où retrouver la valeur dans ce document.
La raison explique le constat ; la portée indique ce qu’il permet réellement d’affirmer.
Une valeur brute cite un champ JSON ; une valeur dérivée cite aussi sa formule et les sources utilisées.
Une distance calculée ou une comparaison numérique n’est donc pas présentée comme un ancien champ brut.

![Schéma conceptuel : source et pointeur, états de preuve, bornes converties explicitement, diagnostics conservés et covariance non certifiée](images/auditer-incertitudes-t1.svg)

**Lire sans image.** Une valeur reste liée à son fichier, son empreinte et son champ.
Les états gardent une raison et une portée, avec les déclarations historiques séparées.
Les distances aux bornes sont décrites dans leurs coordonnées ; les diagnostics d’arrêt sont lus, sans gradient nouveau.
Les matrices anciennes restent conservées, sans inversion ou réestimation.
Le dessin représente un contrat de preuve, pas une certification ou une capture d’application.

## 2. Lire les états sans certifier une covariance

| État de preuve | Lecture accompagnée |
|---|---|
| `documented` — documenté | Une valeur ou un constat peut être relié à sa source, avec sa portée |
| `not_established` — non établi | La condition n’est pas établie par les preuves disponibles |
| `unknown` — inconnu | Une information, un critère ou une justification nécessaire manque |

Lire chaque état avec sa valeur, sa raison et ses sources ; son nom seul ne suffit pas.
Une valeur peut être documentée sans que sa validité scientifique soit établie.
Un constat défavorable peut aussi être documenté ; cela ne transforme pas sa condition en réussite.
Le drapeau historique `met` ne devient pas une preuve nouvelle de stationnarité ou de précision.
La stationnarité signifie ici une pente locale du coût nulle ; aucun gradient n’est recalculé pour la vérifier.
Un gradient décrit les variations locales selon les directions.
Le champ `covariance_validated` reste faux ; aucun état de cet audit ne certifie une covariance.
Ces états ne déclarent une covariance ni mathématiquement valide ni mathématiquement invalide.

Les champs absents gardent leur raison ; ils ne sont pas remplacés par zéro ou une hypothèse favorable.
Si un critère de conditionnement ou sa justification manque, ne pas inventer un seuil pour conclure.
Le conditionnement décrit la sensibilité d’un calcul à de petites variations.
Une matrice est un tableau de nombres ; recopier un ancien tableau ne le vérifie pas à nouveau.
Le rang et le nombre de paramètres restent ceux du rapport ; leur égalité n’est pas une nouvelle estimation de rang.
Le rang décrit combien de directions indépendantes un calcul de matrice distingue.
Les matrices, échelles et déclarations anciennes sont conservées, sans décomposition, inversion ou nouvelle covariance.

## 3. Lire les distances aux bornes dans les bonnes coordonnées

Une borne est une limite imposée au calcul ; aucune nouvelle borne n’est choisie ici.
Les bornes et tolérances viennent de `adapter_records[0].original_options`.
Les paramètres originaux et finaux restent conservés, avec leurs masques natifs.
Les masques originaux à `5` paramètres restent bruts ; ils ne sont pas remappés sur les `3` paramètres auxiliaires à centre fixe.
Un masque actif indique ce que le calcul a déclaré sur une limite ; il ne remplace pas une distance.
Un indicateur sans borne active ne démontre pas que le paramètre est loin des bornes.

Pour une coordonnée `t`, une borne basse `L` et une borne haute `U`, les distances signées sont `t-L` et `U-t`.
Le signe situe la valeur par rapport à la limite ; aucun seuil de proximité n’est ajouté.
Une distance numérique et la validité d’une interprétation intérieure régulière restent des questions distinctes.
Cette interprétation demande ses propres justifications ; l’audit ne la certifie pas.

| Coordonnée conservée | Conversion explicitée | Limite de lecture |
|---|---|---|
| Largeur en coordonnée logarithmique | `sigma=exp(log_sigma)` | Les bornes logarithmiques sont aussi converties avec `exp` |
| Paramètre de forme `rho` | Coordonnée propre conservée | Aucune conversion exponentielle de `rho` |

Une largeur décrit la forme du profil de lumière ; `rho` décrit une liaison entre ses axes.
`log` désigne ici le logarithme naturel ; `exp` est son opération inverse.
Convertir les bornes des largeurs rend explicite le passage de la coordonnée d’optimisation à la largeur du modèle.
Les coordonnées natives restent présentes ; les distances converties ne remplacent pas les anciennes valeurs.
Les largeurs originales et finales viennent des formes enregistrées ; seules leurs bornes utilisent ici la conversion exponentielle.
Pour des bornes logarithmiques `L` et `U`, les distances converties sont `sigma-exp(L)` et `exp(U)-sigma`.
Les largeurs restent en pixels du modèle ; `rho` reste sans unité.
Ces largeurs ne deviennent pas une taille astronomique ou une précision calibrée.
Les distances sont données pour les paramètres originaux et finaux, sans nouveau test d’admission.

## 4. Lire les arrêts sans recalculer un gradient

L’optimalité est un indicateur local conservé du calcul précédent ; `gtol` est sa tolérance d’arrêt enregistrée.
L’audit compare ces deux valeurs stockées, sans produire un gradient nouveau.
Cette comparaison du réajustement à centre fixe concerne les paramètres auxiliaires, qui décrivent ici la forme et le fond.
Elle ne prouve ni le gradient du centre, ni la stationnarité de l’ajustement initial.
Ne pas attribuer aux références initiales une tolérance ou une optimalité prise dans un réajustement ultérieur.
Un arrêt `ftol` concerne le changement du coût, pas une preuve indépendante de pente nulle.
Le coût résume les écarts pondérés entre données et modèle ; les poids conservés donnent leur importance aux écarts.
`success=true` garde sa portée historique ; il ne qualifie pas une incertitude instrumentale.
Si la tolérance ou l’indicateur manque, garder cette absence avec sa raison.

La couverture attendue conserve `400` cellules, dont `384` cellules signées et `16` zéros séparés.
Elle reste liée aux `4` références et aux `48` suivis de `4` niveaux, sans choisir un cas favorable.
Les zéros restent bruts ; aucun coût n’est corrigé, soustrait ou recentré.
Leur ordre suit S30 ; pour comparer avec S27, utiliser les identifiants et valeurs, pas seulement les positions dans la liste.
Une table logicielle complète ne démontre ni cause, minimum global, précision instrumentale ou nouvelle admission.

## 5. Auditer les rapports fictifs déjà conservés

Le [guide d’installation](../INSTALL.md) décrit l’environnement du projet.
La recette consignée utilise Python `3.13.6` et sa bibliothèque standard, les outils fournis avec Python.
Le minimum Python `3.12` ne remplace pas cette recette précise ; aucune autre version n’est présumée compatible.
Le nouveau lecteur n’exécute aucun ancien module, paquet numérique ou modèle.
Il n’inspecte aucun FITS ou chemin d’image ; aucun pixel, ajustement, gradient ou matrice n’est recalculé.

Le [parcours S27](ESSAI-SEESTAR-PETITS-PAS-T1.md), l’[analyse S29](ASYMETRIE-NATIVE-T1.md) et les [suivis S30](SUIVRE-DIRECTIONS-T1.md) fictifs doivent déjà exister.
Conserver leurs JSON, protocoles, reçus, chemins relatifs et empreintes ; déplacer un seul rapport ne suffit pas.
La filiation relie chaque résultat à toutes ses sources conservées.
Ces produits viennent des versions `0.17.0-alpha.31`, `0.17.0-alpha.33` et `0.17.0-alpha.34`.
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

1. Fixer les cinq entrées fictives conservées et leurs empreintes.

```powershell
$ErrorActionPreference = 'Stop'
$baseAtelier = (Get-Location).Path
$env:GAR_BENCHMARK_BASE = $baseAtelier
$resumeS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/summary/summary.json'
$protocoleS24 = Join-Path $baseAtelier 'local/petits-deplacements-t1/protocol.json'
$autorisationS27 = Join-Path $baseAtelier 'local/essai-seestar-petits-pas-t1/authorization.json'
$asymetrieS29 = Join-Path $baseAtelier 'local/asymetrie-native-t1/analysis.json'
$suivisS30 = Join-Path $baseAtelier 'local/suivre-directions-t1/tracks.json'
$sortie = Join-Path $baseAtelier 'local/auditer-incertitudes-t1'
$empreinteResume = (Get-FileHash $resumeS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteProtocole = (Get-FileHash $protocoleS24 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAutorisation = (Get-FileHash $autorisationS27 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteAsymetrie = (Get-FileHash $asymetrieS29 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteSuivis = (Get-FileHash $suivisS30 -Algorithm SHA256).Hash.ToLowerInvariant()
```

**À vérifier.** Synthèse, protocole, reçu, asymétrie, suivis et tous les JSON cités restent accessibles sans modifier les anciens résultats.

2. Auditer les preuves conservées avec le nouveau lecteur.

```powershell
& .\.venv\Scripts\python.exe examples/audit_uncertainty_evidence.py analyze $resumeS27 --expected-summary-sha $empreinteResume --protocol $protocoleS24 --expected-protocol-sha $empreinteProtocole --authorization $autorisationS27 --expected-authorization-sha $empreinteAutorisation --asymmetry $asymetrieS29 --expected-asymmetry-sha $empreinteAsymetrie --tracks $suivisS30 --expected-tracks-sha $empreinteSuivis --output $sortie
$LASTEXITCODE
```

**À vérifier.** Le dossier neuf contient `audit.json` et `report.md` bilingue si l’analyse termine.
Le code `0` décrit une sortie complète vérifiée ; le code `2` signale une analyse incomplète ou un refus.
Un refus peut précéder la création du dossier ; conserver son message sans chercher une autre sélection.

3. Lire les compteurs du rapport JSON.

```powershell
Get-Content (Join-Path $sortie 'audit.json') -Raw | ConvertFrom-Json | Select-Object schema, complete, exit_code, counts | ConvertTo-Json -Depth 6
```

**À vérifier.** Le schéma est `gar-uncertainty-evidence-audit-1` ; aucune covariance n’est validée par ce schéma.
Les quatre références, toutes les cellules et tous les suivis restent présents, sans sélectionner un extrême favorable.

4. Lire le rapport bilingue et les raisons des états.

```powershell
Get-Content (Join-Path $sortie 'report.md')
```

**À vérifier.** Chaque constat conserve ses sources et sa portée ; déclarations historiques et preuves restent distinctes.
Le schéma du guide reste conceptuel ; aucun média réel nouveau n’est publié.

## 6. Dépanner sans inventer une preuve

| Symptôme | Action et résultat à vérifier |
|---|---|
| Une source ou son empreinte diffère | Garder le refus ; ne pas substituer une autre preuve |
| Un critère manque | Garder l’inconnue ou la condition non établie avec sa raison |
| Le drapeau historique indique `met` | Lire séparément les preuves et leur portée |
| Aucune borne n’est déclarée active | Lire aussi les distances ; ne pas conclure une marge suffisante |
| Un arrêt indique `success` ou `ftol` | Conserver le constat ; ne pas annoncer une pente nulle |
| Une ancienne matrice existe | Garder sa provenance ; ne pas la déclarer certifiée |

**Petite vérification.** Une valeur documentée n’est pas automatiquement une condition scientifique établie.
Une borne inactive et une distance à la borne ne sont pas la même information.
Les nouveaux rapports et détails réels restent privés ; seul leur statut général peut être publié après autorisation.
Le [journal public](../JOURNAL-CANDIDATS.md) garde ses trois associations plausibles de satellites connus, non confirmées et inchangées.
Cet audit ne crée aucun candidat et ne lance aucune fouille ou nouvelle expérience d’image.
La commande reste expérimentale hors `gar` ; le manuel DITA conserve sa portée.

## 7. Bilan fictif du 29 décembre 2026

**Audit fictif complet.** La copie propre passe `90` tests.
La passe préliminaire comptait `88` réussites et une erreur de jeu de test.
Ce jeu est corrigé et un contrôle des très petites valeurs est ajouté avant le gel.
Les sources `89e0eb358f632c9d188a165bed804f18c41b9ac4` sont publiées avant les audits sélectionnés et restent gelées pendant ceux-ci.
L’audit fictif termine avec le code `0` ; deux revues internes fictives sont terminées sans blocage signalé.
Ces revues ne constituent pas une validation scientifique externe.

| Résultat observé sur les JSON fictifs | Nombre |
|---|---:|
| Références auditées | `4` |
| Cellules auditées, zéros compris | `400` |
| Entrées d’index des suivis conservés | `48` |
| Zéros gardés séparément | `16` |
| Empreintes liées contrôlées et inchangées | `147` |

Les valeurs brutes sont reliées aux champs cités ; les valeurs dérivées gardent leurs formules, sources et portées.
Les zéros sont conservés avec leurs identifiants et valeurs ; leur ordre suit S30.
Les déclarations historiques restent séparées des preuves ; le champ `covariance_validated` reste faux.
Un audit complet n’établit pas la stationnarité, une covariance correcte ou une précision instrumentale.
Les matrices, échelles et rangs historiques restent conservés sans nouvelle décomposition, inversion ou estimation.
Aucun nouveau modèle, ajustement, gradient ou seuil de proximité n’est produit.
Les anciens résultats, sources, erreurs, références et décisions restent inchangés.

**Statut réel public : audit des JSON terminé.** Aucun autre détail réel n’est publié dans ce guide.
Les nouveaux rapports, valeurs et médias réels restent privés ; ils ne sont pas ouverts pour rédiger cette page.
Les trois associations plausibles du journal restent non confirmées ; aucun nouveau candidat ou nouvelle découverte n’est annoncé.
