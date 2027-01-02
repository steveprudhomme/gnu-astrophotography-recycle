# Comparer les étoiles dans des images fictives

[English version](en/ESSAI-STELLAIRE-FICTIF.md).

**But.** Comparer deux largeurs de modèle sans changer le moteur historique, ses seuils ou ses plafonds.
Ce guide accompagne `0.17.0-alpha.60`, équivalent Python `0.17.0a60`.
**REG-18-G : garde corrigée et vérifiée sans images ; essais scientifiques toujours suspendus.**
Voir la [vérification de surveillance](SURVEILLANCE-PROCESSUS.md), avec 16 tests sans images.
Les nouveaux lancements publics sont bloqués, sans création de sortie ni calcul.
Message affiché : `Nouvel essai scientifique non autorisé. / New scientific trial not authorized.`
Le bilan vérifié figure à la section 6 ; une procédure décrite ne signifie pas qu’elle a été exécutée.
Le [plan REG-18](../ROADMAP.md#reg-18--comparaison-stellaire-fictive-1er-janvier-2027) relie les exigences EX-18 aux essais T-18.
Le coordinateur a relu le guide privé Google Drive ; son contenu n’est pas redistribué.
Les [règles de rédaction](REDACTION-ACCESSIBLE.md) s’appliquent aux deux langues.
Le parcours vise les débutants dès 10 ans avec accompagnement ; aucun essai enfant n’est annoncé.

## 1. Comprendre la comparaison

Une **extraction stellaire** cherche les centres des points lumineux dans une image.
La **FWHM** décrit la largeur d’un profil à la moitié de son maximum.
Le profil de référence utilise une FWHM de deux pixels réduits ; le candidat distinct utilise trois pixels réduits.
Un **pixel réduit** représente ici la moyenne d’un carré de deux pixels natifs sur deux.
Les pixels natifs sont ceux de l’image avant cette réduction.

Le seuil reste cinq fois le bruit, avec les mêmes filtres, masques, marges et règles d’isolation.
Le **bruit** est la variation du fond qui peut ressembler à un faible signal.
Le noyau de calcul change avec la largeur ; le même multiplicateur ne garantit pas la même probabilité de fausse alarme.
Une **fausse alarme** désigne ici une détection sans source vraie associée dans la scène fictive.

![Schéma conceptuel fictif : mêmes images pour deux largeurs, vérité séparée, conception avant réserve et refus conservés](images/essai-stellaire-fictif.svg)

**Lire sans image.** La recette REG-17 fabrique les images fictives avant la comparaison.
Les deux profils reçoivent exactement les mêmes pixels.
La liste des sources inventées reste séparée ; elle ne guide ni détection ni ajustement.
Les scènes de conception sont examinées avant la réserve.
Les résultats réservés et les refus restent conservés, sans réglage après leur lecture.
Ce schéma ne montre aucune photo Seestar ou détection mesurée.

## 2. Distinguer les scènes et les mesures

Le [protocole REG-17](PROTOCOLE-EXTRACTION-STELLAIRE.md) fixe quatre scènes, leurs recettes et leurs graines.
Une **graine** permet de recréer les mêmes tirages aléatoires.
Chaque scène possède une version de conception et une version réservée, avec des graines distinctes.

| Scène | Sources inventées | Poses par version | Dimensions natives |
|---|---:|---:|---|
| Champ riche | 64 | 8 | 512 × 512 pixels |
| Sources larges | 64 | 8 | 512 × 512 pixels |
| Champ pauvre | 32 | 8 | 512 × 512 pixels |
| Bruit seul | 0 | 8 | 512 × 512 pixels |

La **vérité fictive** est la liste des positions connues des sources inventées.
L’**appariement univoque** autorise au plus une détection par source vraie, et une source vraie par détection.
La comparaison recherche le plus grand nombre de paires, puis la plus petite somme de distances au carré.
Son rayon descriptif vaut trois pixels natifs ; ce n’est pas un nouveau critère d’admission.
Les erreurs de centre sont des distances entre positions vraies et centres mesurés.
Une scène sans source n’a pas de taux de récupération défini ; elle sert à compter les fausses alarmes.
Les translations déplacent tout le champ stellaire d’une pose à l’autre.
Elles ne représentent aucun mobile indépendant ; ce banc vérifie seulement l’extraction et le recalage.

Les rapports conservent les comptages avant et après les filtres, la capacité réservée et les six critères historiques.
Les **étoiles de contrôle** sont réservées avant l’ajustement et servent ensuite à vérifier le modèle.
Une capacité suffisante ne garantit ni correspondances, couverture, admission ou récupération de comète.

## 3. Préparer la copie locale

**Prérequis.** Utiliser PowerShell à la racine du dépôt avec son environnement Python installé.
Le [guide d’installation](../INSTALL.md) explique cet environnement.
Le protocole doit déjà exister dans `local/reg17-protocol-demo/protocol.json`.
Le guide REG-17 explique comment le reconstruire depuis la même révision de ses sources.
Un protocole périmé doit être expliqué ; ne le remplace pas pour contourner un refus.

Chaque essai conserve une durée maximale de 600 secondes et une mémoire du processus inférieure à 4 Gio.
La RAM libre doit dépasser 1 Gio ; le disque libre doit dépasser 3 Gio.
La **RAM** est la mémoire de travail ; un **Gio** représente 1 073 741 824 octets.
Le traitement reste séquentiel, avec huit poses au maximum par couple scène/largeur.
Ces limites de travail ne constituent pas un minimum matériel universel.
La surveillance relève les ressources environ dix fois par seconde ; elle ne garantit pas un plafond d’allocation instantané.
Les dossiers de sortie doivent être neufs, dans `local/` ; les anciens résultats ne sont pas écrasés.

## 4. Lire les commandes historiques de conception

1. Ouvre le dossier du dépôt dans PowerShell.
   Résultat attendu : les dossiers `examples` et `src` sont visibles.
2. Repère la commande de conception déjà exécutée.
   Cette commande est une référence historique ; ne la relance pas pendant la suspension.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort design --output local/reg18-design
```

   Résultat historique observé : un rapport `local/reg18-design/result.json`, avec les essais terminés ou leurs refus.
3. Ouvre le rapport comme texte.

```powershell
Get-Content local/reg18-design/result.json
```

   Résultat attendu : des états explicites ; un refus reste un résultat à conserver.

Le rapport utilise le format `gar-stellar-experiment-1`.
Sa liste `trials` contient huit couples scène/largeur, avec les états `complete`, `stopped` ou `not_attempted`.
Le champ `identical_inputs_between_arms_verified` confirme l’égalité des empreintes des pixels quand tous les essais sont terminés.
Les fichiers `progress.json` conservent la progression ; les sous-dossiers gardent les rapports et journaux de chaque couple.
Un fichier **JSON** est un texte structuré que le logiciel peut lire.

Le [programme de démonstration](../examples/stellar_experiment_demo.py) utilise le protocole déjà fixé.
Il ne constitue pas une nouvelle commande publique `gar`.
Les images sont entièrement fictives ; aucune lecture FITS réelle, USB ou requête astronomique n’est nécessaire.

## 5. Lire la commande réservée sans la relancer

La réserve est une autre version des quatre scènes ; elle ne sert pas à choisir les réglages.
Avant ce passage, le coordinateur publie et épingle le code testé.
Si la conception est incomplète ou le code différent, conserve le refus et explique sa cause.
Avant le premier passage réservé, le programme a créé `local/reg18-reserved-started.json`.
Ce verrou empêche un second lancement réservé dans cette copie ; ne le supprime pas pour contourner un refus.

1. Repère la commande réservée déjà exécutée.
   Ne la relance pas : le premier passage et son verrou sont conservés.

```powershell
.venv/Scripts/python.exe -B examples/stellar_experiment_demo.py --protocol local/reg17-protocol-demo/protocol.json --cohort reserved --design-report local/reg18-design/result.json --output local/reg18-reserved
```

   Résultat historique observé : un rapport `local/reg18-reserved/result.json`, sans nouveau réglage ou réessai automatique.

| Symptôme | Action | Résultat à conserver |
|---|---|---|
| Dossier de sortie déjà présent | Choisir un autre dossier neuf | Ancien résultat préservé |
| Protocole ou source modifiés | Arrêter et examiner les empreintes | Refus expliqué |
| Ressources insuffisantes | Conserver l’arrêt et ses mesures | Aucun plafond relevé |
| Pas de source dans le bruit seul | Conserver cet état | Absence de taux de récupération définissable |
| Recalage refusé | Lire les critères et les effectifs | Refus conservé, sans baisse de seuil |
| Réserve non exécutée | Lire le bilan et la raison | Aucune performance réservée inventée |

## 6. Lire le bilan et ses limites

**Conception exécutée.** Les huit couples scène/largeur ont terminé ; 95 tests ciblés et historiques passent avant le correctif de surveillance.
Les pixels des deux profils ont les mêmes empreintes.
Chaque pose du chemin FWHM 2 reproduit les centres, les comptages ou le refus du détecteur historique.
Le [code testé](https://github.com/steveprudhomme/gnu-astrophotography-recycle/commit/48991e3892a26c3c3afb94d9a5367cae1a0f59de) a été publié avant l’ouverture de la réserve.

| Scène de conception | Positions vraies retrouvées par largeur | Détections sans vérité par largeur | Recalages acceptés par largeur |
|---|---:|---:|---:|
| Champ riche | 512 / 512 | 0 | 7 / 7 |
| Sources larges | 512 / 512 | 0 | 7 / 7 |
| Champ pauvre | 256 / 256 | 0 | 0 / 7 |
| Bruit seul | Sans objet | 0 | Indisponibles |

Ces résultats sont identiques pour les largeurs 2 et 3 dans ces scènes de conception.
512 représente 64 sources présentes dans huit poses, pas 512 objets distincts.
256 représente 32 sources présentes dans huit poses.
La première pose sert de référence ; elle n’est pas un contrôle indépendant.
Le champ pauvre réserve huit contrôles, sous les dix exigés ; ses positions retrouvées ne suffisent pas à admettre le recalage.
Les huit extractions du bruit seul sont refusées dans chaque profil, faute d’étoile détectée.
Une extraction refusée reste conservée dans un essai terminé ; `complete` ne signifie pas que le recalage est admis.
La largeur 3 n’ajoute aucune source retrouvée dans cette conception.
Les erreurs de centre et les critères détaillés restent dans les rapports ; le tableau résume les comptages et admissions.

**Réserve exécutée une seule fois.** Les huit couples ont terminé, sans réglage après leur lecture.

| Scène réservée | Positions retrouvées par largeur | Sans vérité : largeur 2 / largeur 3 | Recalages acceptés par largeur |
|---|---:|---:|---:|
| Champ riche | 512 / 512 | 0 / 0 | 7 / 7 |
| Sources larges | 512 / 512 | 0 / 1 | 7 / 7 |
| Champ pauvre | 256 / 256 | 0 / 0 | 0 / 7 |
| Bruit seul | Sans objet | 0 / 0 | Indisponibles |

Les colonnes de positions et de recalages donnent un nombre obtenu / un nombre attendu, pour chaque profil.
La largeur 3 ajoute une détection sans vérité dans la scène réservée aux sources larges.
Cette détection reste conservée ; ce n’est pas un nouvel objet réel.
Aucun gain d’effectif retrouvé n’est démontré dans ce banc, en conception ou en réserve.

**Preuve mémoire incomplète.** La surveillance Windows a mesuré le lanceur Python au lieu du processus enfant qui effectuait le calcul.
Les faibles valeurs enregistrées, environ 4 Mio, ne mesurent donc pas la mémoire du calcul.
Un **Mio** représente 1 048 576 octets.
Les résultats numériques proviennent toujours du code épinglé ; le plafond mémoire de ces seize essais n’est pas validé.
REG-18-G corrige la surveillance dans alpha.60, sans requalifier ni rejouer ces seize essais.
Le point alpha.59 correspondait à l’arrêt de quota ; REG-18-G reprend uniquement la correction opérationnelle.
Aucun nouveau lancement ou rejeu réservé n’est autorisé dans ce point de reprise.
Les rapports initiaux et le verrou réservé restent conservés ; un rapport lié à d’autres sources doit être refusé.

Les scènes sont simplifiées : elles ne représentent pas toutes les formes, défauts et conditions d’une observation Seestar.
Un gain fictif éventuel ne démontre pas une amélioration sur les photos réelles.
Aucun mobile naturel ou candidat mobile n’est ajouté dans ces scènes.
Aucun résultat ne constitue une nouvelle découverte, une qualification astrométrique ou une récupération naturelle confirmée.
L’essai débutant, la revue scientifique indépendante et la conformité globale d’accessibilité restent distincts.
**Prochaine étape.** Choisir une hypothèse vérifiable à partir du bilan conservé, avant tout nouvel essai scientifique.
Une décision scientifique doit ensuite précéder tout autre essai ; aucun nouveau banc ou réglage n’est autorisé ici.
Le [chapitre 124 du tutoriel](TUTORIEL.md#124-comparer-deux-largeurs-sur-des-images-fictives) reprend le parcours court.
