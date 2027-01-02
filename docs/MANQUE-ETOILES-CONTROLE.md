# Comprendre le manque d’étoiles de contrôle

[English version](en/MANQUE-ETOILES-CONTROLE.md).

**But.** Suivre les choix du détecteur sur deux copies locales, sans modifier ses règles.
Ce guide accompagne `0.17.0-alpha.61`, équivalent Python `0.17.0a61`.
**État : deux diagnostics fidèles aux rapports historiques ; causes physiques encore limitées.**

Le [plan REG-19](../ROADMAP.md#reg-19--diagnostic-de-deux-copies-locales-2-janvier-2027) a été publié avant le code.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Ce parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Distinguer les trois comptages

Un **maximum proposé** est un point lumineux que le détecteur examine.
Il peut provenir d’une étoile, du bruit ou d’un défaut de l’image.
Il ne constitue donc pas une étoile confirmée.
Un **centre retenu** est une position qui passe les règles du détecteur.
Une **étoile de contrôle** est une source gardée à part pour vérifier le recalage.
Le **recalage** place les images dans le même repère à partir des étoiles.

La règle historique réserve environ un quart des centres source.
Réserver dix contrôles exige donc au moins quarante centres source.
Cette nécessité ne garantit ni dix correspondances fiables, ni une couverture suffisante du champ.
Voir l’[audit de capacité](CAPACITE-CONTROLES.md) pour cette distinction.

REG-19 cherche où les effectifs diminuent dans le détecteur.
Il ne baisse pas les critères pour faire accepter une image.

![Schéma conceptuel fictif : deux copies fixées, choix du détecteur, grille du fond et comparaison descriptive limitée](images/manque-etoiles-controle.svg)

**Lire sans image.** Deux copies sont choisies dans les rapports avant toute nouvelle lecture de pixels.
Le diagnostic suit les maxima proposés, les filtres de forme, la marge et l’isolation.
Une grille de neuf tuiles décrit le fond de chaque image.
Ces mesures ne modifient pas le détecteur.
Les filtres, champs et dates diffèrent entre les deux copies ; la comparaison ne prouve pas une cause physique.
Ce schéma ne montre aucune photo, position réelle ou mesure d’observation.

## 2. Fixer les deux copies avant les pixels

La sélection suit l’ordre des rapports existants.
Elle retient la première pose non référente refusée de REG-15 et la première pose non référente acceptée de REG-10.
Une **pose référente** sert de repère ; elle ne constitue pas un contrôle indépendant.
Les chemins locaux et les empreintes sont scellés avant la lecture des pixels.
Une **empreinte** résume les octets d’un fichier pour vérifier qu’il n’a pas changé.
Les rapports conservent aussi les centres et statistiques antérieurs attendus.

| Élément connu avant le diagnostic | Copie A | Copie B |
|---|---|---|
| État historique | Recalage refusé | Recalage accepté |
| Durée d’exposition | 10 s | 10 s |
| Gain | 80 | 80 |
| Dimensions natives | 1 920 lignes × 1 080 colonnes | Identiques |
| Filtre, champ et date | Différents de B | Différents de A |

Les **pixels natifs** sont les pixels de l’image avant sa réduction.
La durée, le gain et la géométrie ne rendent pas les deux acquisitions équivalentes.
Un **facteur confondant** est une différence qui empêche d’attribuer l’écart à une seule cause.
Ici, les filtres, les champs et les dates sont des facteurs confondants connus.
La comparaison reste descriptive ; elle ne mesure pas une efficacité générale sur les archives Seestar.

Les FITS et les nouvelles vues annotées restent privés dans les dossiers ignorés.
Le programme suit les deux chemins sélectionnés ; il ne parcourt pas une clé USB ou une archive entière.

## 3. Lire les choix sans changer les règles

Le détecteur conserve cinq fois le bruit comme multiplicateur de seuil.
Il conserve une FWHM de deux pixels réduits.
La **FWHM** décrit la largeur d’un profil à la moitié de son maximum.
Un **pixel réduit** résulte ici de la moyenne d’un carré de deux pixels sur deux.
La saturation, les masques, les marges et l’isolation restent historiques.

| Étape suivie | Question posée |
|---|---|
| Maxima proposés | Combien de points sont proposés avant les filtres de forme ? |
| Valeurs finies | Les mesures numériques sont-elles utilisables ? |
| Bornes des centres | Le centre reste-t-il dans les bornes autorisées ? |
| Netteté | La forme passe-t-elle les bornes de netteté ? |
| Deux rondeurs | Les deux mesures de symétrie passent-elles leurs bornes ? |
| Marge | Le centre reste-t-il assez loin du bord ? |
| Isolation | La source reste-t-elle assez loin de ses voisines ? |

Les maxima proposés ont déjà passé la recherche au seuil, la séparation et l’exclusion de bord du détecteur.
Les sources sous ce seuil n’apparaissent pas dans cette liste.
La trace ne compte donc pas toutes les étoiles présentes dans le ciel.
La **netteté** et la **rondeur** sont ici des mesures numériques de forme.
Un rejet conserve son motif ; il ne prouve pas que le point était une étoile réelle.
La trace exécute une fois le code historique isolé pour chaque pose.
Les centres et statistiques obtenus doivent correspondre aux valeurs déjà enregistrées.
Une **parité** signifie ici cette correspondance vérifiée, pas une nouvelle validation astronomique.
Une trace incompatible doit échouer ; elle ne remplace pas silencieusement les anciennes décisions.

Le calcul épingle la version locale de Photutils et les sources internes utilisées.
Le moteur historique, les seuils et les plafonds restent conservés.
Aucun nouvel ajustement de modèle, suivi de mobile ou rejeu de réserve n’appartient à cette étape.
Les contrôles mentionnés appartiennent aux anciens rapports ; REG-19 ne crée pas de nouveau partage des étoiles.

## 4. Examiner le fond avec une grille fixe

Le **fond** est le niveau lumineux réparti derrière les sources.
Un **gradient** est une variation de ce niveau selon la position.
La grille fixe comprend trois lignes et trois colonnes, soit neuf tuiles.
Chaque tuile donne une médiane et une estimation de dispersion après rejet statistique.
La **médiane** est la valeur du milieu ; la **dispersion** décrit l’étalement des valeurs.
Un **écart-type** est une mesure de cette dispersion.
Le calcul conserve trois écarts-types et cinq itérations pour ce rejet.
Une **itération** est un passage de calcul.

Le rapport compare aussi le bruit global avec le bruit local des tuiles.
Un écart peut être compatible avec un fond variable ; il ne désigne pas automatiquement la comète comme cause.
Les sources, le filtre, le bruit et les conditions d’acquisition peuvent contribuer aux différences.
Les mesures de grille ne sont jamais réinjectées dans la détection.
Elles ne créent donc ni nouveau seuil d’admission, ni nouveau réglage appliqué aux photos.

## 5. Refaire l’exemple fictif

**Prérequis.** Utiliser la copie locale du dépôt et son environnement Python installé.
Le [guide d’installation](../INSTALL.md) explique cet environnement.
Les commandes suivantes s’exécutent dans PowerShell, à la racine du dépôt.
L’exemple fictif ne lit aucune observation personnelle.

1. Vérifie que le dossier de sortie n’existe pas.

```powershell
Test-Path local/reg19-demo
```

   Résultat attendu : `False` pour cette première exécution.
2. Lance l’exemple fictif.

```powershell
.venv/Scripts/python.exe -B examples/star_shortage_demo.py --output local/reg19-demo
```

   Résultat attendu : les fichiers de diagnostic de l’exemple dans un dossier neuf.
3. Ouvre le bilan comme texte.

```powershell
Get-Content local/reg19-demo/diagnostic.json
```

   Résultat attendu : un bilan fictif dont les champs et la portée sont expliqués ci-dessous.

Le dossier contient `diagnostic.json` et `synthetic.png`.
Le schéma JSON est `gar-star-shortage-frame-1`.

| Champ | Comment le lire |
|---|---|
| `status` | Trace terminée ou refusée, sans admission de recalage implicite |
| `stages` | Effectif restant et nombre rejeté à chaque étape |
| `proposals` | Mesures et décision de chaque maximum proposé |
| `statistics` | Statistiques historiques de la détection |
| `grid` | Mesures descriptives des neuf tuiles |
| `parity_verified` | Comparaison au cache, si des valeurs attendues ont été fournies |
| `new_fit` | `false` : aucun modèle réajusté |

Dans cette démonstration sans cache historique, `parity_verified` peut valoir `null`.
`null` signifie que la comparaison au cache ne s’applique pas ; ce n’est pas une parité vraie.
La vue fictive utilise des cercles pour les centres retenus et des croix pour les propositions rejetées.
Les couleurs complètent ces formes ; elles ne désignent aucune identité astronomique.
Son échelle de luminosité sert à l’affichage et ne calibre pas les pixels.

Le diagnostic réel produit `analysis.json`, avec le schéma `gar-star-shortage-run-1`.
Il conserve les deux traces dans `frames` et les facteurs confondants dans `known_confounders`.
La garde écrit aussi `guard.json` ; les vues `case_a_refused.png` et `case_b_accepted.png` restent privées.

Le [programme fictif](../examples/star_shortage_demo.py) illustre les données et la trace.
Le [lecteur limité aux copies sélectionnées](../examples/run_star_shortage.py) conserve les contrôles d’entrée du diagnostic réel.
Les chemins réels et les vues annotées ne sont pas des ressources publiques de ce guide.

| Symptôme | Action | Résultat à conserver |
|---|---|---|
| Dossier déjà présent | Choisir un autre dossier neuf | Ancien résultat intact |
| Empreinte ou source différente | Arrêter et examiner la version attendue | Refus expliqué |
| Parité manquante | Garder l’écart et arrêter l’interprétation | Aucune décision ancienne remplacée |
| Copie absente | Conserver le refus | Aucun accès USB ou remplacement improvisé |
| Limite de ressources atteinte | Conserver l’arrêt du groupe | Aucun plafond relevé |

La garde [REG-18-G](SURVEILLANCE-PROCESSUS.md) surveille le vrai processus Windows.
Le diagnostic conserve 600 secondes, mémoire résidente inférieure à 4 Gio, RAM libre supérieure à 1 Gio et disque libre supérieur à 3 Gio.
Les deux poses sont traitées sans calcul parallèle.
Les mesures mémoire restent échantillonnées ; elles ne garantissent pas un plafond matériel strict.

## 6. Lire le bilan et ses limites

**Démonstration fictive exécutée.** Elle donne huit propositions et huit centres retenus, sans rejet dans cet exemple.
Le schéma est `gar-star-shortage-frame-1` ; `status` vaut `complete` et `parity_verified` vaut `null`, sans cache historique fourni.
`new_fit` et `new_candidate_search` valent `false`.
Le rapport bruit global/local vaut environ 2,20 dans ce fond à gradient inventé.
Ce nombre illustre la grille ; il ne mesure pas les performances sur les photos réelles.

**Deux diagnostics réels terminés.** Les deux traces reproduisent exactement les centres et statistiques antérieurs.
Une trace est exécutée par pose ; aucun ajustement de modèle n’est refait.
**27 tests ciblés passent.** Ils vérifient le logiciel, sans constituer une validation scientifique indépendante.

| Étape | Copie A : refus historique | Copie B : acceptation historique |
|---|---:|---:|
| Maxima proposés après seuil | 28 | 365 |
| Après valeurs finies | 28 | 365 |
| Après bornes des centres | 28 | 365 |
| Après netteté | 27 | 285 |
| Après première rondeur | 26 | 282 |
| Après seconde rondeur | 26 | 281 |
| Après marge | 26 | 275 |
| Après isolation | 26 | 273 |
| Pixels natifs masqués | 0 | 1 |

La copie A perd seulement deux propositions aux filtres de forme.
La marge et l’isolation ne lui retirent aucun centre dans cet essai.
Même ses vingt-huit propositions initiales restent sous les quarante centres nécessaires pour réserver dix contrôles.
Retirer seulement ces filtres ne résoudrait donc pas le manque d’effectif sur cette pose.
Cela ne transforme pas les propositions rejetées en étoiles confirmées.

Une **ADU** est une unité numérique de l’image ; ces valeurs ne constituent pas une calibration photométrique.

| Mesure descriptive, en pixels réduits | Copie A | Copie B |
|---|---:|---:|
| Bruit global, ADU | 22,85 | 42,18 |
| Bruit local médian des tuiles, ADU | 22,83 | 40,77 |
| Rapport global/local | 1,001 | 1,035 |
| Étendue des médianes de tuile, ADU | 5,50 | 31,25 |

Sur la grille 3 × 3 de A, le bruit global reste proche du bruit local médian.
Cette mesure ne montre pas de forte inflation globale à cette échelle.
Elle ne prouve pas l’absence de fond diffus ou de problème plus local.
La copie B conserve davantage de centres malgré un bruit global plus élevé ; les champs et filtres restent différents.
Ces deux acquisitions ne permettent donc pas d’isoler la cause physique du manque d’étoiles.

La garde vérifie le vrai PID, la mesure finale et le nettoyage du groupe.
Le diagnostic réel dure environ 1,64 seconde, avec une pointe observée de 164,41 Mio.
Un **Mio** vaut 1 048 576 octets.
Les copies, sources, rapports antérieurs et verrou réservé restent conservés.
Les vues réelles ont été examinées par le coordinateur ; elles restent privées et ne confirment aucune identité astronomique.
Aucun USB, catalogue, nouveau recalage, suivi de mobile ou rejeu de réserve n’a été utilisé.

**Ce qui est étayé.** Les propositions de A sont déjà trop peu nombreuses avant les filtres de forme.
**Ce qui reste inconnu.** Le nombre d’étoiles réellement détectables et la cause physique de la faible liste de propositions restent à établir.
La trace ne montre pas les sources qui restent sous le seuil.
**Suite proposée.** Examiner l’admissibilité des fenêtres à partir des rapports locaux déjà mesurés.
Chaque pose à contrôler doit disposer d’au moins quarante centres source ; vérifier aussi les six critères enregistrés.
Ce bilan prépare une sélection ; il ne promet aucun succès et ne lance pas de nouvel essai sur les pixels.

Le diagnostic doit distinguer une cause étayée, une hypothèse compatible et une inconnue.
Il ne transforme pas un maximum en étoile confirmée ou en candidat mobile.
Il ne démontre aucune découverte, récupération naturelle ou qualification astrométrique absolue.
La comparaison de deux champs différents ne suffit pas à isoler une cause physique.
L’essai débutant, la revue scientifique indépendante et la conformité globale d’accessibilité restent distincts.
Le [chapitre 126 du tutoriel](TUTORIEL.md#126-comprendre-le-manque-détoiles-sur-deux-copies-locales) reprend le parcours court.

## Références

Astropy Project. (s. d.). *sigma_clipped_stats*. Astropy documentation. [Statistiques après rejet des valeurs extrêmes](https://docs.astropy.org/en/stable/api/astropy.stats.sigma_clipped_stats.html).

Photutils Developers. (s. d.). *DAOStarFinder*. Photutils documentation. [Détection et filtres de forme](https://docs.astropy.org/projects/photutils/en/stable/api/photutils.detection.DAOStarFinder.html).

Les pages stables peuvent décrire une version plus récente que l’installation locale épinglée.
Les versions, sources et empreintes du calcul font foi pour reproduire ce diagnostic.
