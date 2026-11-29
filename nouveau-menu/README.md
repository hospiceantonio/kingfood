# Nouveau menu KING FOOD (projet, version 3)

Le nouveau menu du restaurant, mis en page comme l'ancien menu imprimé : A3 paysage,
quatre pages de quatre colonnes, cartouches jaunes, plats numérotés, descriptions en rouge.

État au 29 novembre 2026 : 27 rubriques, 289 plats. 124 prix sont imprimés ; 222 restent
à recevoir du restaurant et apparaissent comme des cases vides.

## Ce que le restaurant a envoyé

- 24 novembre 2026 — 7 feuilles manuscrites : petits déjeuners, entrées, sandwichs, pâtes,
  fruits de mer, viandes, brochettes, nouveautés du chef, menu enfants ;
- 26 novembre 2026 — 10 feuilles manuscrites : pizzas, cocktails, jus, boissons, glaces,
  crêpes, gaufres, gâteaux, boissons chaudes, chicha ;
- 26 novembre 2026 — 2 captures d'écran d'un menu noir et or : chawarmas et burgers (la
  capture des burgers est coupée à droite). Leurs prix ne sont pas repris : le restaurant
  inscrit lui-même ses prix à jour ;
- 29 novembre 2026 — le retour sur la version 2 :
  - les pages 11 à 14 du document Word, imprimées et remplies à la main : prix des glaces,
    cocktails, jus, boissons chaudes, boissons et chicha (plats n° 168 à 248 de la version 2),
    et deux compositions corrigées (Diablo, Tonino) ;
  - une feuille manuscrite « Nos plats africains », avec ses prix ;
  - une liste d'ajouts par message : sandwichs, chawarmas, pâtes, menu enfants, viandes,
    crêpe, gaufre, et « portion tous les accompagnements : 2000 ».

Pas encore reçu : les pages 2 à 10 du document Word (prix des plats n° 1 à 167 de la
version 2 : des petits déjeuners aux gâteaux) et les pages 15 à 22 (réponses aux questions).

## Fichiers

| Fichier | Rôle |
|---|---|
| `KING-FOOD-nouveau-menu-v3.pdf` | **Le menu à jour** (4 pages A3). Un prix reçu est imprimé ; un prix manquant laisse une case vide, qui se remplit à l'écran (champ de saisie) ou à la main après impression. |
| `nouveau-menu.txt` | Le contenu : une ligne par plat, `Nom \| Description \| Prix`. C'est ici qu'on corrige un plat ou qu'on saisit les prix. Les rubriques y sont dans l'ordre de lecture du menu. |
| `outils/composer.py` | Met en page `nouveau-menu.txt` ; la répartition des rubriques par colonne est dans `PLAN`. |
| `outils/mesurer.js` | Mesure la hauteur de chaque rubrique, pour répartir les colonnes dans `PLAN`. |
| `outils/rendre.js` | Rend la page en PDF, refuse une colonne qui déborde et relève la position des cases vides. |
| `outils/champs.py` | Pose un champ de saisie sur chaque case vide. |
| `polices-menu.css` | Polices embarquées (Amatic SC, Cabin, Sacramento, Montserrat — licence OFL). |

## Régénérer le menu

```
pip install pymupdf            # Playwright (Chromium) doit aussi être installé
python3 outils/composer.py
node outils/rendre.js menu-a-completer.html brouillon.pdf champs.json apercus
python3 outils/champs.py brouillon.pdf champs.json KING-FOOD-nouveau-menu-v3.pdf
```

`composer.py` annonce le nombre de prix imprimés et de prix à recevoir. `rendre.js` écrit
aussi une image de chaque page dans `apercus/`, pour relire.

Après avoir ajouté ou retiré des plats, vérifier la répartition des colonnes :

```
python3 outils/composer.py --mesure && node outils/mesurer.js menu-a-completer.html
```

puis ajuster `PLAN` dans `composer.py`, et remettre les rubriques de `nouveau-menu.txt` dans
le même ordre. Le script refuse un `PLAN` qui oublie un plat ou dont les numéros ne se
suivent pas dans l'ordre de lecture.

## Format de `nouveau-menu.txt`

```
## Burgers | @Sandwich / Assiette              ← rubrique à deux colonnes de prix
Fish burger | laitue, tomate, poisson |        ← prix vides : deux cases vides
Chicken burger | viande chicken, choux, laitue | 3500 / 4000   ← prix connus : imprimés

## Chawarmas | Cornichon au choix.             ← note affichée sous le titre
Chawarma poulet | choux, frites, crème d'ail |

## Nos plats africains
Dakouin | | @300 g / 500 g | 6000 / 8500       ← deux prix pour ce seul plat
Poulet kédjénou | poulet, sauce tomate |       ← prix pas encore reçu
```

Les champs du PDF portent le nom de la rubrique et du plat (`prix__pizzas__reine__grande`),
pas son numéro : un PDF rempli reste lisible même si la numérotation change ensuite.

Les plats sont numérotés automatiquement dans l'ordre du fichier : les numéros de la
version 3 ne sont donc plus ceux de la version 2 (41 plats ajoutés, rubriques déplacées).
Pour reporter un prix écrit sur le document Word de la version 2, se fier au nom du plat.

## À faire confirmer par le restaurant

- Trois prix raturés sur les photos : Monaco (lu 4000), Laluna (lu 2000), Chocolat chaud (lu 2000).
- Poulet yassa : deux prix, 5500 et 8500, sans libellé. « Demi / Complet » est une supposition.
- Prix manquants parmi les nouveautés : Poulet kédjénou, Poulet à la machine (complet, demi),
  Poulet braisé (demi, complet).
- Doublons possibles :
  - « Nouveautés du chef » et « Nos plats africains » : Dakouin, Monyo, Sauce aux poissons
    frais, Poulet yassa ;
  - « Brochettes & grillades » : « Poulet à la machine » et « Poulet chair à la machine
    (télévisé) » ; « Poulet braisé », « Poulet braisé à l'ail » et « Demi-poulet chair braisé
    au charbon » ; « Pintade braisée » et « Pintade braisée BBQ » (plats africains).
- Accompagnements : la liste imprimée est celle de l'ancien menu.
- « Chawarma poulet tablié » (menu enfants) : orthographe du mot « tablié ».
- Les 16 questions de la version 2, sauf la description du poulet strogonof (corrigée) et
  les rubriques absentes de l'ancien menu (plats africains et accompagnements reçus).

## Version 2 : le document à remplir (27 novembre 2026)

Ces deux fichiers sont conservés tels qu'ils ont été envoyés au restaurant, qui remplit la
version Word sur papier :

- `KING-FOOD-nouveau-menu-v2-a-completer.docx` — A4, 22 pages : 248 plats, 300 cases de
  prix, 16 questions et 5 suggestions ;
- `KING-FOOD-nouveau-menu-v2-prix-a-completer.pdf` — A3, 6 pages : le même contenu avec des
  champs de saisie.

Les outils qui les ont fabriqués restent dans `outils/` pour mémoire : `questions.py`
(pages de questions du PDF), `word.py` et `word.js` (document Word).
Ils décrivent le questionnaire de la version 2 : ne pas les relancer pour remplacer ces deux
fichiers, car `nouveau-menu.txt` a changé depuis et `composer.py` ne compose plus les pages
de questions.

Ce dossier est un document de travail : il n'est pas publié sur le site du menu. Une fois
les prix validés, le contenu sera repris dans `menu.json` (le menu en ligne ouvert par le
code QR).
