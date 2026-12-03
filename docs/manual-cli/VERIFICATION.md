# Publication du manuel DITA — bilan du 3 décembre 2026

[English version](VERIFICATION.en.md).

**But.** Choisir un format et comprendre les contrôles réalisés avant sa publication.
Ce bilan accompagne le manuel ; les [sources DITA](../dita/fr/manual.ditamap) restent les textes à modifier.
Le [guide de préparation](../MANUEL-CLI.md) donne les prérequis, les étapes et le dépannage.

## Reconstruire les deux langues

Depuis la racine d’une copie préparée, choisir une destination encore absente :

```powershell
powershell -File .\scripts\build-cli-manual.ps1 -Output .\local\manuals-man4-01
```

La commande utilise `.venv/Scripts/python.exe` et `local/doc-tools/manual-tools.json` par défaut.
Les options `-Python` et `-ToolsConfig` permettent de choisir des outils préparés ailleurs dans le périmètre autorisé.
La vérification utilise un environnement préparé, sans prétendre à une installation Windows vierge.
La sortie complète rend `0`. Une publication incomplète rend un code non nul et conserve ses preuves.
Le programme refuse une destination existante ; garder les essais précédents.

## Ouvrir un produit et lire sa portée

| Langue | Format et chemin publié | Génération | Vérifications réalisées |
|---|---|---|---|
| FR | [PDF](fr/pdf/manual.pdf) | Réussie, PDF2/FOP | 33 pages rendues et inspectées ; accents, commandes, figure entière, polices intégrées ; 28 signets et liens contrôlés dans la structure |
| EN | [PDF](en/pdf/manual.pdf) | Réussie, PDF2/FOP | 33 pages rendues et inspectées ; commandes, figure entière, polices intégrées ; 28 signets et liens contrôlés dans la structure |
| FR | [HTML5](fr/html/index.html) | Réussie, DITA-OT | Entrée et sujet ouverts hors ligne ; liens locaux, image, clavier, focus et largeur de 390 pixels contrôlés |
| EN | [HTML5](en/html/index.html) | Réussie, DITA-OT | Entrée et sujet ouverts hors ligne ; liens locaux, image, clavier, focus et largeur de 390 pixels contrôlés |
| FR | [man](fr/man/man1/gar.1) | Réussie, roff | Treize pages rendues par GNU groff ; commandes et tableaux affichés ; avertissements conservés |
| EN | [man](en/man/man1/gar.1) | Réussie, roff | Treize pages rendues par GNU groff ; commandes et tableaux affichés ; avertissements conservés |
| FR | [GNU Info](fr/info/gar.info) | Réussie, makeinfo | Ouverture dans GNU Info ; Top, menus et renvoi interne suivis |
| EN | [GNU Info](en/info/gar.info) | Réussie, makeinfo | Ouverture dans GNU Info ; Top, menus et renvoi interne suivis |

Les pages man de chaque commande sont dans le même dossier que `gar.1`.
Le `.texi` voisin du `.info` est un intermédiaire généré, pas une source éditoriale.
Les ressources nécessaires au HTML sont locales ; ses liens externes restent facultatifs.
Pour lire hors ligne, télécharger le dossier HTML entier, pas seulement `index.html`.

## Distinguer les preuves

- Les 56 XML sont bien formés et valides contre les XSD officiels OASIS DITA 1.3.
- Le ZIP officiel et les fichiers de grammaire chargés sont vérifiés par empreinte ; la validation n’utilise pas le réseau.
- Les 41 tests légers du générateur utilisent des outils simulés ; ils ne prouvent pas les rendus réels.
- Un scénario distinct a exécuté les douze commandes réelles sur des ateliers fictifs, avec leurs rapports et refus.
- La commande de publication réelle a produit les huit sorties dans un dossier neuf, avec des entrées inchangées.
- L’outil DITA-OT 4.4.2 utilise Apache FOP 2.11 ; GNU makeinfo/Info 7.1 et groff 1.23.0 fonctionnent sous WSL Ubuntu.
- La publication n’appelle pas LaTeX. Les cinq fichiers protégés de l’article scientifique restent identiques.

Les commandes, tableaux et références utiles des anciens manuels ont été conservés dans DITA.
Les anciens essais TeX restent archivés localement ; leur chaîne a été retirée du manuel logiciel.
Les moteurs, seuils et données scientifiques n’ont pas été modifiés par cette migration.

## Conserver les limites

Le lecteur PDF Chrome a été ouvert. Les renvois PDF ont aussi été résolus et vérifiés dans leur structure.
Leur activation interactive reste à tester : l’outil de contrôle du lecteur était indisponible.
Les PDF ne sont pas balisés ; aucune conformité PDF/UA n’est annoncée.
Certains en-têtes peuvent nommer le sujet suivant sur une page qui poursuit le précédent.
Les titres dans le contenu et le sommaire permettent de retrouver la bonne commande.

Quatorze pages man sur 26 produisent un avertissement `cannot adjust line`, lié aux liens longs.
Leur rendu aboutit ; conserver ces avertissements et élargir le terminal si nécessaire.
Les essais HTML restent partiels ; ils ne remplacent pas un audit WCAG complet ou un essai débutant.
La revue formelle ISO/IEC/IEEE 26514:2022 et l’essai avec le public restent ouverts.
Le niveau de lecture dès 10 ans accompagné reste un objectif distinct du critère WCAG 3.1.5 AAA.

Les [règles de rédaction](../REDACTION-ACCESSIBLE.md) s’appliquent à toute nouvelle section et à ses deux langues.
Elles associent langage clair, vocabulaire expliqué, étapes courtes, images décrites et vérifications explicites.
