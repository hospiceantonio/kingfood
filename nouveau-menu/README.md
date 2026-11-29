# Nouveau menu KING FOOD (projet, version 4)

Le nouveau menu du restaurant, mis en page comme l'ancien menu imprimé : A3 paysage,
quatre pages de quatre colonnes, cartouches jaunes, plats numérotés, descriptions en rouge.

État au 29 novembre 2026 : 26 rubriques, 286 plats. 344 prix sont imprimés ; 6 restent à
recevoir (trois pizzas de l'ancien menu que le restaurant garde).

## Sources

- **Le document Word de la version 2, rempli par le restaurant** (reçu le 29 novembre 2026).
  Il fait foi : rubriques, plats, descriptions et prix sont ceux de ses tableaux. Le
  restaurant y a inscrit tous ses prix, ajouté 19 plats, retiré une rubrique et 10 autres
  plats, corrigé des descriptions et répondu à une partie des questions.
- Deux feuilles manuscrites du 29 novembre : « Nos plats africains » (30 plats avec leurs
  prix) et « Nos accompagnements » ; un message : « portion tous les accompagnements : 2000 ».
- Pour mémoire, les sources de la version 2 : 17 feuilles manuscrites (24 et 26 novembre) et
  deux captures d'écran d'un menu noir et or (chawarmas et burgers).

## Fichiers

| Fichier | Rôle |
|---|---|
| `KING-FOOD-nouveau-menu-v4.pdf` | **Le document à envoyer au restaurant** (5 pages A3). Pages 1 à 4 : le menu avec ses prix. Page 5 : mode d'emploi, ce qui a été fait, et 10 points à confirmer avec cases à cocher et lignes de réponse. Les cases se remplissent à l'écran (champs de saisie) ou à la main après impression. |
| `KING-FOOD-nouveau-menu-v4.docx` | **Le même contenu en Word** (A4, 19 pages), pour que le restaurant le modifie : le menu dans des tableaux simples, prix déjà inscrits, tout est modifiable. Les cases jaunes attendent une réponse : les 6 prix manquants et les 10 points à confirmer. |
| `nouveau-menu.txt` | Le contenu : une ligne par plat, `Nom \| Description \| Prix`. C'est ici qu'on corrige un plat ou un prix. Les rubriques y sont dans l'ordre de lecture du menu. |
| `outils/composer.py` | Met en page `nouveau-menu.txt` ; la répartition des rubriques par colonne est dans `PLAN`. |
| `outils/questions.py` | Le texte de la page 5. Les numéros de plats cités sont retrouvés par leur nom. |
| `outils/mesurer.js` | Mesure la hauteur de chaque rubrique, pour répartir les colonnes dans `PLAN`. |
| `outils/rendre.js` | Rend la page en PDF, refuse une colonne qui déborde et relève la position des cases à remplir. |
| `outils/champs.py` | Pose un champ de saisie sur chaque case : prix manquants, réponses, cases à cocher. |
| `outils/word.py`, `outils/word.js` | Version Word : `word.py` prépare le contenu (menu et points à confirmer) en JSON, `word.js` fabrique le `.docx` avec la bibliothèque `docx`. |
| `polices-menu.css` | Polices embarquées (Amatic SC, Cabin, Sacramento, Montserrat — licence OFL). |

## Régénérer le PDF

```
pip install pymupdf            # Playwright (Chromium) doit aussi être installé
python3 outils/composer.py     # --sans-questions : le menu seul (4 pages)
node outils/rendre.js menu-a-completer.html brouillon.pdf champs.json apercus
python3 outils/champs.py brouillon.pdf champs.json KING-FOOD-nouveau-menu-v4.pdf
```

## Régénérer le document Word

```
npm install -g docx            # si la bibliothèque n'est pas déjà installée
(cd outils && python3 word.py ../word-modele.json)
node outils/word.js word-modele.json KING-FOOD-nouveau-menu-v4.docx
```

Les cases sont de simples cellules de tableau, sans champ de formulaire : le document se
remplit dans Word sur ordinateur ou téléphone, ou à la main une fois imprimé. Au retour,
relire les tableaux par le nom des plats : le restaurant ajoute et retire des lignes, et ne
tient pas les numéros à jour.

`composer.py` annonce le nombre de prix imprimés et de prix à recevoir. `rendre.js` écrit
aussi une image de chaque page dans `apercus/`, pour relire.

Après avoir ajouté ou retiré des plats, vérifier la répartition des colonnes :

```
python3 outils/composer.py --mesure && node outils/mesurer.js menu-a-completer.html
```

puis ajuster `PLAN` dans `composer.py`, et garder les rubriques de `nouveau-menu.txt` dans
le même ordre. Le script refuse un `PLAN` qui oublie un plat ou dont les numéros ne se
suivent pas dans l'ordre de lecture.

## Format de `nouveau-menu.txt`

```
## Burgers | @Sandwich / Assiette              ← rubrique à deux colonnes de prix
Chicken burger | viande chicken, choux, laitue | 4000 / 4500
Pêcheur | fromages, tomate, thon |             ← prix vides : cases à remplir

## Chawarmas | Cornichon au choix.             ← note affichée sous le titre
Chawarma poulet | choux, frites, crème d'ail | 2500

## Nos plats africains
Dakouin | | @300 g / 500 g | 6000 / 8500       ← deux prix pour ce seul plat
```

Les plats sont numérotés automatiquement dans l'ordre du fichier. Les champs du PDF portent
le nom de la rubrique et du plat (`prix__pizzas__pecheur__grande`), pas son numéro.

## Ce que le restaurant a changé dans son document Word

- Retiré : la rubrique « Petit déjeuner oriental » (5 plats), « Salade tiède de gambas à
  l'ananas », « Gambas sautées à l'ail », « Pintade braisée », « Hawaï burger », et les six
  plats africains des « Nouveautés du chef », qui reviennent par les feuilles manuscrites
  (sauf « Poissons frits + attiéké », absent des feuilles).
- Ajouté : Panini chicken avocat, quatre sandwichs, Chawarma poulet machine, Chawarma XXL,
  deux arayes, Crispy burger, trois plats de spaghetti, Chawarma poulet sur planche, Émincé
  de langue sauce crème, Brochette de langue, Riz frit au poulet, Crêpe au choix, Gaufre à
  la glace.
- Poulets : une ligne « complet » et une ligne « demi » par poulet (8500 et 5500 F).
- Réponses aux questions : les neuf noms peu lisibles sont bien lus ; pizza « Chef »
  renommée « Milano » ; mozzarella sur la pizza Fruits de mer ; pizzas en deux tailles ;
  Zinger burger gardé ; pizzas Pêcheur, Italienne et 4 Saisons gardées, Love et Surprise
  supprimées ; description du poulet strogonof.

Retouches faites en reprenant le document : orthographe des noms ajoutés (« chiken »,
« bolo », « arabiata », « kitkate »…), « Philadelphia » et « Poulet piquant » écrits
« Sandwich Philadelphia » et « Sandwich poulet piquant », ordre « Complet / Demi » identique
pour tous les poulets. Le script de reprise a comparé les 307 cellules de prix du document
aux prix de `nouveau-menu.txt` : identiques.

## Points à confirmer par le restaurant

Ils sont posés page 5 du PDF, dans `outils/questions.py` : plats retirés, prix du bol de
frites (5000 F), nom « Riz frit au poulet », description du poulet strogonof, « Crevettes
sautées à l'ail » présent deux fois à deux prix, composition et prix des trois pizzas
gardées, six burgers sans composition, libellés « Demi / Entier » de trois plats africains,
feuille annoncée avant les viandes rouges, mise à jour du menu en ligne.

## Historique

- Version 2 (27 novembre) : le document à remplir. `KING-FOOD-nouveau-menu-v2-a-completer.docx`
  est le document Word envoyé au restaurant, celui qu'il a rempli ;
  `KING-FOOD-nouveau-menu-v2-prix-a-completer.pdf` est le même contenu en PDF.
- Version 3 (29 novembre) : préparée d'après des photos, puis annulée (commit 12f51b3) quand
  le restaurant a choisi de renvoyer le document Word.

Ce dossier est un document de travail : il n'est pas publié sur le site du menu. Une fois
le menu validé, le contenu sera repris dans `menu.json` (le menu en ligne ouvert par le
code QR).
