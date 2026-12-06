# Nouveau menu KING FOOD (version 5)

Le nouveau menu du restaurant, dans la présentation de l'ancien menu imprimé : cartouches
jaunes, plats numérotés, descriptions en rouge. Deux mises en page du même contenu :

- **un livret A4 de 12 pages**, le « menu livre » : couverture, sommaire, neuf pages de menu,
  et un message aux clients au dos. C'est la proposition retenue pour l'impression ;
- une version A3 paysage de 4 pages, comme l'ancien menu.

État au 6 décembre 2026 : 26 rubriques, 284 plats, 348 prix, tous inscrits. Il ne reste
aucune case vide.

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
| `KING-FOOD-nouveau-menu-v5.pdf` | Le menu en 4 pages A3, avec la mention « épreuve à valider avant impression » en pied de page. |
| `nouveau-menu.txt` | Le contenu : une ligne par plat, `Nom \| Description \| Prix`. C'est ici qu'on corrige un plat ou un prix. Les rubriques y sont dans l'ordre de lecture du menu. |
| `outils/composer.py` | Met en page `nouveau-menu.txt` ; la répartition des rubriques par colonne est dans `PLAN`, la mention de pied de page dans `MENTION`. |
| `outils/livre.py` | Compose le livret A4 : couverture, sommaire, menu sur deux colonnes par page (son propre `PLAN`), dos. Reprend la lecture et la mise en forme des plats de `composer.py`. Les coordonnées du restaurant et le message aux clients sont en tête du fichier. |
| `outils/en-ligne.py` | Écrit `menu.json` (à la racine du dépôt), le menu en ligne ouvert par le code QR, à partir de `nouveau-menu.txt` : une catégorie par rubrique, un article par plat, avec le même numéro que sur le menu imprimé. |
| `outils/mesurer.js` | Mesure la hauteur de chaque rubrique, pour répartir les colonnes dans `PLAN`. |
| `outils/rendre.js` | Rend la page en PDF et refuse une colonne qui déborde. |
| `polices-menu.css` | Polices embarquées (Amatic SC, Cabin, Sacramento, Montserrat — licence OFL). |
| `logo-kingfood.svg` | Le logo en tracé vectoriel, utilisé par les deux mises en page : il reste net à toutes les tailles. |
| `outils/vectoriser-logo.py` | Refait `logo-kingfood.svg` à partir de `qr/logo-hd.png` (600 px) et contrôle que le tracé est fidèle à l'original. À relancer seulement si le logo change. |

## Le livret A4

| Page | Contenu |
|---|---|
| 1 | Couverture : logo, nom, devise, « Le menu », les deux adresses et leurs téléphones, horaires, livraison, réseaux. |
| 2 | Sommaire : les 26 rubriques par familles, avec leur page ; rappel des prix en francs CFA et de la commande par numéro. |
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

À faire confirmer : le message aux clients (une proposition) et l'attribution des numéros
de téléphone à chaque adresse (reprise du courrier à en-tête). Le code QR du dos conduit au
menu en ligne, mis à jour avec le même contenu.

## Régénérer le PDF A3

```
python3 outils/composer.py     # Playwright (Chromium) doit être installé pour l'étape suivante
node outils/rendre.js menu.html KING-FOOD-nouveau-menu-v5.pdf champs.json apercus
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

Les plats sont numérotés automatiquement dans l'ordre du fichier. Un prix laissé vide
donnerait une case vide dans le PDF.

## Vérifications faites sur la version 5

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

## Menu en ligne

Le menu en ligne (`menu.json`, ouvert par le code QR) a été mis à jour le 6 décembre 2026 avec
le contenu de la version 5 : mêmes 284 plats, mêmes numéros, mêmes prix.

```
python3 outils/en-ligne.py --date 2026-12-06    # écrit ../menu.json
```

Le site se publie depuis la branche `main` : c'est là que `menu.json` doit arriver. Ce dossier
`nouveau-menu/` est un document de travail, exclu de la publication.
