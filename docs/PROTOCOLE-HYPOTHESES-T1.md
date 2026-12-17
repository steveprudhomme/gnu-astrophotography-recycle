# Préparer cinq hypothèses pour T1

[English version](en/PROTOCOLE-HYPOTHESES-T1.md).

**Repère historique.** Le statut ci-dessous décrit la préparation S2D-12. Le [bilan H1 ultérieur](DEPARTS-NUMERIQUES-T1.md) décrit son exécution fictive séparée. Le JSON initial reste conservé, sans réécriture rétroactive. Le [profilage H2 ultérieur](PROFILER-INFORMATION-CENTRE-T1.md) possède aussi son propre plan et bilan ; il ne réécrit pas cette préparation.

**Statut : non exécuté (`not_executed`).** Cette page prépare des comparaisons ; elle ne rapporte aucun nouvel essai.
Aucune image de données astronomiques fictive ou réelle n’a été générée, ouverte ou ajustée pour cette préparation.
Le [plan S2D-12](../ROADMAP.md#t1-s2d-12--préparer-des-hypothèses-vérifiables-sans-les-exécuter) précède cette rédaction.
Sa clarification préalable fixe notamment le profilage H2 et le plan factoriel H4.
Le [protocole JSON](protocols/t1-hypotheses.json) porte le schéma `1.0` et le même statut.
Ce document descriptif n’est ni un programme ni une autorisation d’exécuter les expériences.
La version applicative reste `0.17.0-alpha.16`, soit `0.17.0a16` pour le paquet.

Le [guide accompagné](PREPARER-HYPOTHESES-T1.md) présente d’abord les idées avec un dessin fictif.
Cette page est la référence technique du protocole.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) guident les deux langues.
L’objectif dès 10 ans avec accompagnement ne constitue ni un niveau scolaire vérifié ni un essai utilisateur.

## 1. Définir ce que l’on cherche

Une **hypothèse** propose un mécanisme possible et une observation qui pourrait lui être contraire.
Un **témoin négatif** vérifie le comportement attendu sans la perturbation étudiée.
Un **témoin positif** vérifie que le dispositif reconnaît une différence connue.
Une **nuisance** est un paramètre nécessaire au modèle, mais distinct du centre recherché.
Un **objectif** mesure l’écart entre données et modèle ; un nombre plus petit ne garantit pas une bonne explication physique.
Une **interaction** signifie que l’effet d’un facteur dépend de l’autre facteur.
Un résultat **indécidable** signifie que les comparaisons prévues ne départagent pas les mécanismes.

Les refus enregistrés restent des décisions du logiciel.
Leur explication ne démontre pas pourquoi l’instrument ou le champ a produit les valeurs observées.
Les cinq hypothèses peuvent coexister.
Les constats détaillés réels et leurs champs disponibles restent dans une note privée, sous `local/` ignoré.
Le public reçoit seulement les mécanismes proposés et les nombres fictifs de ce protocole.

| ID | Mécanisme proposé | Comparaison principale |
|---|---|---|
| H1 | Le calcul dépend du départ interne | Même problème, cinq départs du centre |
| H2 | Plusieurs formes ou fonds permettent des centres voisins | Centre imposé, nuisances réoptimisées |
| H3 | Le proxy de bruit gouverne une branche de covariance | Même problème, trois facteurs scalaires de bruit |
| H4 | Le retrait de pixels dépend de leur position et du modèle | Facteurs masque et asymétrie croisés, comparaisons appariées |
| H5 | La géométrie amplifie les erreurs de repères | Perturbations de coordonnées, puis contrôle seul |

## 2. Conserver les sources et les décisions

Les fichiers ci-dessous sont lus comme texte et hachés, sans importer leurs calculateurs.
Leurs empreintes SHA-256 figurent aussi dans `source_pins` du JSON.
Un changement d’empreinte bloque la comparaison avec ce protocole.

| Source | Fichier | SHA-256 |
|---|---|---|
| D7 | [Mesure par groupe](../examples/guided_stellar_prf_by_parity.py) | `7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4` |
| D8 | [Recalage par groupe](../examples/register_stellar_parities.py) | `dbea9018f7572e6fd32a1ddd03bcabbfa7627a1791571e250c43712baacb4c7d` |
| D10 | [Raccord FITS](../examples/measure_stellar_parity_fits.py) | `ecbf42fda5ff3efa531c011c8ca3f22a0198c27177fe480f69ae80358f6d5d53` |
| D11 | [Diagnostic des refus](../examples/diagnose_stellar_parity_refusals.py) | `a2b6ca4a7080546623a24cf84d0810121b91d51663e6dfc1486821c3393184bf` |

La filiation comprend le plan `ff23e9607b3853984b1fcc6285bac708ff5ad545` et sa clarification `a1895b7f40e7a7701267a77ea8bf759009790e34`.
Les sources transitives, dépendances, entrées et sorties attendues devront être épinglées dans un futur plan d’exécution.
Les deux rapports privés explicitement choisis peuvent renseigner les champs disponibles ; leurs chemins embarqués ne doivent pas être suivis.
Une valeur manquante reste manquante.

Guides, rôles, alias, référence E0, moteurs, seuils et résultats historiques restent intacts.
Ne remplacer aucune étoile ou référence après résultat.
Ne choisir aucun meilleur départ pour remplacer une mesure de production.
Ne réadmettre aucune ancienne mesure.
Chaque futur profil diagnostique doit porter un identifiant distinct et écrire dans une sortie neuve.
Aucun centre commun ou covariance entre groupes n’est créé.
Une identité E0 construite n’est pas un contrôle indépendant.

Les limites historiques restent notamment : incertitude du centre `0.5` pixel ; distance de sensibilité `0.5` pixel.
Le proxy de résidu pondéré garde `5`, le pic sur bruit minimal `5` et le conditionnement maximal `1e8`.
Le triangle garde une hauteur minimale de `20` pixels.
RMS des repères et résidu de chaque contrôle gardent `1.5` pixel.
Ces limites servent ici à expliquer les contrats ; elles ne sont pas ajustées.

## 3. Fixer les comparaisons numériques

Deux repères de cohérence sont proposés : distance des centres `1e-3` pixel et différence relative d’objectif `1e-6`.
Ils ne sont ni les anciennes limites d’admission ni une précision instrumentale.
La distance est euclidienne, pour un seul groupe à la fois.
La différence relative est `abs(Qa-Qb)/max(1,abs(Qa),abs(Qb))`.
H1 et H2 comparent la somme pondérée des carrés, avec le même bruit scalaire.
H3 compare aussi la somme **brute** des carrés : changer le bruit change mécaniquement l’objectif pondéré.

Consigner séparément : convergence, bornes actives, centre, forme, coefficients, objectif brut/pondéré, rang, condition, covariance et effectif valide.
Une covariance absente ou un ajustement échoué ne devient jamais zéro.
Un désaccord numérique doit être signalé avant toute interprétation.
Un petit objectif seul ne démontre ni identité stellaire, modèle physique correct ou précision absolue.

## 4. Décrire le banc futur commun

**Aucune génération dans cette livraison.** Le futur banc comporte `72` images de `81×81` pixels.
Les coordonnées natives sont `x=colonne`, `y=ligne`, avec indices de `0` à `80`.
Le fond vaut `8000` ADU ; ADU désigne ici l’unité numérique du signal.
La gaussienne séparable est intégrée par une formule indépendante utilisant `erf`, sans appeler le PRF de production.
Les deux écarts types sont égaux à la largeur indiquée ; la corrélation est nulle.
Le coefficient de flux s’applique à la fonction intégrée du groupe, sans correction implicite par quatre.
Chaque pixel reçoit la valeur de son groupe natif, sans couleur physique attribuée.

| Facteur | Valeurs fixées |
|---|---|
| Phase du centre `(x,y)` | `(40.25,40.75)`, `(40.65,40.10)` pixels |
| Largeur | `1.6`, `2.8` pixels |
| Coefficient de flux par groupe | `80000`, `200000` ADU |
| Décalages `(x,y)` des groupes 00/01/10/11 | `(-0.2,0.1)`, `(0.3,-0.2)`, `(0.1,0.4)`, `(-0.3,-0.1)` pixels |
| Bruit | Normal indépendant par pixel, sigma `250` ADU |
| Réalisations | `r=0..7`, plus un témoin sans bruit par condition |
| Générateur et graines | PCG64 ; `2026121612+100*c+r` |

La condition est ordonnée par phase, puis largeur, puis flux : `c=4*p+2*w+f`, indices `0/1`.
Il existe donc huit conditions `c=0..7`, chacune avec huit images bruitées et une sans bruit : `8×9=72`.
Une image sans bruit n’utilise pas de graine de bruit.
Le guide est `floor(phase+0.5)` sur chaque axe, avant les décalages de groupe.
Il reste identique dans chaque comparaison ; la position vraie de chaque groupe inclut son décalage.
Toutes les réalisations restent comptées, même si un profil est refusé.
Une comparaison appariée conserve exactement le même bruit, sans nouveau tirage.
Ce petit domaine teste des mécanismes possibles ; il n’estime pas les performances du Seestar.

## 5. H1 — Changer le départ interne seulement

**Question.** Le même problème donne-t-il des solutions différentes selon le départ du calcul ?
Sur les `72` images et quatre groupes, préparer cinq départs internes du centre :
`(0,0),(-1,0),(1,0),(0,-1),(0,1)` pixels autour du guide.
Le diagnostic porte sur la variante primaire ; il ne remplace aucun de ses états historiques.
La largeur initiale reste `3.5` pixels, avec corrélation initiale nulle, comme D7.
Guide, fenêtre, masque, pixels, proxy, bornes et réglages du solveur restent fixes.
Déplacer le guide serait une autre intervention : cela pourrait modifier les pixels et le fond retenus.

**Témoins.** Les exemples sans bruit et compatibles avec le modèle servent de témoins négatifs, sans réussite présumée.
Un petit jeu d’objectifs et de centres **déclarés**, distinct des pixels, doit vérifier le classement d’une différence connue.
Fixer le témoin négatif aux centres `(0,0)/(0,0)`, objectifs `1/1`.
Fixer le positif aux centres `(0,0)/(0.01,0)`, objectifs `1/2`.
Ce témoin positif vérifie le comparateur ; il ne prouve pas que le solveur trouve plusieurs minima.

**Soutien possible.** Des solutions convergées diffèrent au-delà des deux repères, sur les mêmes données.
Un échec dépendant du départ constitue une autre signature numérique, à conserver séparément.
**Observation contraire.** Tous les départs finis et convergés concordent selon les deux repères.
Cela affaiblit H1 dans cette grille seulement ; cela ne prouve pas un minimum global.
**Indécidable.** Des centres différents avec objectifs équivalents peuvent aussi révéler H2.
Bornes actives ou échecs empêchent de conclure directement à plusieurs minima locaux.
Conserver les cinq résultats, sans sélectionner le meilleur.

## 6. H2 — Profiler le centre avec les nuisances libres

**Question.** Le centre est-il mal déterminé parce que forme et fond compensent son déplacement ?
Utiliser seulement `c=0/7`, `r=0` et sans bruit : quatre bases, quatre groupes.
Les conditions `c=0/7` sont des coins opposés : phase, largeur et flux changent ensemble, sans attribution séparée entre ces coins.
Les comparaisons principales restent appariées dans chaque base.
Autour du centre ajusté de base, imposer les décalages `[-0.5,-0.25,0,0.25,0.5]²` pixels.
La grille comporte `25` cellules par groupe, soit `400` cellules prévues.
Le centre de la grille est le centre ajusté de base, jamais choisi après recherche du meilleur profil.

Dans chaque cellule, réoptimiser largeur x/y, corrélation, réponse, constante et deux pentes de fond.
Utiliser le même vecteur initial de nuisances, issu de l’unique ajustement de base.
Conserver les bornes, poids, projection linéaire et tolérances du problème de base.
Ne pas initialiser une cellule depuis sa voisine.
Une cellule hors des bornes du centre reste non exécutable, sans déplacement forcé sur la borne.
À décalage nul, l’objectif doit retrouver l’objectif de base selon `1e-6`, sinon arrêter l’interprétation.

Comparer la carte d’objectif réellement profilée à sa prédiction quadratique locale.
Pour une covariance valide, la prédiction retire correctement l’inflation résiduelle avant comparaison ; ne pas traiter la covariance gonflée comme l’information brute.
Avec `I=max(1,Q0/nu)` et le bloc de covariance du centre `Cc`, prévoir `ΔQquadratique=I*transpose(δ)*inverse(Cc)*δ`.
Cette approximation locale n’est pas une égalité exigée sur toute la grille ; conserver les écarts et la forme du profil.
Le repère `1e-6` vérifie notamment la reproduction à décalage nul, pas une validité quadratique universelle.
La nuisance est réoptimisée dans le profil ; la fixer artificiellement mesurerait une autre précision conditionnelle.
Ne pas convertir la grille en intervalle de confiance ou probabilité de cause.

**Témoins.** Les bases sans bruit vérifient la cohérence modèle/profil, sans garantir sa quadrature à grande distance.
Un objectif quadratique déclaré avec direction plate couplée vérifie l’algèbre du profil et son classement.
Fixer `Q(x,y,u)=1+(x-u)²+y²+0.01u²` : `u=x/1.01`, donc `Qprofil=1+(0.01/1.01)x²+y²`.
Ces expressions définissent un témoin algébrique ; elles ne rapportent aucun ajustement exécuté.
**Soutien possible.** Une direction large et reproductible accompagne les couplages centre–nuisances de la covariance conditionnelle.
**Observation contraire.** Un profil étroit et reproductible contredit une grande incertitude locale annoncée.
Examiner alors les dérivées et contrôles numériques avant une explication physique.
**Indécidable.** Grille trop grossière, profil non quadratique, borne, Jacobien absent, nuisance non convergée ou désaccord H1.
Une faible information ne démontre pas à elle seule une faible réponse lumineuse.

## 7. H3 — Distinguer proxy et plancher résiduel

**Question.** Le proxy scalaire de bruit augmente-t-il la covariance formelle, dans la branche où il intervient ?
D7 utilise un unique proxy `s` par groupe, fixé entre ses variantes.
À données, médiane de fond et optimum fixes, soit `J0` le Jacobien brut, `S0` la somme brute des carrés et `nu` les degrés de liberté.
Le Jacobien pondéré vaut `J0/s` ; la somme pondérée vaut `S0/s²`.
La règle de D7 donne donc :

```text
C = inverse(transpose(J0)*J0) * s² * max(1, S0/(s²*nu))
  = inverse(transpose(J0)*J0) * max(s², S0/nu)
```

Cette identité suppose un rang complet, `nu>0`, un proxy positif et des contrôles numériques valides.
Elle compare le même optimum et le même ensemble de bornes actives ; une borne active limite l’interprétation de covariance.
Multiplier tous les poids par une constante ne change pas l’optimum en arithmétique exacte.
Des différences du solveur peuvent néanmoins apparaître en calcul numérique : les relier aussi à H1.

La branche `s²>S0/nu` dépend du proxy ; la branche `s²<=S0/nu` conserve le plancher résiduel.
Dans cette seconde branche, abaisser `s` ne réduit pas la covariance.
Un changement de branche doit suivre la formule par morceaux, sans tendance linéaire inventée.
Examiner d’abord les champs déjà conservés, sans remplacer une décision.
La future comparaison utiliserait `[0.5,1,2]×proxy`, sur toutes les bases et tous les groupes.
Médiane du fond, données et autres réglages restent fixes.

**Témoins.** Un exemple scalaire déclaré sous le plancher vérifie l’invariance.
Un exemple déclaré au-dessus vérifie le facteur carré du proxy sur la covariance.
Fixer les témoins scalaires à `J0=1`, `nu=1`, `S0=4` et aux facteurs `[0.5,1,2]`.
Un proxy de base `1` prévoit les covariances `[4,4,4]` ; un proxy `8` prévoit `[16,64,256]`.
Ces valeurs sont les réponses algébriques déclarées, pas des covariances issues d’images.
**Soutien possible.** La branche domine effectivement et la variation prévue apparaît sans déplacement du centre ou de l’objectif brut.
**Observation contraire.** Tous les facteurs comparés restent sous le plancher ; abaisser le proxy n’explique aucun gain de covariance.
**Indécidable.** Rang invalide, bornes, changement d’optimum ou champs absents.
Le proxy n’est pas un bruit physique calibré ; diminuer une erreur formelle seule n’est jamais une preuve de meilleure mesure.

## 8. H4 — Croiser masque et asymétrie

**Question.** Le retrait de pixels change-t-il le centre différemment selon leur position et une asymétrie connue ?
Utiliser les quatre bases `c=0/7`, `r=0` et sans bruit.
Les conditions `c=0/7` sont des coins opposés : phase, largeur et flux changent ensemble, sans attribution séparée entre ces coins.
Les comparaisons principales restent appariées dans chaque base.
Croiser les quatre états M avec les deux états A ; une cellule garde tous les autres facteurs identiques.

| Facteur | État | Intervention |
|---|---|---|
| Masque | M0 | Aucune anomalie ajoutée |
| Masque | M1 | NaN au pixel `(43,40)` |
| Masque | M2 | `65000` ADU au pixel `(43,40)` |
| Masque | M3 | NaN au pixel `(47,44)` |
| Asymétrie | A0 | Aucune composante ajoutée |
| Asymétrie | A1 | Gaussienne de même largeur, coefficient `10%`, décalée de `(+2,0)` pixels |

Ajouter A1 avant le même bruit ; appliquer ensuite l’anomalie M au pixel nommé.
La composante principale et son centre restent inchangés.
Ne pas appeler ce centre « centre du mélange ».
Ce plan prévoit `4×8=32` images/cellules, dont quatre bases M0/A0 déjà comptées et `28` dérivés supplémentaires.
Les `72` bases communes ne deviennent donc pas `32` bases ; ce sont deux comptes différents.

Dans chaque cellule, comparer le masque natif et sa dilatation `3×3`, une seule fois.
Le masque invalide complet comprend les pixels non finis et les valeurs `>=65000` ADU.
La dilatation précède la sélection de parité : un voisin d’un autre groupe peut retirer un pixel du groupe étudié.
Conserver proxy et médiane de fond pour les deux masques d’une même cellule, comme D7.
Enregistrer les effectifs par groupe et les formes ; une perte d’information peut élargir l’incertitude sans créer de biais.

À A fixé, comparer M1/M2 pour le type invalide, puis M1/M3 pour la position à effectif égal vérifié.
À M fixé, comparer A0/A1 pour l’effet du défaut de modèle connu.
Définir le vecteur de masque `d(M,A)=centre_dilaté-centre_natif`.
Comparer ensuite `d(M,A1)-d(M,A0)` : cette différence appariée décrit l’interaction préparée.
Elle ne constitue ni une probabilité ni un test de signification statistique.

**Témoins.** M0/A0 fournit la base négative ; M1 et M2 au même endroit doivent être équivalents après exclusion.
Ce contrôle exige des sélections et arrière-plans identiques ; conserver tout écart avant interprétation.
Le retrait d’un pixel connu vérifie les effectifs ; A1 fournit une asymétrie connue sans déplacement de la composante principale.
**Soutien possible.** L’effet du masque dépend de la position ou d’A au-delà du repère numérique.
Des effets déjà présents à A0 montrent qu’une perte d’information peut suffire dans ce domaine.
**Observation contraire.** Les contrôles compatibles restent stables dans ce domaine ; cela n’exclut pas d’autres masques ou modèles.
**Indécidable.** Effectifs différents, convergence absente, covariance invalide ou effets compatibles avec plusieurs mécanismes.
Un refus réel `dilated_mask` ne démontre ni saturation, mélange stellaire ou défaut physique de PSF.
PSF désigne la forme apparente de la réponse à une source ponctuelle.

## 9. H5 — Séparer géométrie et contrôle local

**Question.** Les petits écarts des repères peuvent-ils produire des écarts plus grands aux contrôles ?
Cette comparaison future emploie uniquement des coordonnées fictives, sans images.
Fixer F=`(0,0),(100,0),(0,100)` et C=`(25,25),(150,100)` pixels.
Fixer une rotation de `0.2` degré et une translation `(1,-1)` pixels.
Respecter `référence=R*courant+T` ; construire donc `courant=transpose(R)*(référence-T)`.
Les trois F calculent le recalage ; les deux C n’y participent jamais.
Le premier contrôle est intérieur au triangle, le second extérieur dans ce banc fictif seulement.

Perturber un composant x ou y d’un seul F courant à la fois : `[-0.1,-0.03,0,0.03,0.1]` pixel.
Garder références et contrôles fixes ; conserver tous les vecteurs obtenus, y compris les zéros répétés.
Dans une famille séparée, déplacer un seul C courant par `(1.6,0)` pixels, sans perturbation de F.
Répéter séparément pour chacun des deux C.
Ne pas ajuster une transformation affine pour faire disparaître un refus de contrôle.

**Témoins.** Le recalage rigide exact sans perturbation est négatif : centres transformés et objectif doivent concorder selon les repères numériques.
Le contrôle déplacé seul est positif : son résidu reste `1.6` pixel, au-delà de la limite historique `1.5` pixel.
Le déplacement ne doit pas être absorbé par l’apprentissage sur F.
**Soutien possible.** La perturbation de F change les vecteurs de contrôle comme le prévoit cette géométrie.
Une amplification plus forte à l’extérieur peut rendre le mécanisme possible, sans l’attribuer au réel.
**Observation contraire.** L’enveloppe fixée ne reproduit pas un écart spécifié ; cela exclut seulement cette enveloppe.
Les `0.1` pixel ne représentent pas un intervalle d’erreur instrumentale.
**Indécidable.** Une erreur locale du contrôle, une mauvaise correspondance déclarée ou un modèle rigide insuffisant peut donner un vecteur compatible.
Le marqueur d’extrapolation reste descriptif et n’ajoute aucun seuil.
Sans vérité indépendante, ce banc ne confirme ni identité ni rigidité réelle.

## 10. Préparer les portes et le budget avant tout essai

Les étapes suivantes sont des conditions d’un **futur lot distinct**, pas des commandes à exécuter maintenant.

1. Publier un plan d’exécution avec sources, dépendances, entrées, produits, ordre complet et lots prédéfinis.

**Résultat attendu.** G0 : autorisation de ce lot vérifiable ; aucun effet rétroactif sur les sources historiques.

2. Vérifier les champs disponibles et les branches algébriques de H3.

**Résultat attendu.** G1 : champs absents signalés ; aucune donnée ou covariance inventée.

3. Vérifier générateur indépendant, conventions et témoins de comparaison.

**Résultat attendu.** G2 : les contrôles permettent l’interprétation ; un échec la bloque.

4. Examiner H1, puis autoriser les interprétations compatibles de H2/H3/H4.

**Résultat attendu.** G3 : cinq départs conservés ; désaccords résolus ou limites explicites, sans meilleur départ substitué.

5. Examiner H2/H4 et H5 selon leurs témoins propres.

**Résultat attendu.** G4 : soutien, observation contraire ou « indécidable dans ce domaine », pour chaque comparaison.

6. Vérifier conservation, exhaustivité et confidentialité avant toute conclusion publiable.

**Résultat attendu.** G5 : chaque interruption ou cas non exécuté garde sa raison, avec empreintes intactes.

Le décompte préparatoire prévoit H1 : `72×4×5=1440` cas primaires ; H2 : `4×4×25=400` cellules.
H3 prévoit `72×4×3=864` cas primaires ; H4 prévoit `32×4×2=256` cas de masque.
H5 prévoit `3×2×5=30` perturbations de repère, un recalage de base et deux contrôles seuls : `33` cas.
Le choix préenregistré teste les deux contrôles successivement, chacun seul ; les six zéros répétés ne sont pas indépendants.
Ces nombres ne sont ni des réussites ni des images supplémentaires à générer aujourd’hui.
Le futur plan doit aussi compter les contrôles, baselines réutilisables et états D7 complets nécessaires à sa traçabilité.

Prévoir des calculs séquentiels et une garde externe du vrai PID.
Limiter chaque lot à `600` secondes ; garder pic mémoire `<4` Gio, RAM disponible `>1` Gio et disque libre `>3` Gio.
Sceller les petits lots consécutifs avant exécution, dans l’ordre condition, réalisation, groupe, intervention.
Ne pas choisir leur taille après lecture des résultats scientifiques.
Un budget insuffisant ou une interruption conserve les résultats partiels et bloque la déclaration d’étude complète.
Vérifier le quota partagé entre étapes ; arrêter au premier point sûr à `50%` restant ou un peu moins, sans consommation artificielle.

## 11. Consigner ce qui reste inconnu

Le résultat futur peut soutenir un mécanisme dans ce domaine, lui être contraire, rester indécidable ou signaler un incident technique.
Une baisse de l’erreur formelle seule ne démontre pas une meilleure mesure.
Ces comparaisons ne fournissent ni probabilité de cause, statistique de fiabilité ou estimation des performances instrumentales.
Un contrôle interne ne devient pas une référence absolue sur le ciel.
Les détails réels, chemins, coordonnées, rapports et nouveaux médias restent privés.
Aucune nouvelle lecture FITS/NPY, image réelle, USB ou requête astronomique n’est autorisée par ce protocole.
Aucune qualification UTC, orientation physique, couleur, identité, WCS, astrométrie absolue, photométrie ou mouvement n’est obtenue.
T1 et la fouille générale restent ouverts.
La préparation se termine avec un protocole examinable, pas avec une cause démontrée ou un correctif.
