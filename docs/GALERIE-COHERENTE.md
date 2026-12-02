# Préparer une galerie cohérente

[English version](en/GALERIE-COHERENTE.md).

**Actualisation C5.** La [galerie complète](CONTRAT-FOUILLE-ARCHIVES.md#galerie) intègre cette règle et la prélecture des en-têtes avant pixels.
Les mentions du branchement local ci-dessous décrivent la publication préparatoire C3.

Ce guide R29-C3 vise les personnes débutantes, avec des explications dès 10 ans.
Il suit les [règles de rédaction accessible](REDACTION-ACCESSIBLE.md) du projet.
La structure, les mots définis, les étapes courtes et les descriptions d'images appliquent ces repères.
Aucun niveau scolaire vérifié, essai avec un enfant ou conformité complète n'est annoncé.

## Comprendre les deux problèmes

Une **galerie** rassemble des fiches et des images pour examiner les candidats.
Un **candidat** est un signal à vérifier, pas une découverte confirmée.
Une **empreinte SHA-256** est un code calculé à partir du contenu d'un fichier.
Une **déclaration** est le renseignement attendu dans un rapport ; elle peut être incorrecte.

Deux identifiants de pose peuvent désigner la même copie locale.
Ils doivent alors annoncer la même empreinte. Le programme ne doit pas ignorer la seconde déclaration.

![Schéma fictif : deux identifiants visant la même copie doivent avoir des empreintes cohérentes ; les contradictions sont refusées avant la sortie](images/schema-galerie-c3.svg)

**Lire sans image.** A et B renvoient à la même copie.
Si leurs empreintes déclarées sont identiques, la déclaration est cohérente.
Si elles sont différentes, la galerie est refusée avant la création de son dossier.
Le schéma est inventé ; il ne représente pas des observations privées.

Le second problème concernait un **chemin relatif**, écrit depuis le dossier courant.
Le programme acceptait ce chemin, mais échouait ensuite en fabriquant le lien de la fiche.
Il réutilise désormais le chemin absolu déjà vérifié.
Un **chemin absolu** indique l'emplacement complet. Le lien local est préparé avant la sortie.
La convention reste celle du dossier courant ; le chemin n'est pas interprété silencieusement depuis un autre dossier.

## Refaire l'exemple sans image

Il faut Python 3.12 ou plus récent et une copie du dépôt.
Le [parcours de démarrage](DEMARRER-DE-ZERO.md) explique la préparation.
L'exemple utilise uniquement les outils fournis avec Python.

1. Ouvrir le dossier du dépôt.
2. Ouvrir PowerShell dans ce dossier.
3. Exécuter :

```powershell
python examples/check_gallery_integrity.py
```

Le programme affiche un texte JSON : des champs nommés et leurs valeurs.
Résultats attendus :

| Champ | Valeur | Lecture simple |
|---|---|---|
| `repeated_consistent_copy` | `accepted` | La même copie garde une empreinte cohérente. |
| `conflicting_declaration` | `refused` | Une autre empreinte pour cette copie est refusée. |
| `deferred_copy_content` | `not_verified` | Le contenu d'une copie différée n'a pas été vérifié. |

Le code de retour `0` signifie que ces décisions fictives sont attendues.
Aucune photo, aucun disque source et aucun réseau ne sont utilisés.
L'exercice vérifie des étiquettes en mémoire ; il ne calcule pas l'empreinte d'une vraie image.

**Petite vérification.** Une déclaration cohérente prouve-t-elle que le fichier est intact ?
Réponse attendue : non. Il faut aussi lire le contenu et comparer son empreinte réelle lorsque le fichier est utilisé.

## Comprendre les médias différés

Un **média différé** est une image ou une animation dont la production est remise à plus tard.
Sa fiche conserve les positions et les renseignements disponibles.
Le programme vérifie la forme des empreintes déclarées et leurs contradictions pour toutes les copies référencées par les fiches.
Il ne lit les pixels et l'empreinte réelle que pour les copies utilisées dans les médias produits.
Le bilan distingue donc déclarations contrôlées et copies réellement vérifiées.
Les copies non référencées par les fiches ne font pas partie de ce contrôle.

## Résoudre une erreur

| Problème | Action utile |
|---|---|
| Python ou l'exemple est introuvable | Revoir l'installation, le dossier courant et la version du dépôt. |
| Empreinte déclarée incorrecte | Retrouver la valeur dans le manifeste vérifié ; ne pas inventer un code. |
| Empreintes contradictoires | Vérifier les deux déclarations et leur provenance avant de recommencer. |
| Chemin hors du dossier local | Employer la copie locale autorisée ; ne pas pointer vers les originaux. |

Ne pas modifier les photos pour faire correspondre les empreintes.
Une erreur de lecture ou de dessin peut encore interrompre la création d'une galerie.
C3 corrige les deux entrées décrites ici ; il ne promet pas une sortie complète après toute panne possible.

## Portée de la publication

Le registre autonome, ses tests et cet exemple sont publics.
Le [patch d'intégration](patches/r29-c3-integration.patch) et son [manifeste d'empreintes](patches/r29-c3-integration.json) décrivent deux fichiers du pilote local.
Leurs fichiers de départ ne sont pas encore publics : le patch seul ne les reconstitue pas.
Le branchement est vérifié localement ; sa reproduction publique complète reste C5.
La version publique reste `0.16.0-alpha.1`. Aucun seuil ou résultat astronomique n'est changé.

Pour une personne ayant déjà préparé l'environnement de tests :

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_archive_gallery_integrity.py -q
```

Les règles de rédaction distinguent le critère WCAG 3.1.5, de niveau AAA, de l'objectif pédagogique dès 10 ans.
Le guide de référence conserve CAN-ASC-3.1:2025, les repères québécois en vigueur et actualisés 2027–2028, et Simple French.
