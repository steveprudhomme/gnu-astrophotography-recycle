# Examiner les repères choisis sans mesurer leur centre

[English version](en/EXAMINER-REPERES-GUIDES.md).

**But.** Décrire les pixels autour de positions fournies, avant d’envisager un autre estimateur stellaire.
Le diagnostic T1-S2C-1 ne cherche pas de nouvelles étoiles et ne mesure aucun centre.
Il n’ajuste ni profil, rotation, translation ou mouvement.
**Complet signifie décrit, pas retrouvé.** Une absence motivée peut donc appartenir à un diagnostic achevé.
Le [plan publié](../ROADMAP.md#t1-s2c-1--diagnostiquer-les-repères-avant-un-nouvel-estimateur) fixe les supports et les règles.

Imagine un quadrillage dont certaines cases manquent près du bord.
Nous comptons les cases disponibles et décrivons leurs nombres, sans inventer celles qui manquent.
Une case brillante peut être saturée. Une position choisie peut aussi rester inconnue.
Un diagnostic complet garde ces situations visibles ; il ne transforme pas une absence en étoile.

Le parcours vise les personnes débutantes, dès 10 ans avec de l’aide pour préparer les outils.
Cet objectif ne constitue ni essai enfant, niveau scolaire vérifié ou certification d’accessibilité.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.

**Exercice vérifié.** Les deux commandes ont terminé avec le code `0` sur un export propre `32a3edf`, le 13 décembre 2026.
Les dépendances préparées ont été réutilisées ; aucune installation Windows vierge n’a été vérifiée.

## 1. Comprendre les mots

| Mot | Sens dans cet exercice |
|---|---|
| Pose | Image individuelle prise pendant une exposition |
| Pixel natif | Case de l’image d’origine, avant un agrandissement pour regarder |
| Position fournie | Choix approximatif du plan, pas un centre mesuré |
| Libellé | Nom de suivi, tel `F1` ; il ne confirme pas une identité d’étoile |
| Vignette | Petite zone carrée de pixels autour d’un choix |
| Disque | Zone intérieure à une distance donnée du choix |
| Anneau | Bande entre deux cercles, utilisée ici pour décrire le fond |
| ADU | Valeur numérique décodée du FITS ; ce n’est pas une luminosité calibrée |
| Médiane | Valeur centrale après classement des nombres |
| MAD brute | Médiane des distances absolues des valeurs à leur médiane |
| Parité | Caractère pair ou impair d’un indice de ligne ou de colonne |
| Catalogue conservé | Liste de points de la préparation S2B, sans nouvelle détection dans ce diagnostic |
| Empreinte | Code calculé depuis les octets d’un fichier pour vérifier qu’ils restent identiques |

Les coordonnées commencent à 0 : `x` augmente vers la droite et `y` vers le bas.
Les distances et supports restent en pixels natifs, même si les vignettes sont agrandies à l’écran.
Une valeur indisponible n’est pas zéro.

## 2. Préparer les outils et le plan

Préparer Python et les dépendances selon le [guide d’installation](../INSTALL.md).
Le [parcours débutant](DEMARRER-DE-ZERO.md) explique les premières commandes.
Choisir des sorties encore inexistantes sous `local/` ; conserver les essais précédents.
La recette appelle `examples/diagnose_guided_stars.py`, sans nouvelle sous-commande `gar`.

La démonstration réutilise l’atelier fictif S2B et prépare un catalogue avec l’ancien détecteur.
Le mode diagnostic conserve ensuite ce catalogue, sans nouvelle détection.
Le fichier de réponses `inputs/truth.json` reste présent dans l’atelier.
Le diagnostic ne le lit pas et ne l’utilise pas pour choisir des coordonnées.

Le plan décrit huit époques et les mêmes cinq à dix libellés dans chacune.
Il inclut `F1`, `F2`, `F3`, `C1` et `C2`.
Ces lettres viennent des choix précédents ; elles ne servent à aucun ajustement dans cette recette.
Chaque libellé possède une position fournie ou une absence motivée.
Les choix sont figés avant la lecture ; aucun résultat ne les remplace après calcul.

Avant les pixels, les gardes estiment huit plans `float64` par pose, avec un plafond de 256 Mio.
Elles demandent 3 Gio de disque disponibles plus une provision de 512 Mio.
La mémoire disponible doit couvrir l’estimation plus 1 Gio.
Un Mio vaut 1 048 576 octets ; un Gio vaut 1 024 Mio.
Ces réserves ne représentent ni un pic mémoire garanti ni une limite imposée par Windows.
Si une ressource manque ou reste inconnue, conserver le refus ; ne pas abaisser la garde.

## 3. Refaire l’exercice fictif

Ouvrir PowerShell dans le dossier du projet, où se trouvent `examples/` et `.venv/`.
Chaque commande ci-dessous occupe une seule ligne, même si l’écran la replie.
`$LASTEXITCODE` affiche le code de fin de la commande Python précédente.

1. Créer l’atelier fictif dans un nouveau dossier.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --make-demo local/reperes-guides-demo
$LASTEXITCODE
```

**À vérifier.** Le dossier contient `inputs/`, `preparation/` et `plan.json`.
Les huit poses sont inventées ; aucun FITS d’observation n’est nécessaire.
Le plan possède sept libellés : `F1`, `F2`, `F3`, `C1`, `C2`, `R1` et `R2`.
`R1` désigne une région de bord ; `R2` désigne une condensation saturée fictive.
Ces deux régions ne sont pas des identités stellaires.
À l’époque `3`, le choix `C1` est volontairement non fourni ; ce n’est pas une absence mesurée.

2. Décrire les choix du plan sans modifier leurs positions.

```powershell
.\.venv\Scripts\python.exe examples/diagnose_guided_stars.py --plan local/reperes-guides-demo/plan.json --output local/reperes-guides-diagnostic
$LASTEXITCODE
```

**À vérifier.** La sortie contient `diagnostic.json`, `spots.csv`, huit vues `frame-00.png` à `frame-07.png` et `contact-sheet.png`.
Le CSV possède une ligne par époque et par libellé, y compris le choix non fourni.
**CSV** désigne ici un tableau texte dont les colonnes sont séparées par des virgules.
Le JSON conserve les détails et les états du traitement sous des noms explicites.
**JSON** désigne ici un fichier texte qui associe chaque valeur à un nom, parfois dans une liste.

3. Afficher les états du bilan.

```powershell
$bilan = Get-Content .\local\reperes-guides-diagnostic\diagnostic.json -Raw | ConvertFrom-Json
$bilan | Select-Object status, diagnostic_complete, spot_count, described_spot_count, absent_spot_count, unavailable_spot_count, data_inputs_unchanged, all_sources_unchanged, all_inputs_unchanged, all_generated_products_invalidated, measured_centroid_available, profile_fit_run, stellar_registration_run, motion_validated
```

Les trois contrôles d’intégrité distinguent données, sources exécutées et ensemble des entrées.
Lire le rapport avant les images ; un fichier créé ne prouve pas sa validité.
Les anciens numéros de bibliothèques restent une provenance ; les versions courantes sont consignées séparément.
Cela ne garantit pas une reproduction exacte dans un environnement identique.

**Bilan observé dans cet exercice précis :**

| Champ du rapport | Valeur observée | Sens |
|---|---|---|
| `status`, `diagnostic_complete` | `complete`, `true` | Le diagnostic descriptif a terminé |
| `spot_count` | `56` | Huit époques multipliées par sept libellés |
| `described_spot_count` | `55` | Choix avec position décrite, sans preuve de présence stellaire |
| `absent_spot_count` | `1` | Choix `C1` volontairement non fourni à l’époque `3` |
| `unavailable_spot_count` | `0` | Aucun choix laissé indisponible par une erreur de traitement |
| `data_inputs_unchanged`, `all_sources_unchanged`, `all_inputs_unchanged` | `true` | Données et sources contrôlées inchangées |
| `all_generated_products_invalidated` | `false` | Aucun produit invalidé par une rupture d’intégrité |
| `measured_centroid_available`, `profile_fit_run`, `stellar_registration_run`, `motion_validated` | `false` | Aucun centre, ajustement, recalage ou mouvement validé |

![Planche de l’époque fictive 3 : C1 non fourni, R1 tronqué par le bord, R2 condensation saturée ; aucun centre ajusté](images/reperes-guides-exemple-epoque-3.png)

**Lire sans image.** La planche garde sept emplacements nommés, dont une place `C1` sans pixels parce que son choix manque.
Pour `R1`, 930 cases sont présentes et 1471 restent hors image, sur 2401 cases attendues.
Pour `R2`, le disque central possède 123 pixels atteignant au moins 65000 ADU.
Les statistiques établissent cette saturation ; une zone blanche à l’affichage ne suffit pas à l’établir.
La figure copie sans modification un rendu du parcours fictif exécuté ; ce n’est pas une capture d’écran.
L’époque `3` est la quatrième pose, car les indices commencent à `0`.

Chaque vignette règle séparément son affichage entre les quantiles `0.01` et `0.99` des valeurs finies.
Un quantile repère une place dans la liste des valeurs classées.
Le rendu agrandit les cases par voisin proche : une case devient un carré de même couleur.
Le magenta indique une case hors image ; l’orange indique une valeur non finie présente.
Ces indications complètent les comptes du rapport ; elles ne les remplacent pas.
La même teinte dans deux vignettes ne garantit donc pas la même valeur ADU.

## 4. Comprendre les zones décrites

| Support | Règle fixe |
|---|---|
| Vignette | 49×49 pixels autour de l’entier le plus proche du choix |
| Arrondi de chaque coordonnée | `floor(valeur + 0.5)` ; un demi-entier va vers l’entier supérieur |
| Disque central | Rayon 8 autour de la position fournie |
| Anneau du fond | Rayons 16 à 24 inclus autour de la position fournie |
| Saturation signalée | Valeur atteignant 65000 ADU |
| Parités natives | `(y % 2, x % 2)` : `(0, 0)`, `(0, 1)`, `(1, 0)`, `(1, 1)` |

`floor` désigne l’entier inférieur ou égal au nombre donné.
L’arrondi sert à placer la vignette ; il ne devient pas un centre mesuré.
Les cercles restent centrés sur les coordonnées fournies, qui peuvent être fractionnaires.

Le capteur possède un motif **Bayer**, avec différents filtres de couleur devant ses pixels.
Le diagnostic sépare les quatre parités sans fabriquer une image en couleurs.
Une parité ne confirme pas à elle seule une calibration de couleur ou de luminosité.

## 5. Distinguer cases attendues et cases présentes

Le rapport conserve les supports théoriques et les pixels réellement présents dans l’image.
Une vignette proche du bord peut donc contenir moins de cases que le carré attendu.
Le programme ne remplit pas les cases hors image par des zéros.

Il compte séparément pixels présents, valeurs finies et valeurs signalées saturées.
Une valeur non finie ne fournit pas un nombre utilisable.
Si aucun échantillon utilisable ne reste, la statistique vaut `null` ; lire aussi la raison et les effectifs.
`no_finite_pixels` signifie aucune valeur finie ; `no_finite_unsaturated_pixels` signifie aucune valeur finie non saturée.
Si la position manque, le libellé conserve une ligne explicative ; aucune position n’est fabriquée.

Une absence, un bord ou une saturation peut appartenir à un diagnostic complet.
Cela signifie que la situation a été décrite, pas que le repère est utilisable pour une mesure.
Il n’est pas nécessaire de trouver cinq étoiles utilisables pour clore ce diagnostic descriptif.
La porte du [profil guidé S2B](MESURER-PROFIL-GUIDE.md) reste distincte et inchangée.

## 6. Lire le fond et le contraste

Les minimum, médiane et maximum centraux utilisent les valeurs finies, y compris celles signalées saturées.
Le fond et sa MAD utilisent seulement les valeurs finies non saturées dans l’anneau.
Les effectifs permettent de voir sur combien de cases ces statistiques reposent.
Un fond disponible peut encore contenir un gradient ou une autre source.
Une médiane proche du fond peut aussi coexister avec quelques pixels très brillants.

La MAD est brute : aucun facteur `1.4826` n’est appliqué.
Elle décrit ici une dispersion des valeurs du fond.
Le contraste est la médiane centrale moins la médiane du fond.
Ce nombre n’est ni SNR, flux calibré ou preuve qu’une étoile a été retrouvée.

**SNR** désigne un rapport signal sur bruit, qui demande un modèle de bruit adapté.
Le diagnostic ne convertit pas automatiquement ce contraste en SNR.
Les nombres décrivent les zones choisies, pas un emplacement optimisé autour d’une étoile.
Les quatre parités possèdent leurs propres comptes et statistiques.
Elles aident à examiner les valeurs, sans choisir un nouveau centre.

## 7. Lire les distances sans inventer une correspondance

Le diagnostic utilise uniquement le catalogue S2B déjà conservé.
Il donne des distances aux points et voisins de cette liste.
Une courte distance ne confirme ni identité, présence d’une étoile ou correspondance correcte.
Un indice de catalogue n’est pas un nom d’objet stable entre deux poses.

Les nouveaux choix visuels restent des pistes.
Le programme ne les choisit pas par translation, modèle, ajustement ou nouvelle recherche d’étoiles.
Il ne remplace pas un ancien repère manquant par un autre point après calcul.

## 8. Résoudre un problème selon son symptôme

| Situation | Sens et action utile |
|---|---|
| Position absente | Lire la raison conservée ; ne pas créer une coordonnée pour remplir la ligne |
| Support tronqué par le bord | Comparer cases attendues et présentes ; ne pas interpréter les absentes comme des zéros |
| Pixels saturés | Garder le compte et les statistiques ; aucun centre n’est récupéré par ce diagnostic |
| Fond indisponible | Lire les effectifs et la raison ; ne pas remplacer une absence par zéro |
| Distance faible au catalogue | Relire les choix ; une distance ne prouve pas une identité |
| Sortie déjà présente | Garder l’essai précédent et choisir un nom neuf |
| Ressource insuffisante ou inconnue | Préparer l’espace ou la mémoire ; conserver le refus |
| Empreinte modifiée | Conserver tous les produits comme preuves, sans interprétation admise |

Le code `0` signifie un diagnostic descriptif achevé, même avec certaines positions absentes, saturées ou au bord.
Un code `2` avec rapport partiel signale une erreur de lecture, ressource, écriture ou intégrité.
Un code `2` sans rapport nouveau peut aussi signaler une erreur de syntaxe ; lire `usage:`.
Le code `1` indique une entrée refusée ou une erreur globale ; conserver les éventuels produits partiels.
Le code seul ne prouve ni présence d’un rapport ni absence de lecture des pixels.

Si l’intégrité finale échoue, tous les CSV et médias restent des preuves invalidées.
Ne pas les présenter comme des résultats admis, même s’ils avaient été écrits avant le contrôle final.
Un indicateur d’invalidation `false` ne valide pas pour autant un centre, un profil ou un mouvement.

## 9. Garder les limites et retrouver les sources

Aucun centre, ajustement de profil, recalage ou mouvement n’est mesuré ici.
Les horaires UTC, positions célestes et identités restent non qualifiés.
Le diagnostic n’établit aucun contrôle positif naturel ou résultat de récupération d’objet.
Une prochaine expérience doit être planifiée séparément avant tout nouvel estimateur stellaire.

GNU Astrophotography Recycle. (2026). *T1-S2C-1 — diagnostiquer les repères avant un nouvel estimateur* [Plan de travail]. [Feuille de route](../ROADMAP.md#t1-s2c-1--diagnostiquer-les-repères-avant-un-nouvel-estimateur).

GNU Astrophotography Recycle. (2026). *diagnose_guided_stars.py* [Code source Python]. [Recette du diagnostic](../examples/diagnose_guided_stars.py).

Le langage clair, les termes définis et les images décrites suivent les règles du projet.
La cible reste WCAG 2.2 AA avec le critère de lecture 3.1.5 AAA.
L’objectif accompagné dès 10 ans est distinct ; aucun essai débutant, audit global ou revue ISO formelle n’est annoncé.
