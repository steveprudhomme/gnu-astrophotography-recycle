# Clore le diagnostic, puis essayer la comète locale

[English version](en/CLORE-DIAGNOSTIC-ESSAYER-COMETE.md).

**But.** Terminer l’examen des deux mesures refusées, puis essayer une recherche automatique sur huit copies locales déjà choisies.
Ce parcours livre une fiche de clôture et un résultat visible, avec les refus éventuels.
Il accompagne `0.17.0-alpha.40`, équivalent de paquet `0.17.0a40`.
Le [plan S36](../ROADMAP.md#t1-s2d-36--clore-les-deux-refus-puis-essayer-la-comète-locale) précède le code.
**État : diagnostic comptable clos ; essai réel achevé avec recherches de points et formes diffuses indisponibles.** Les vues brutes sont conservées.

Le tutoriel vise les débutants dès 10 ans avec accompagnement.
Ce but ne constitue pas un niveau scolaire vérifié ou un essai enfant.
Les [règles de rédaction FR/EN](REDACTION-ACCESSIBLE.md) guident les deux versions, sans annonce de conformité globale.

## 1. Comprendre les deux volets

Imagine un calcul noté dans un carnet, puis huit photos à examiner.
Vérifier l’addition dans le carnet ne démontre pas que la photo représente bien l’objet attendu.
Nous terminons d’abord cette vérification, puis nous la séparons de l’essai sur les images.

| Volet | Résultat attendu | Limite |
|---|---|---|
| A — Clôture | Fiche des quatre cas conservés : deux refus et deux témoins admis | Cohérence arithmétique, sans validation de l’incertitude |
| B — Essai local | Propositions automatiques, comparaison après recherche, planche et GIF ou refus expliqué | Essai exploratoire, sans découverte ou identification confirmée |

Une **pose** est une image prise pendant une exposition.
Une **époque** désigne ici l’une des huit poses choisies.
Un **pixel natif** est une case de l’image d’origine, avant agrandissement ou recalage d’affichage.
Une **empreinte SHA-256** identifie les octets d’un fichier pour contrôler son intégrité.
Un **recalage** place les étoiles de plusieurs images dans un même repère.

![Schéma entièrement fictif : clôture de quatre cas, huit copies, recherche sans région fournie et résultat visible avec ses limites](images/diagnostic-comete-t1.svg)

**Lire sans image.** Le premier bloc termine la vérification arithmétique des quatre cas.
Le second conserve huit copies locales identifiées par empreinte.
Le troisième recherche des points, formes diffuses et traînées sans recevoir la région attendue.
Le quatrième compare les propositions sauvegardées avec cette région.
Le dernier garde les vues et leur statut strict, faible ou refusé.
Le dessin décrit la méthode ; il ne représente ni capture d’écran, photo réelle ou résultat obtenu.

## 2. Préparer l’atelier

Suivre le [guide d’installation](../INSTALL.md) et ouvrir PowerShell à la racine de cette copie du projet.
Les commandes ci-dessous fabriquent uniquement des données fictives dans des dossiers neufs sous `local/`.
`GAR_BENCHMARK_BASE` fixe la base à la copie courante du projet.
Ce dossier conserve les essais et leurs preuves hors de GitHub.
Les scripts restent expérimentaux ; ils ne sont pas des sous-commandes de `gar`.

Garder les anciens essais, moteurs, seuils et paramètres intacts.
Le parcours réel utilise seulement les huit copies T1 déjà désignées, sans USB, autre FITS ou requête astronomique.
Ces poses diffèrent des huit poses de l’[ancien contrôle positif](CONTROLE-POSITIF-REEL.md).
Sa référence Horizons n’est pas substituée à ces nouvelles époques ; ses refus de configuration et de vitesse restent conservés.
Le profil PRF précédemment refusé n’est pas réadmis par ce parcours.

Faire surveiller les ressources du vrai processus avant le lancement, puis pendant son exécution.
Le budget reste `600` secondes, un pic inférieur à `4` Gio et plus de `1` Gio de RAM libre.
La RAM est la mémoire de travail de l’ordinateur ; un Gio vaut `1024` Mio.
Le disque C: garde plus de `3` Gio libres, avec une provision de `512` Mio pour les sorties.
`float64` désigne ici un format numérique occupant huit octets par valeur.
L’estimation des huit plans `float64` au total reste au plus `256` Mio avant pixels.
Les liens qui redirigent vers un autre emplacement sont refusés ; aucune archive source n’est parcourue.
Une ressource insuffisante ou inconnue reste un refus, sans abaisser la réserve.
Si le processus est interrompu, conserver les produits partiels et signaler tout reçu final manquant.

## 3. Volet A — terminer la vérification du carnet

La **covariance** est un tableau décrivant des variations liées entre paramètres.
Le bloc du centre est sa petite partie consacrée aux deux coordonnées du centre.
Cette étape relit le tableau déjà enregistré ; elle ne calcule aucune nouvelle covariance.
Elle vérifie dimensions, valeurs finies, correspondance des blocs et symétrie conservée.
Les dimensions indiquent le nombre de lignes et de colonnes.
Une valeur finie représente un nombre ordinaire, sans valeur infinie ou indéfinie.
Un tableau symétrique porte les mêmes nombres de part et d’autre de sa diagonale.

Un scalaire est ici un seul nombre, l’erreur du centre enregistrée.
Le triangle inférieur contient la diagonale et les cases situées dessous.
La formule du scalaire d’erreur suit ce triangle inférieur, comme la routine historique.
Il ne corrige pas silencieusement un tableau incohérent.
La comparaison comptable garde les tolérances relative `1e-10` et absolue `1e-12`.
Ces tolérances vérifient la concordance des nombres ; elles ne changent aucun seuil scientifique.
La règle historique sourcée reste `error > .5` et chaque décision originale reste conservée.

Aucun nouveau profil, ajustement, Jacobien, gradient, inversion ou diagnostic d’arrêt n’est calculé.
Un Jacobien décrit ici les variations du modèle selon ses paramètres ; nous ne le reconstruisons pas.
Les options d’exécution non enregistrées restent non retrouvées.
Une règle statique décrit le code ; elle ne prouve pas les options réellement utilisées.

1. Fabriquer le carnet fictif de clôture.

```powershell
$ErrorActionPreference = 'Stop'
$env:GAR_BENCHMARK_BASE = (Get-Location).Path
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --make-demo local/demo-cloture-t1
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et `local/demo-cloture-t1/plan.json` existe.
Les cas sont inventés ; ils ne contiennent aucune nouvelle mesure réelle.

2. Vérifier la cohérence des cas fictifs.

```powershell
$planCloture = 'local/demo-cloture-t1/plan.json'
$shaCloture = (Get-FileHash $planCloture -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/close_stellar_diagnosis.py --plan $planCloture --expected-plan-sha $shaCloture --output local/demo-cloture-t1-resultat
$LASTEXITCODE
```

**Résultat attendu.** La nouvelle sortie contient `closure.json` et le rapport bilingue `report.md`.
Le schéma est `gar-stellar-diagnosis-closure-1`.
Le code `0` indique une livraison complète ; il peut conserver des refus scientifiques.
Le code `2` signale une erreur, une sortie incomplète ou un problème d’intégrité.

## 4. Volet B — chercher avant de comparer

Le moteur reçoit seulement les pixels, les identifiants et les secondes déclarées entre les poses.
Il ne reçoit ni nom de cible, région attendue, éphéméride ou en-tête de cible.
Une **éphéméride** est une table de positions prévues pour des dates choisies.
Les propositions sont sauvegardées avant la comparaison à la région déjà connue.
Les données ayant déjà été vues, cet essai reste exploratoire ; il ne constitue pas une validation aveugle.

Le moteur existant recherche des points mobiles, des formes diffuses et des traînées.
Une traînée peut aussi provenir d’un avion, d’un autre satellite ou d’un artefact.
L’addition décalée des images, appelée *shift-and-stack*, reste désactivée.
Les paramètres sont fixés avant l’essai ; aucun seuil ou profil n’est adapté au résultat.

Le mode exploratoire conserve les critères stricts et sa branche faible déjà existante.
Un recalage faible ne devient pas un contrôle strict réussi ou une précision absolue démontrée.
Les anciens refus stricts de T1-S1 restent inchangés.
Un profil indisponible ne devient jamais une recherche terminée avec zéro proposition.

3. Fabriquer les huit images fictives.

```powershell
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --make-demo local/demo-comete-t1
$LASTEXITCODE
```

**Résultat attendu.** Le code vaut `0` et `local/demo-comete-t1/plan.json` existe.
La fabrique crée huit FITS fictifs de `512×512` pixels, avec `48` étoiles et une forme diffuse inventée.
`truth.json` conserve les réponses séparément ; le moteur ne lit pas ce fichier.
Aucune image personnelle ou référence externe n’est utilisée dans cette fabrication.

4. Exécuter l’essai fictif avec son plan identifié.

```powershell
$planComete = 'local/demo-comete-t1/plan.json'
$shaComete = (Get-FileHash $planComete -Algorithm SHA256).Hash.ToLowerInvariant()
& .\.venv\Scripts\python.exe examples/run_local_comet_trial.py --plan $planComete --expected-plan-sha $shaComete --output local/demo-comete-t1-resultat
$LASTEXITCODE
```

**Résultat attendu.** La sortie contient `trial.json`, `blind-result.json`, `region-comparison.json` et `report.md`.
Le schéma du rapport principal est `gar-local-comet-trial-1`.
`blind-result.json` conserve les propositions avant comparaison ; son nom ne rend pas le jeu déjà vu aveugle.
Le code `0` indique une livraison complète, même avec des refus scientifiques ; le code `2` signale une erreur ou sortie incomplète.

### Comprendre la comparaison après recherche

La région historique de la première pose garde un rayon de `160` pixels natifs.
L’exercice fictif utilise son propre rayon de `40` pixels, sans remplacer cette région historique.
Le plan réel exige `post_search_region_source`, lien et empreinte du document historique qui décrit sa région.
Cette preuve doit correspondre à la première copie sélectionnée ; elle ne fournit aucune cible au moteur.
L’exercice fictif peut omettre cette preuve réelle.
La région sert seulement à comparer les propositions après leur sauvegarde ; elle n’est pas donnée au détecteur.
Si un trajet comprend cette pose, la comparaison utilise son centre natif.
Sinon, une position calculée au temps initial est une extrapolation : une prévision hors des mesures disponibles.
Cette prévision ne devient pas une position effectivement mesurée dans la première pose.

Une région compatible peut contenir plusieurs propositions, un artefact ou une confusion.
La compatibilité ne confirme aucune identité, récupération naturelle qualifiée ou nouvelle découverte.
Une seule région ne fournit pas huit vérités de position indépendantes.
Les heures restent déclarées ; aucune vitesse angulaire, qualification UTC ou astrométrie absolue n’est déduite.

## 5. Lire les deux fiches et le résultat visible

5. Lire la fiche de clôture.

```powershell
Get-Content local/demo-cloture-t1-resultat/report.md
```

**À vérifier.** Distinguer « établi », « cohérent », « non retrouvé » et « non démontré ».
Un calcul cohérent ne prouve ni covariance valide, optimum atteint ou cause physique des refus.
Un optimum est ici un point où le modèle ne trouve plus d’amélioration locale selon ses conditions.

6. Lire le bilan de l’essai.

```powershell
Get-Content local/demo-comete-t1-resultat/report.md
```

**À vérifier.** Garder les profils indisponibles, propositions hors région, ambiguïtés et plafonds atteints.
Aucun candidat intéressant n’est garanti.

7. Ouvrir `raw-montage.png` dans la nouvelle sortie fictive.

**À vérifier.** Les huit époques brutes restent représentées, même si leur recalage est refusé.
Le GIF `raw.gif` présente les mêmes vues avec une cadence artificielle de `700` millisecondes.
La planche fixe reste disponible sans animation.

![Planche de huit images entièrement fictives : étoiles inventées et forme diffuse décalée entre les époques](images/comete-fictive-s36.png)

**Exemple entièrement fictif.** Les huit panneaux proviennent de la fabrique S36, sans photo Seestar ou étoile identifiée dans le ciel.
Le PNG est une copie exacte de `raw-montage.png`, sans retouche.
**Lire sans image.** Quatre rangées de deux vues montrent les époques `0` à `7`, dans l’ordre de lecture.
La forme diffuse plus large se décale légèrement vers la droite et le bas ; les points fins restent fixes dans cette fabrication.
Ce changement est inventé ; sa visibilité ne mesure pas les performances sur vos photos.

Les fichiers `aligned-montage.png` et `aligned.gif` existent seulement si tous les modèles permettent cet affichage.
Leur statut strict ou faible reste visible ; un modèle refusé n’est pas remplacé par un alignement forcé.
Chaque pose utilise ses percentiles `5` et `99.5` pour l’affichage.
Un percentile est une limite calculée selon le rang des valeurs triées.
Ce contraste varie par pose pour la lisibilité ; il ne mesure pas une variation physique de luminosité.
Les rendus ne changent pas les pixels fournis au moteur.

| Symptôme | Action et résultat à vérifier |
|---|---|
| Copie modifiée ou empreinte différente | Garder le refus ; ne pas remplacer l’empreinte attendue |
| Tableau incohérent | Conserver l’erreur ; ne pas réparer les valeurs |
| Recalage faible | Lire sa limite ; ne pas l’étiqueter strict |
| Recalage refusé | Garder les vues brutes et la raison |
| Profil indisponible | Conserver cet état ; ne pas annoncer zéro détection |
| Plusieurs propositions dans la région | Garder l’ambiguïté ; ne pas choisir une identité favorable |
| Ressource insuffisante | Garder la trace et tout reçu final manquant |

Les nouveaux rapports et médias réels restent privés dans `local/` ; les illustrations publiques sont fictives.
Le [journal](../JOURNAL-CANDIDATS.md) conserve ses trois associations plausibles non confirmées de satellites connus et sa trace faible non identifiée.
Un essai de comète ne transforme pas ces anciennes hypothèses en découvertes.
Le [bilan S35](LECTURE-MEMOIRE-T1.md) conserve ses preuves ; ce chapitre ne répète pas sa récupération documentaire.

## 6. Bilan du 30 décembre 2026

**Vérifications logicielles terminées.** La copie propre passe `55` tests ; les deux parcours fictifs terminent avec le code `0`.
Les sources publiées au commit `ccb0b3a` restent figées pendant les essais.
Les revues internes séparées passent ; elles ne constituent pas une validation scientifique indépendante.

### Résultats fictifs vérifiés

| Vérification | Résultat conservé |
|---|---|
| Clôture | `4` cas cohérents : `2` refus et `2` admissions d’origine conservés |
| Propositions de recherche | `50` propositions sauvegardées avant comparaison |
| Comparaison régionale | `20` propositions compatibles, avec ambiguïté conservée |
| Comparaison aux réponses séparées | Au moins `1` trajet couvre les `8` centres avec un écart maximal de `3` pixels |
| Médias | `4` fichiers : planches brute et recalée, GIF brut et recalé |

Les réponses fictives sont comparées après le gel des propositions ; elles ne sont pas données au moteur.
Les GIF fictifs gardent `8` vues à `700` millisecondes chacune.
Les compatibilités multiples ne sont pas départagées pour annoncer une identité favorable.
Ces résultats décrivent l’exercice inventé ; ils ne prouvent pas les performances sur les photos réelles.
La planche publique ci-dessus est la copie intacte du résultat fictif, sans image personnelle.

### Clôture réelle : diagnostic comptable clos

Les nombres conservés sont cohérents avec leur règle historique ; les décisions et refus originaux restent conservés.
Cette vérification comptable termine le diagnostic prévu, sans nouvel ajustement.
Les options d’exécution non enregistrées restent non retrouvées.
La validité des incertitudes, l’optimum et la cause physique restent non démontrés.
Le rapport de clôture et ses preuves détaillées restent privés.

### Essai réel : achevé, avec recherches indisponibles

L’essai technique est achevé et revu ; le résultat de recherche reste partiel.
Les recherches de points et de formes diffuses sont indisponibles, faute de modèles de recalage admis par leurs contrôles.
Ces profils n’ont donc pas évalué leur aptitude à retrouver la comète sur ce jeu.
Cette indisponibilité ne prouve ni absence d’objet ni échec de récupération après une recherche exécutée.

Les vues brutes sont conservées pour lecture locale ; les vues recalées restent indisponibles.
Aucun mouvement de la comète n’est mesuré ou qualifié par ces vues.
Les contrôles d’intégrité et les gardes passent ; les nouvelles preuves et les nouveaux médias réels restent privés.
Les revues internes séparées confirment la livraison et ses limites, sans identification astronomique confirmée.

Les seuils, paramètres, moteurs et essais historiques restent inchangés.
Aucun réglage ou nouvel essai n’est effectué après le résultat.
Les refus CP28, PRF et des contrôles stricts restent conservés.
Aucune récupération naturelle qualifiée, nouvelle découverte ou réadmission d’une mesure n’est annoncée.
