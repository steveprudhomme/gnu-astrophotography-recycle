# Tracer des arrêts sans changer le calcul de nuisance

[English version](en/TRACER-ARRETS-NUISANCES-T1.md).

**Suite distincte.** L’[audit des dérivées](AUDITER-DERIVEES-NUISANCES-T1.md) compare les variations autour des points reçus.
Il conserve les résultats de cette trace et ne lance pas de nouvelle optimisation non linéaire.

**But.** Récupérer les informations d’arrêt absentes de S16, après reproduction complète des résultats conservés.
Ce parcours accompagne `0.17.0-alpha.21`, équivalent de paquet `0.17.0a21`.
Le [plan S2D-17](../ROADMAP.md#t1-s2d-17--tracer-vingt-arrêts-du-solveur-sans-changer-le-calcul) fixe vingt rejeux et leur ordre.
**État des exécutions : complet sur les vingt cas fictifs retenus.** La section 6 distingue les résultats du contrat prévu.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le dessin avant les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Disposer du plan S16, de ses cinq phases scellées et de son assemblage complet conservés.
Le [guide S16](PROFILER-INFORMATION-CENTRE-T1.md) décrit ces produits ; leur reconstruction reste un parcours séparé.
Les chemins de la section 4 désignent les sorties fictives déjà conservées, sans exploration du disque.
Ce lot ne génère aucune image et ne lit aucune donnée réelle, FITS, vérité, archive USB ou catalogue.
Les sources, seuils, masques, guides, poids, nuisances initiales et `400` résultats S16 restent conservés.
L’outil séparé `examples/trace_stellar_nuisance_stops.py` n’ajoute aucune commande `gar`.

## 1. Comprendre un message de réussite

Un solveur est une méthode numérique qui recherche des paramètres.
Son message de réussite indique une condition d’arrêt satisfaite, pas la preuve qu’aucune amélioration n’est possible.
Imagine une recherche arrêtée par une règle prévue : terminer selon cette règle ne démontre pas le meilleur résultat partout.
La cause d’un arrêt doit être décrite par les informations réellement conservées.

S16 contient dix-neuf cellules dont objectif et forme physique n’ont pas changé malgré une convergence déclarée.
Le vecteur interne TRF exact et les détails d’arrêt historiques manquent.
Cette forme physique conservée ne prouve donc pas une identité des bits du vecteur interne ancien.
Les bits sont les `0` et `1` utilisés pour représenter les nombres dans l’ordinateur.
Un témoin à gain est ajouté : le premier cas dans l’ordre S16, sans choisir le meilleur gain.
Cette sélection connue reste exploratoire, sans aveugle ou mesure de performance générale.

| Charge prévue | Nombre |
|---|---:|
| Cellules connues sans changement | `19` |
| Témoin à gain, premier dans l’ordre S16 | `1` |
| Rejeux de nuisance / résultats complets à reproduire | `20 / 20` |
| Images fictives existantes utilisées | `3` |
| Nouveau centre libre / évaluation supplémentaire de modèle | `0 / 0` |

Les trois images sont `c0-r0`, `c0-noiseless` et `c7-noiseless`.
Les vingt identifiants et leur ordre sont fixés dans le plan publié.
Aucune image, position, nuisance initiale ou optimisation alternative n’est ajoutée.

![Schéma conceptuel fictif : vingt rejeux identiques, vingt portes complètes avant tout diagnostic d’arrêt](images/arrets-nuisances-t1.svg)

**Lire sans image.** Une sélection connue contient dix-neuf cellules et un témoin à gain, sur trois images fictives conservées.
Un relais transmet le même appel au solveur et garde son objet de résultat.
Les vingt résultats complets doivent reproduire S16 avant lecture des diagnostics d’arrêt.
Une seule porte échouée bloque leur publication ; les résultats et raisons restent conservés.
Après vingt correspondances, les détails d’arrêt sont transcrits, sans appel supplémentaire du modèle.
Le dessin ne montre ni image, résultat mesuré ou capture d’application.

## 2. Observer le même calcul

Le relais remplace seulement `least_squares` dans une copie de l’espace de noms moteur utilisé par S16.
Cet espace de noms réunit les fonctions et paramètres accessibles au calcul.
Il transmet exactement l’appel à la fonction originale et garde une référence vers l’objet retourné.
Aucun global du parent n’est modifié.
Le relais n’ajoute aucun appel résiduel, Jacobien, gradient, solveur, callback ou évaluation de modèle.
Un callback est une fonction appelée pendant le calcul ; aucun nouveau callback n’est installé ici.

S16 garde sa réévaluation finale habituelle et ses compteurs.
Ne pas supprimer une évaluation existante pour compenser une nouvelle lecture de diagnostic.
Les trois tableaux fictifs et leurs proxys sont reconstruits selon les mêmes sources et paramètres épinglés.
Aucun zéro réoptimisé, meilleur résultat ou autre départ ne remplace l’initialisation historique.

Les références des résultats du solveur sont conservées sans lire leurs champs diagnostiques avant la porte globale.
Cette séparation distingue reproduction du calcul et interprétation des nouvelles informations.

## 3. Reproduire les vingt résultats avant les diagnostics

La préparation vérifie le plan S16, la phase des zéros, les quatre profils scellés et l’assemblage des `400` cellules.
Les résultats de référence viennent des JSON de phase originaux, jamais des lignes enrichies du comparateur.
Chaque cas conserve son résultat complet, sa baseline, ses paramètres et son descripteur avant accès aux pixels.
La baseline est le résultat de référence fixé avant le rejeu.

Structures, types, compteurs entiers, statuts, raisons et absences doivent être identiques.
Les flottants finis suivent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`, égalité incluse.
Aucune projection de champs, moyenne ou sélection ne simplifie cette porte.
Un désaccord interrompt le lot et garde sa raison, les résultats déjà produits et les cas non traités.
Ne pas extraire des diagnostics partiels ni régler le calcul pour passer la porte.

Après vingt équivalences seulement, le reçu transcrit les champs déjà retournés par le solveur.
Un champ requis absent ou non fini rend le produit incomplet, sans substitution par zéro.
Les relations de coût, dimensions et compteurs sont vérifiées sans nouvelle évaluation du modèle.

| Champs conservés après la porte | Sens et limite |
|---|---|
| `status`, `message`, `success` | Critère numérique d’arrêt et convergence déclarée, sans garantie globale |
| `optimality` | Mesure numérique liée au gradient, utilisée dans un critère d’arrêt |
| `x`, `grad`, `active_mask` | Trois coordonnées de nuisance, leur gradient et leurs bornes actives |
| `jac` | Jacobien des résidus selon ces trois coordonnées |
| `fun`, `cost` | Résidus et coût déjà retournés par le solveur |
| `nfev`, `njev` | Compteurs d’évaluations conservés, sans nouveau calcul |

Le gradient décrit la variation locale de l’objectif selon les paramètres.
Le Jacobien décrit celle des résidus ; ces champs concernent trois nuisances non linéaires après projection de quatre coefficients.
Ils ne fournissent aucune covariance du centre, ni une nouvelle covariance du modèle complet à neuf paramètres.
`optimality` ne fournit ni intervalle de confiance ni garantie de minimum global.

## 4. Préparer, tracer, puis résumer

**Conditions supplémentaires.** Publier et sceller le code, les tests et l’environnement avant les vingt rejeux retenus.
Pour reproduire cet outil, utiliser une copie propre du gel `204269c375b51078e69e48e234381bbb52c1efba`, version `0.17.0-alpha.21`.
Utiliser PowerShell à la racine, avec l’interpréteur `.venv` et les dépendances numériques fixées pour S16.
Ces versions sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0` et Photutils `3.1.1`.
Garder les empreintes des sources, bibliothèques et interpréteur, avec la configuration numérique.
Choisir des sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; conserver les anciennes sorties.
Les variables de fil demandent un fil de calcul, sans garantir son application.

Chaque phase est séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio.
Garder plus de `1` Gio de mémoire disponible et plus de `3` Gio libres sur C:.
Vérifier la fin de chaque phase avant la suivante ; les commandes ne remplacent pas cette surveillance extérieure.

1. Préparer la sélection depuis les JSON S16 conservés.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$planS16 = 'local/profil-centre/plan/plan.json'
$comparaisonS16 = 'local/profil-centre/comparison/comparison.json'
$empreinteS16 = (Get-FileHash $planS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteComparaison = (Get-FileHash $comparaisonS16 -Algorithm SHA256).Hash.ToLowerInvariant()
$profils = @(0..3 | ForEach-Object { "local/profil-centre/profile-$_" })
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py prepare $planS16 --expected-plan-sha $empreinteS16 --zero local/profil-centre/zero --profiles $profils --comparison $comparaisonS16 --expected-comparison-sha $empreinteComparaison --output local/arrets-nuisances/plan
$LASTEXITCODE
```

**À vérifier.** Une préparation complète rend `0` et écrit `plan.json`, depuis les seuls JSON et leurs sceaux.
Elle fixe les vingt cas, sans lire pixels ou vérité et sans suivre un chemin arbitraire.
Une empreinte SHA-256 identifie les octets du fichier ; elle ne lui donne pas une qualité scientifique.

2. Calculer l’empreinte du seul plan de trace préparé.

```powershell
$empreintePlan = (Get-FileHash .\local\arrets-nuisances\plan\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreintePlan
```

**À vérifier.** L’empreinte contient `64` caractères hexadécimaux liés aux octets du plan.

3. Rejouer les vingt cas sans changer leur calcul.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py trace local/arrets-nuisances/plan/plan.json --expected-plan-sha $empreintePlan --output local/arrets-nuisances/trace
$LASTEXITCODE
```

**À vérifier.** Une trace complète rend `0` et écrit `trace.json` avec son journal `progress.jsonl`.
Les diagnostics ne sont libérés qu’après les vingt reproductions complètes.
Un code `2` signale incident, porte échouée ou produit incomplet ; conserver messages et produits partiels.

4. Calculer l’empreinte du seul reçu final à résumer.

```powershell
$empreinteTrace = (Get-FileHash .\local\arrets-nuisances\trace\trace.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinteTrace
```

**À vérifier.** Un reçu incomplet ne devient pas une trace interprétable parce que son empreinte est calculable.

5. Résumer la trace sans moteur numérique ou pixels.

```powershell
.\.venv\Scripts\python.exe examples/trace_stellar_nuisance_stops.py summarize local/arrets-nuisances/trace/trace.json --expected-trace-sha $empreinteTrace --output local/arrets-nuisances/summary
$LASTEXITCODE
```

**À vérifier.** Une synthèse complète rend `0` et crée `summary.json`, `report.md` bilingue et `stops.svg` décrit.
Cette phase utilise la bibliothèque standard ; elle ne lit ni pixels ni vérité et ne produit aucune covariance.

6. Lire les comptes et les portes du reçu final.

```powershell
$synthese = Get-Content .\local\arrets-nuisances\summary\summary.json -Raw | ConvertFrom-Json
$synthese | Select-Object schema, complete, products_valid, exit_code, equivalence_gate_passed, diagnostics_released, diagnostics_complete, sources_unchanged, inputs_unchanged, native_modules_imported_by_summarize, truth_opened, truth_hashed | ConvertTo-Json
$synthese | Select-Object best_cell_selected, historical_decisions_changed, new_covariance_computed, physical_cause_inferred, real_images_authorized, global_minimum_verified, old_receipts_requalified | ConvertTo-Json
$synthese.counts | ConvertTo-Json -Depth 12
Get-Content .\local\arrets-nuisances\summary\report.md
```

**À vérifier.** Le schéma attendu est `gar-stellar-nuisance-stop-summary-1`.
Les schémas du plan et de la trace sont `gar-stellar-nuisance-stop-plan-1` et `gar-stellar-nuisance-stop-trace-1`.
Un produit complet conserve vingt cas, correspondances et diagnostics, sans centre libre ou évaluation supplémentaire du modèle.
Un champ absent reste absent, jamais zéro.

## 5. Conserver les limites et les incidents

Une réussite du solveur ne démontre pas l’absence d’une amélioration possible.
Une relation entre un arrêt et les cas connus reste descriptive, sans probabilité de cause ou validation réelle.
La trace ne sélectionne aucun meilleur point et ne réadmet aucun résultat.
Elle ne crée aucun nouveau centre, intervalle, diagnostic de covariance ou réglage alternatif.
Une reproduction des sorties conservées ne reconstitue pas les bits d’un ancien vecteur TRF non enregistré.

| Incident | Action utile |
|---|---|
| Empreinte, filiation, phase ou résultat conservé différent | Arrêter la préparation ; garder la différence, sans substitution. |
| Une reproduction complète échoue | Arrêter ; conserver raisons, cas produits et cas non traités, sans extraire les diagnostics. |
| Champ d’arrêt requis absent ou non fini | Garder l’état incomplet ; ne pas inventer une valeur. |
| Refus avant création de dossier | Conserver `stderr` et le code d’échec. |
| Incident après création de dossier | Garder le journal, `failure.json` éventuel et les produits partiels. |

Aucun réglage n’est autorisé après le début des rejeux.
H2 réel, réadmission, horloge, identité, mouvement et grande fouille restent hors de ce lot.

**Petite vérification.** Les vingt portes précèdent la lecture des vingt diagnostics.
Un appel d’observation ne doit pas ajouter une évaluation au modèle.
Un message de réussite n’est pas une preuve de minimum global.

## 6. Bilan du 17 décembre 2026

Le gel `204269c375b51078e69e48e234381bbb52c1efba` a précédé les rejeux ; aucun code scientifique n’a changé après ce gel.
L’outil conserve le SHA-256 `5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae`.
Une première passe comptait `53` tests réussis et un échec sur la grille d’un exemple de test.
Cette grille a été corrigée, puis le contrôle ciblé repris ; les `54` tests réussissent dans la copie propre.
La préparation, la trace et la synthèse sont complètes et rendent toutes `0`, dans cet ordre.

| Objet constaté dans les reçus | Nombre |
|---|---:|
| Images fictives conservées | `3` |
| Rejeux de nuisance / reproductions complètes | `20 / 20` |
| Diagnostics libérés après la porte globale | `20` |
| Ajustements libres du centre | `0` |
| Évaluations supplémentaires de modèle / résidu / Jacobien / gradient | `0 / 0 / 0 / 0` |

La revue interne a confirmé les vingt dictionnaires complets et les diagnostics, sans réévaluation du modèle.
Aucune borne active n’est relevée dans ces cas.
Les évaluations habituelles nécessaires aux vingt rejeux restent comptées ; le relais n’en ajoute aucune.
Les références des résultats n’ont été lues pour leurs diagnostics qu’après les vingt correspondances complètes.

| Groupe de cas conservé | Nombre | `status` du solveur | Arrêt indiqué | `nfev / njev` |
|---|---:|---:|---|---|
| Cas connus sans changement | `19` | `3` | `xtol`, critère de petit pas | `11–14 / 1` |
| Premier témoin à gain | `1` | `2` | `ftol`, critère de variation du coût | `5 / 5` |

Ces statuts internes du solveur sont distincts du code de retour des commandes, ici `0`.
Les compteurs du solveur ne remplacent pas le compteur S16 des appels résiduels.
`success=true` décrit un critère d’arrêt satisfait, sans garantir un petit gradient ou un minimum.
Les valeurs rapportées d’`optimality` dépassent `gtol=1e-8` pour les vingt cas.
Ce nombre n’est ni une erreur de centre ni une précision en pixels.
Les messages expliquent un arrêt numérique ; aucune cause physique ou qualification réelle n’en découle.

`complete`, `products_valid`, `equivalence_gate_passed`, `diagnostics_released` et `diagnostics_complete` valent `true` au dernier contrôle d’intégrité.
`sources_unchanged` et `inputs_unchanged` valent aussi `true`.
`truth_opened`, `truth_hashed` et `native_modules_imported_by_summarize` valent `false`.
`best_cell_selected`, `historical_decisions_changed`, `new_covariance_computed`, `physical_cause_inferred`, `real_images_authorized`, `global_minimum_verified` et `old_receipts_requalified` valent `false`.
La trace décrit trois nuisances après projection de quatre coefficients ; aucune covariance de centre ou nouvelle admission n’est produite.
La sélection connue reste exploratoire ; elle ne donne ni probabilité, performance générale ou validation de H2 réel.
Le nouveau vecteur `x` est conservé dans ce rejeu.
Le vecteur TRF exact de S16 n’avait pas été enregistré ; ses bits restent inconnus.
Aucune nouvelle position n’est adoptée ; la cause de ces arrêts reste inconnue.
Un futur contrôle des dérivées et de l’échelle numérique reste à préparer dans un plan distinct.

Les lectures des seuls reçus JSON et du rapport synthétique autorisés ont été vérifiées, sans commande scientifique supplémentaire.
Les `85` chapitres précédents sont conservés octet par octet ; les six blocs PowerShell restent identiques dans les quatre textes.
Les dix cibles locales des guides et leurs ancres ont été vérifiées.
Le schéma conceptuel public reste distinct de la synthèse calculée ; ses rendus large et étroit ont été inspectés.
Les preuves restent dans `local/s2d17-control/docs/`.
Cette revue n’est ni un audit global d’accessibilité, un essai clavier du lecteur GitHub ou un essai débutant.
