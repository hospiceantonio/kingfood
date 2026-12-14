# Nouveau menu KING FOOD (version 6)

Le nouveau menu du restaurant, dans la présentation de l'ancien menu imprimé : cartouches
jaunes, plats numérotés, descriptions en rouge. Deux mises en page du même contenu :

- **un livret A4 de 12 pages**, le « menu livre » : couverture, sommaire, neuf pages de menu,
  et un message aux clients au dos. C'est la proposition retenue pour l'impression ;
- une version A3 paysage de 4 pages, comme l'ancien menu.

État au 6 décembre 2026 : 26 rubriques, 284 plats, 348 prix, tous inscrits. Il ne reste
aucune case vide.

## Numéros

Chaque prix a son numéro : 348 numéros pour 284 plats.

- Un plat à un seul prix porte son numéro devant son nom : « 12 - Nom ..... prix ».
- Un plat vendu en plusieurs formats a **un numéro par format**, en pastille jaune sous
  chaque prix ; son nom ne porte alors pas de numéro. 64 plats sont dans ce cas :
  - les 16 burgers (sandwich, assiette) ;
  - les 35 pizzas (petite, grande) ;
  - les 6 poulets des grillades (complet, demi) ;
  - Dakouin et Monyo aux poissons (300 g, 500 g) ;
  - Poulet yassa et les trois kédjénous (demi, entier) ;
  - Salade de fruits (grande, petite).
- Les numéros se suivent dans l'ordre de lecture, et dans l'ordre des formats pour un même
  plat : Burger végétarien, 65 en sandwich et 66 en assiette.

Les plats que le restaurant a déjà inscrits sur deux lignes (part de gâteau petite ou grande,
boule de glace en bol ou en cornet, yaourt, eau…) avaient déjà un numéro par ligne.

## Adresse

Le menu ne mentionne plus que le restaurant d'Aïbatin (carrefour BOA) et ses deux numéros de
téléphone. L'adresse d'Akpakpa et ses numéros ont été retirés de la couverture, du message
aux clients et du dos, à la demande du restaurant. `ADRESSES`, en tête de `outils/livre.py`,
accepte une ou plusieurs adresses : la couverture et le dos s'adaptent.

## Source

Le document Word du restaurant, corrigé et reçu le 6 décembre 2026, fait foi : rubriques,
plats, descriptions et prix sont ceux de ses tableaux, plats africains et accompagnements
compris. C'est le document à remplir de la version 2, que le restaurant a rempli (29 novembre)
puis corrigé (6 décembre).

Retouches faites en le reprenant :

- orthographe des noms et des descriptions (« chiken », « bolo », « arabiata », « mozza »,
  « champion » pour champignon…) ;
- description placée sous le nom du plat quand le restaurant l'a écrite entre parenthèses
  à la suite du nom ;
- « Philadelphia » et « Poulet piquant » écrits « Sandwich Philadelphia » et « Sandwich
  poulet piquant » ;
- lignes « complet » et « demi », « 300 g » et « 500 g », « demi » et « entier » réunies sous
  un même plat ;
- réponses du restaurant aux questions du document : pizza « Chef » renommée « Milano »,
  mozzarella sur la pizza Fruits de mer, description du poulet strogonof.

## Fichiers

| Fichier | Rôle |
|---|---|
| `KING-FOOD-menu-livret-A4.pdf` | **Le menu livre**, 12 pages A4 portrait, dans l'ordre de lecture. |
| `KING-FOOD-nouveau-menu-v6.pdf` | Le menu en 4 pages A3, avec la mention « épreuve à valider avant impression » en pied de page. |
| `nouveau-menu.txt` | Le contenu : une ligne par plat, `Nom \| Description \| Prix`. C'est ici qu'on corrige un plat ou un prix. Les rubriques y sont dans l'ordre de lecture du menu. |
| `outils/composer.py` | Met en page `nouveau-menu.txt` ; la répartition des rubriques par colonne est dans `PLAN`, la mention de pied de page dans `MENTION`. |
| `outils/livre.py` | Compose le livret A4 : couverture, sommaire, menu sur deux colonnes par page (son propre `PLAN`), dos. Reprend la lecture et la mise en forme des plats de `composer.py`. Les coordonnées du restaurant et le message aux clients sont en tête du fichier. |
| `outils/en-ligne.py` | Écrit `menu.json` (à la racine du dépôt), le menu en ligne ouvert par le code QR, à partir de `nouveau-menu.txt` : une catégorie par rubrique, un article par plat, avec les mêmes numéros que sur le menu imprimé (« 65-66 » pour un plat à deux formats). |
| `KING-FOOD-articles-L-ADDITION.xlsx` | La liste des articles à importer dans le logiciel de caisse « L'ADDITION » : un article par numéro du menu. |
| `outils/articles-addition.py` | Écrit ce fichier Excel à partir de `nouveau-menu.txt`. Les désignations qui s'écartent du nom imprimé sont en tête du fichier (`PREFIXE`, `DESIGNATION`). |
| `outils/mesurer.js` | Mesure la hauteur de chaque rubrique, pour répartir les colonnes dans `PLAN`. |
| `outils/rendre.js` | Rend la page en PDF et refuse une colonne qui déborde. |
| `polices-menu.css` | Polices embarquées (Amatic SC, Cabin, Sacramento, Montserrat — licence OFL). |
| `logo-kingfood.svg` | Le logo en tracé vectoriel, utilisé par les deux mises en page : il reste net à toutes les tailles. |
| `outils/vectoriser-logo.py` | Refait `logo-kingfood.svg` à partir de `qr/logo-hd.png` (600 px) et contrôle que le tracé est fidèle à l'original. À relancer seulement si le logo change. |

## Le livret A4

| Page | Contenu |
|---|---|
| 1 | Couverture : logo, nom, devise, « Le menu », l'adresse et ses téléphones, horaires, livraison, réseaux. |
| 2 | Sommaire : les 26 rubriques par familles, avec leur page ; rappel des prix en francs CFA, de la commande par numéro et du numéro par format. |
| 3 à 11 | Le menu, deux colonnes par page : mêmes plats, mêmes numéros et mêmes prix que la version A3. |
| 12 | Dos : « Un mot pour vous », un message aux clients ; en pied, le code QR du menu en ligne et les coordonnées. |

Douze pages, un multiple de quatre : le livret peut être **agrafé au pli** (trois feuilles A3
pliées, imposition faite par l'imprimeur) ou **relié en spirale** (six feuilles A4 recto verso).
La marge côté reliure fait 15 mm pour laisser la place à la spirale. Aucun fond ne va
jusqu'au bord de la page : il n'y a pas besoin de fonds perdus.

```
python3 outils/livre.py
node outils/rendre.js livre.html KING-FOOD-menu-livret-A4.pdf champs.json apercus-livre
python3 outils/livre.py --mesure && node outils/mesurer.js livre.html   # pour répartir les colonnes
```

### Qualité d'impression

Les deux PDF sont entièrement vectoriels : textes, logo, code QR, illustrations et semis de
points sont des tracés, sans aucune image en pixels. Ils restent nets quelle que soit la
résolution de la presse ou la taille du tirage. Les polices sont incorporées au fichier.

- Le logo vient de `logo-kingfood.svg`, et non du PNG de 600 px : sur la couverture
  (84 mm de large), le PNG ne faisait que 182 points par pouce.
- Les semis de points sont des cercles SVG (`semis()` dans `composer.py`) : un dégradé CSS
  répété serait converti en image par Chromium.
- Le code QR du dos est `qr/qr-carte-simple.svg`.
- Les couleurs sont en RVB. L'imprimeur fait la conversion en CMJN avec le profil de sa
  machine ; s'il exige un fichier CMJN ou PDF/X, le convertir avec le profil qu'il indique.

À faire confirmer : le message aux clients (une proposition) et les deux numéros de téléphone
gardés pour Aïbatin (attribution reprise du courrier à en-tête). Le code QR du dos conduit au
menu en ligne.

## Régénérer le PDF A3

```
python3 outils/composer.py     # Playwright (Chromium) doit être installé pour l'étape suivante
node outils/rendre.js menu.html KING-FOOD-nouveau-menu-v6.pdf champs.json apercus
```

`composer.py` annonce le nombre de plats et de prix. `rendre.js` écrit aussi une image de
chaque page dans `apercus/`, pour relire.

Après avoir ajouté ou retiré des plats, vérifier la répartition des colonnes :

```
python3 outils/composer.py --mesure && node outils/mesurer.js menu.html
```

puis ajuster `PLAN` dans `composer.py`, et garder les rubriques de `nouveau-menu.txt` dans
le même ordre. Le script refuse un `PLAN` qui oublie un plat ou dont les numéros ne se
suivent pas dans l'ordre de lecture.

## Format de `nouveau-menu.txt`

```
## Burgers | @Sandwich / Assiette              ← rubrique à deux colonnes de prix
Chicken burger | viande chicken, choux, laitue | 4000 / 4500

## Chawarmas | Cornichon au choix.             ← note affichée sous le titre
Chawarma poulet | choux, frites, crème d'ail | 2500

## Nos plats africains
Dakouin | | @300 g / 500 g | 6000 / 8500       ← deux prix pour ce seul plat
```

Les numéros sont attribués automatiquement dans l'ordre du fichier : un par plat, et un par
format pour un plat qui en a plusieurs. Ajouter ou retirer un plat décale donc les numéros
suivants. Un prix laissé vide donnerait une case vide dans le PDF.

## Vérifications faites sur la version 6

- Numéros : les pages composées, relues plat par plat, donnent pour chacun des 284 plats le
  nom, la description, les formats, les prix et les numéros attendus d'après
  `nouveau-menu.txt`, relu séparément. Les 348 numéros vont de 1 à 348, sans trou ni doublon.
- Chacune des 128 pastilles est sous son prix : même bord droit, 0,5 mm en dessous.
- Dans les deux PDF : 128 pastilles et 220 numéros de plat, soit 348 ; aucune mention
  d'Akpakpa, de son adresse ni de ses deux numéros de téléphone ; aucune image en pixels.

Contenu, vérifié sur la version 5 et inchangé depuis :

- Les 348 cellules de prix du document Word, lues directement dans ses tableaux, sont
  identiques aux 348 prix de `nouveau-menu.txt` (même liste, somme 1 798 200).
- Les 284 plats du document s'y retrouvent, sans écart de prix, de description ni de format.
- Dans le PDF : les 284 plats sont présents avec leur numéro, dans l'ordre de lecture ;
  chaque prix et chaque description suit son plat ; aucune colonne ne déborde ; polices
  embarquées.
- Cohérence : dans chaque paire de prix, le plus petit format est le moins cher ; un seul
  plat porte deux fois le même nom (voir ci-dessous).

## Points à faire confirmer avant l'impression

- « Aria bulles » (menu enfants, 3000 F) : nom repris tel quel, non reconnu.
- Poulet strogonof : le document donne deux descriptions. Retenue : « poulet en cubes, maïs
  doux, champignon, crème fraîche ». L'autre : « poulet, champignon, sauce aux poivres verts ».
- Chawarma poulet + fromage à 3500 F : le fromage ajoute 1000 F, contre 500 F pour les cinq
  autres chawarmas au fromage.
- « Jus mixte » (2000 F) est une ligne de la rubrique « Jus nature », et aussi le titre de
  la rubrique suivante.
- « Crevettes sautées à l'ail » figure deux fois : en entrée chaude (6000 F) et dans les
  grillades (6500 F).
- Six burgers n'ont pas de composition.
- Le restaurant avait annoncé une feuille manquante avant les viandes rouges ; elle n'a pas
  été reçue.

## Historique

- Version 2 (27 novembre) : le document à remplir. `KING-FOOD-nouveau-menu-v2-a-completer.docx`
  est le document Word envoyé au restaurant, celui qu'il a rempli puis corrigé ;
  `KING-FOOD-nouveau-menu-v2-prix-a-completer.pdf` est le même contenu en PDF.
- Version 3 (29 novembre) : préparée d'après des photos, puis annulée.
- Version 4 (29 novembre) : d'après le document Word rempli, avec une page de points à
  confirmer et une version Word. Le restaurant a préféré corriger son propre document.
- Version 5 (6 décembre) : d'après le document Word corrigé. Les outils des documents à
  remplir (`questions.py`, `champs.py`, `word.py`, `word.js`) sont dans l'historique du dépôt.
- Version 6 (6 décembre) : un numéro par format, et retrait de l'adresse d'Akpakpa. Même
  contenu que la version 5 ; les numéros changent à partir des burgers.

## Menu en ligne

Le menu en ligne (`menu.json`, ouvert par le code QR) a été mis à jour le 6 décembre 2026 avec
le contenu de la version 6 : mêmes 284 plats, mêmes prix, mêmes 348 numéros que le menu
imprimé.

- Un plat à plusieurs formats y porte ses numéros sous la forme « 65-66 », et ses prix sous
  la forme « 2500 F / 3500 F », dans le même ordre. La note de la rubrique (burgers, pizzas)
  ou la description du plat (« complet / demi ») donne cet ordre.
- La recherche trouve le plat par l'un ou l'autre de ses numéros.
- Le pied de page, la description de la page et l'outil d'import ne mentionnent plus
  Akpakpa. L'affiche du code QR (`qr/qr-affiche-a4.pdf`) non plus.

```
python3 outils/en-ligne.py --date 2026-12-06    # écrit ../menu.json
```

Le site se publie depuis la branche `main` : c'est là que `menu.json` doit arriver. Ce dossier
`nouveau-menu/` est un document de travail, exclu de la publication.

## Articles pour le logiciel L'ADDITION

`KING-FOOD-articles-L-ADDITION.xlsx` prépare l'installation du logiciel de caisse
« L'ADDITION » au restaurant. Il reprend la version 6 du menu : 348 articles dans 26 familles.

- Feuille **Articles**, celle qu'on importe : `Code`, `Désignation`, `Famille`,
  `Prix de vente`, `Description`. Une ligne d'en-tête, puis une ligne par article. Aucune
  cellule fusionnée, aucune formule, aucune ligne de total ; codes et prix sont des nombres
  entiers.
- Le **code** est le numéro imprimé sur le menu. Un plat à plusieurs formats donne donc un
  article par format : « Burger végétarien (sandwich) » est le 65, « Burger végétarien
  (assiette) » le 66.
- La **famille** est le titre de la rubrique ; la **description** est la composition écrite sur
  le menu (colonne facultative).
- Feuille **Familles** : les 26 familles dans l'ordre du menu, avec leur nombre d'articles et
  leurs codes. Feuille **Notes** : la source et les désignations qui s'écartent du menu.

Une désignation se lit seule sur un ticket, sans le titre de sa rubrique. Dix noms et une
famille sont donc complétés :

- les 70 pizzas sont précédées de « Pizza » : « Pizza Californienne (petite) » ;
- les six jus de « Jus nature » : « Pastèque » devient « Jus de pastèque » ;
- « La portion » devient « Accompagnement (la portion) » ;
- « Boisson » devient « Boisson (Coca-Cola, Fanta, Sprite, Pepsi) » ;
- « Crevettes sautées à l'ail », présent dans deux rubriques à deux prix, devient
  « … (entrée) » pour le 22 et « … (grillade) » pour le 195.

Le modèle d'import exact du logiciel n'était pas disponible quand ce fichier a été préparé :
l'ordre et le nom des colonnes sont à ajuster à ce modèle. Le groupe de taxation e-MECeF, la
TVA, l'imprimante de préparation et le stock ne sont pas renseignés.

```
python3 outils/articles-addition.py    # écrit KING-FOOD-articles-L-ADDITION.xlsx
```

Les feuilles Familles et Notes contiennent quelques formules de comptage : Excel les calcule
à l'ouverture.
