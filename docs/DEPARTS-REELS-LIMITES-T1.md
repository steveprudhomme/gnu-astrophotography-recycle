# Préparer une comparaison limitée des départs internes

[English version](en/DEPARTS-REELS-LIMITES-T1.md).

**But.** Vérifier d’abord la reproduction d’un cas conservé, puis comparer cinq départs sans choisir de gagnant.
Ce parcours accompagne `0.17.0-alpha.19`, équivalent de paquet `0.17.0a19`.
Le [plan S2D-15](../ROADMAP.md#t1-s2d-15--vérifier-h1-sur-deux-primaires-réels-préchoisis) définit un essai réel exploratoire strictement limité.
Il porte sur deux problèmes primaires déjà désignés par des blocages connus, sans recherche de remplacement.
Cette sélection connue n’est ni une étude en aveugle ni une estimation de performance générale.
Cette page publique propose uniquement un atelier entièrement fictif, avec le même enchaînement de contrôles.
La section 3 décrit la charge du contrat ; la section 6 distingue les résultats publics de l’atelier fictif.

Le parcours vise une personne débutante, dès 10 ans avec accompagnement.
Un adulte peut expliquer le dessin avant de lire les commandes.
Ce but reste distinct du repère du début du secondaire ; aucun niveau scolaire ou essai débutant n’est vérifié.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues, sans annonce de conformité globale.

**Conditions.** Utiliser PowerShell à la racine du projet, avec l’interpréteur `.venv` et l’environnement scellé prévus.
L’outil séparé `examples/probe_real_stellar_starts.py` ne crée aucune commande `gar`.
Les commandes ci-dessous créent et utilisent seulement `demo.fit`, son reçu fictif et son plan fictif.
Elles ne proposent aucun chemin, coordonnée ou résultat d’observation réelle.
Aucun accès USB, catalogue, copie supplémentaire d’observation ou écriture D: n’est nécessaire.

## 1. Reproduire avant de comparer

Le [guide des cinq départs](DEPARTS-NUMERIQUES-T1.md) explique la différence entre guide et départ interne.
Le guide choisit une fenêtre de pixels ; le départ donne une première valeur au calcul.
Le guide, les pixels, le masque natif, les poids, le proxy de bruit, les bornes et le solveur restent fixes.
Les cinq départs sont `(0,0)`, `(-1,0)`, `(1,0)`, `(0,-1)` et `(0,1)` pixels, dans cet ordre.

Avant d’interpréter leurs différences, trois résultats doivent reproduire le même cas :

1. Le clone diagnostique avec départ `(0,0)`.
2. Un appel direct au calcul parent D7.
3. Le cas complet enregistré dans le reçu conservé.

Un clone est une copie contrôlée d’une fonction de calcul.
La méthode H14 change seulement les deux constantes initiales du centre, dans l’arbre syntaxique de `_fit_case`.
Après restauration de ces constantes, tout cet arbre doit correspondre au parent, hors positions du texte.
Les paramètres restent `primary`, rayon `12`, fond plan ; les autres composantes initiales restent identiques.
Les sources et objets partagés ne sont pas modifiés.

L’équivalence porte sur les résultats complets, sans retirer un champ gênant.
Structures, raisons, statuts et comptes entiers doivent être identiques.
Les nombres finis suivent `abs(a-b)/max(1,abs(a),abs(b)) <= 1e-10`.
Un désaccord bloque toute interprétation, avec ses différences et les cas non exécutés conservés.
Une mesure refusée reste refusée, même si elle converge et peut être comparée.

![Schéma entièrement fictif : deux problèmes, contrôle complet zéro-parent-reçu, cinq départs et vingt paires prévues](images/departs-reels-limites-t1.svg)

**Lire sans image.** L’atelier crée un FITS fictif de `96×98` pixels, sans observation réelle.
Deux problèmes fictifs utilisent les groupes natifs `00` et `11`.
La porte compare le clone zéro, le parent direct et le reçu fictif complet.
Chaque problème garde ses cinq départs ; le probe prévoit dix clones, deux contrôles directs et vingt paires.
Un échec de reproduction arrête l’interprétation ; aucun gagnant ou centre moyen n’est choisi.
Les cases montrent un ordre de contrôle, sans résultat mesuré ni capture d’application.

## 2. Garder la lecture et la provenance explicites

FITS est un format d’image scientifique ; le lecteur commence par son descripteur, sans pixels.
Le descripteur précise notamment dimensions et format numérique.
Le lecteur S1 inchangé vérifie les limites, puis conserve le tableau natif complet.
`BSCALE/BZERO` sont les facteurs de conversion des valeurs ; leur application doit avoir lieu une seule fois.
Les dimensions et le descripteur doivent rester identiques après décodage.
Les coordonnées globales restent `x=colonne`, `y=ligne`, sans origine remise à zéro pour la parité.
D7 utilise son extrait autour du même guide, sans changer ce repère global.
Aucun retournement, dématriçage, rééchantillonnage, conversion de couleur ou vue PNG n’intervient dans cette lecture.

Les empreintes du plan, du reçu et du FITS sont vérifiées avant et après.
Une empreinte SHA-256 identifie les octets d’un fichier ; elle ne lui donne pas une qualité scientifique.
Le plan nomme explicitement ses seules entrées ; aucun autre chemin embarqué n’est suivi.
Copie inaccessible, empreinte différente, champ manquant ou cas ambigu : arrêt, sans substitution.

Le profil courant épingle les sources et les modules effectivement chargés, avec leur emplacement effectif `__file__`.
Un module chargé depuis une autre copie n’est pas accepté.
Les sources fonctionnelles historiques doivent correspondre aux empreintes enregistrées.
Pour `gar.__init__`, seul un écart du littéral `__version__` peut être expliqué par comparaison d’empreintes en mémoire.
Aucun fichier normalisé n’est écrit ou exécuté ; aucune source historique n’est corrigée pour passer le contrôle.
Les imports actuels supplémentaires sont épinglés, avec l’absence d’empreinte ancienne explicitée.

Ce profil diagnostique courant ne requalifie aucun ancien reçu S1, D9 ou D10.
Les portes globales D10 ne sont ni appelées, ni contournées, ni remplacées.
Une différence de provenance admise explicitement n’efface pas les limites du reçu ancien.

## 3. Fixer l’atelier public et sa charge

| Élément fictif fixé | Valeur |
|---|---|
| Dimensions du FITS | `96×98` pixels |
| Phase | `(48.2,48.4)` pixels |
| Largeur gaussienne | sigma `2.1 pixels` |
| Coefficient / fond | `200000 / 8000 ADU` |
| Bruit ajouté | Aucun |
| Décalages des groupes `00/01/10/11` | `(-0.1,0.2)`, `(0.2,-0.1)`, `(0.15,0.05)`, `(-0.2,-0.15)` pixels |
| Groupes choisis / guide | `00/11` / `(48,48)` pixels |

ADU est l’unité des valeurs numériques ; la phase décrit ici le centre fictif avant décalages de groupe.
Le générateur `erf` indépendant H14 n’utilise aucune des `72` bases réservées précédentes.
La démo crée un reçu explicite de deux cas, après deux appels directs D7 et un décodage fictif.
Ce reçu n’est pas un faux registre D10 de `800` mesures.

| Charge prévue | Démo fictive | Probe d’un plan limité |
|---|---:|---:|
| Problèmes primaires | `2` | `2` |
| Ajustements par clones | `0` | `10` |
| Appels directs D7 | `2` | `2` |
| Total des ajustements | `2` | `12` |
| Décodages natifs | `1` | `1` |
| Paires comparées | Aucun | `20` |

Les deux appels de la démo ne sont pas inclus dans les douze ajustements du probe.
Le probe conserve dix paires par problème, sans autre sensibilité, masque dilaté, profil ou recalage.
Aucun `R/T`, association, candidat ou grand traitement n’est produit.
Ces charges décrivent le contrat, sans publier de compte réel observé.

## 4. Refaire uniquement l’atelier fictif

**Conditions supplémentaires.** Publier et sceller le code avant l’exécution.
Reproduire cet atelier depuis une copie propre du commit `6c117c0b2daa89686e81372cc9b2dcd6710d0f18`, version canonique `0.17.0-alpha.19`.
Le contrôle de version refuse un mélange entre cette recette figée et les métadonnées d’une application plus récente.
Les versions fixées sont Python `3.13.6`, NumPy `2.4.1`, SciPy `1.18.1`, Astropy `7.2.0`, Photutils `3.1.1` et Pillow `13.0.0`.
Les bibliothèques, l’interpréteur, la configuration numérique et les sources épinglées font partie des preuves.
Choisir deux sorties neuves sous `local/`, sans lien symbolique ou point de réanalyse ; garder les anciennes sorties.

Chaque phase reste séquentielle, avec vrai processus surveillé et limite de `600` secondes.
Garder un pic mémoire inférieur à `4` Gio, plus de `1` Gio disponibles et plus de `3` Gio libres sur C:.
Les commandes ne remplacent pas cette surveillance extérieure.
Les trois variables ci-dessous demandent un fil de calcul ; cette demande ne garantit pas son application.

1. Créer la démo fictive dans une sortie neuve.

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py demo local/departs-limites-demo/fixture
$LASTEXITCODE
```

**À vérifier.** Une démo complète rend `0` et écrit `demo.fit`, `synthetic-receipt.json` et `plan.json`.
Le plan ne désigne que ces entrées fictives.

2. Calculer l’empreinte du seul plan fictif à utiliser.

```powershell
$empreinte = (Get-FileHash .\local\departs-limites-demo\fixture\plan.json -Algorithm SHA256).Hash.ToLowerInvariant()
$empreinte
```

**À vérifier.** L’empreinte contient `64` caractères hexadécimaux liés aux octets du plan.
Ne pas remplacer ce plan par un plan d’observation réelle pour suivre cet exercice public.

3. Comparer les départs du plan fictif.

```powershell
.\.venv\Scripts\python.exe examples/probe_real_stellar_starts.py probe local/departs-limites-demo/fixture/plan.json --expected-plan-sha $empreinte --output local/departs-limites-demo/probe
$LASTEXITCODE
```

**À vérifier.** Un probe complet rend `0` et écrit `probe.json`, `report.md` bilingue, `starts.svg` et `progress.jsonl`.
Le code `0` indique un registre complet, sans qualification scientifique globale.
Un code `2` signale un incident ou un produit incomplet ; garder messages, `failure.json` éventuel et produits partiels.

4. Lire les comptes et les portes de reproduction fictives.

```powershell
$probe = Get-Content .\local\departs-limites-demo\probe\probe.json -Raw | ConvertFrom-Json
$probe | Select-Object schema, complete, products_valid, exit_code, sources_unchanged, inputs_unchanged, historical_decisions_changed, best_start_selected, mean_centre_computed, old_receipts_requalified, D10_gates_invoked, D10_gates_bypassed | ConvertTo-Json
$probe.counts | ConvertTo-Json -Depth 8
$probe.reproduction | ConvertTo-Json -Depth 12
Get-Content .\local\departs-limites-demo\probe\report.md
```

**À vérifier.** Le schéma attendu est `gar-real-stellar-start-probe-1`, y compris pour le probe fictif.
`reproduction.all_zero_direct_historical_match` doit être `true` avant toute interprétation.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` et `D10_gates_bypassed` restent `false`.
Un champ absent reste absent, jamais zéro.

## 5. Limiter la conclusion

Les paires comparent la distance euclidienne des centres avec `1e-3 pixel` et `weighted_rss` avec `1e-6` relatif.
La différence relative est `abs(a-b)/max(1,abs(a),abs(b))` ; l’égalité à une tolérance reste dans l’accord.
Ces marqueurs diagnostiques ne remplacent aucun seuil historique d’admission.
Convergence, bornes, refus, covariance et champs absents restent distincts des différences entre départs.
Tous les cas comparables restent conservés, y compris les cas refusés mais convergés.

Un accord affaiblirait H1 dans le seul domaine testé, sans démontrer H2 ou une cause physique.
Un désaccord peut coexister avec d’autres mécanismes et rester indécidable.
Aucun meilleur départ, centre moyen, réadmission, optimum global, précision instrumentale, identité ou mouvement n’est déduit.
L’essai réel ne dispose d’aucun centre vrai absolu ; aucune distance à une vérité réelle ou probabilité de cause n’est produite.
Les positions, descripteurs, résultats et médias réels restent privés ; leur statut public reste générique.

| Symptôme | Action utile |
|---|---|
| Source, module, copie ou empreinte différente | Arrêter ; garder la différence, sans chercher de remplaçant. |
| Guide ou référence ambiguë | Refuser la sélection ; ne pas ajouter un guide de secours. |
| Descripteur ou dimensions différents après décodage | Garder l’incident et arrêter l’interprétation. |
| Clone zéro, parent et reçu non équivalents | Conserver les résultats, écarts et cas non exécutés ; ne pas interpréter H1. |
| Sortie existante, temps dépassé ou produit incomplet | Conserver les anciens produits et l’incident ; utiliser seulement une nouvelle sortie autorisée. |

Aucun réglage n’est autorisé après le début de l’essai réel.
Les moteurs, scores et décisions historiques restent conservés ; le reste de T1 et la grande fouille attendent leurs portes.

**Petite vérification.** Un reçu ancien n’est pas requalifié par ce nouveau diagnostic.
Une version expliquée en mémoire ne devient pas une source modifiée.
Un accord entre départs ne démontre pas une cause physique.

## 6. Bilan public de l’atelier fictif

Les exécutions utilisent le gel `6c117c0`, avec les sources et moteurs historiques conservés.
Les `33` tests ciblés réussissent au premier passage, sans contrôle sauté.
La démo et le probe fictifs sont complets et rendent `0`, après des phases exécutées en séquence.
La démo réalise deux appels directs et un décodage fictif ; ses appels ne sont pas comptés dans le probe.

| Objet constaté dans le probe fictif | Nombre |
|---|---:|
| Ajustements par clones / contrôles directs | `10 / 2` |
| Total des ajustements | `12` |
| Problèmes / paires | `2 / 20` |
| Décodages natifs / tentatives de décodage | `1 / 1` |
| Paires en accord | `20` |
| Chacune des six autres catégories de paire | `0` |
| Décisions des cas par clone : admises / refusées | `10 / 0` |
| Paires avec borne active / interprétation limitée | `0 / 0` |

Les deux portes clone zéro/parent direct/reçu fictif complet sont satisfaites.
La revue interne a confirmé ces comptes et les deux portes complètes, sans refaire les ajustements.
`reproduction.all_zero_direct_historical_match`, `complete`, `products_valid`, `sources_unchanged` et `inputs_unchanged` valent `true`.
`historical_decisions_changed`, `best_start_selected`, `mean_centre_computed`, `old_receipts_requalified`, `D10_gates_invoked` et `D10_gates_bypassed` valent `false`.
Ces comptes concernent uniquement le nouvel atelier fictif ; ils ne constituent pas un taux de réussite sur observations réelles.
Ils ne démontrent ni H2, cause physique, précision, identité ou mouvement.

**Statut public de l’essai réel limité : complet.** Ses preuves, données et résultats détaillés restent privés.
Ce statut décrit une complétude technique, sans requalification des anciens reçus.
Il ne qualifie ni horloge UTC, identité, mouvement ou précision instrumentale.

Les lectures PowerShell des sorties fictives ont été vérifiées, sans relancer les calculs.
Les `83` chapitres précédents sont conservés octet par octet ; les quatre blocs PowerShell sont identiques dans les quatre supports.
Les dix cibles locales des guides existent ; les ancres S2D-15 correspondent aux titres.
Le SVG est un XML bien formé ; ses rendus locaux de `760×1230` pixels et dans une colonne de `380` pixels ont été examinés.
Le texte n’est pas coupé ; la description conserve sa taille lorsque l’image rétrécit.
Les contrastes du texte valent `13.14:1` sur le fond clair et `14.13:1` sur le blanc.
Les preuves documentaires restent dans `local/s2d15-control/docs/`.
Cette revue n’est ni un essai clavier du lecteur GitHub, un audit global d’accessibilité ou un essai débutant.
