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
| `KING-FOOD-nouveau-menu-v3.pdf` | **Le document à envoyer au restaurant** (5 pages A3). Pages 1 à 4 : le menu à jour ; un prix reçu est imprimé, un prix manquant laisse une case vide. Page 5 : mode d'emploi et 12 points à confirmer, avec cases à cocher et lignes de réponse. Toutes les cases se remplissent à l'écran (champs de saisie) ou à la main après impression. |
| `nouveau-menu.txt` | Le contenu : une ligne par plat, `Nom \| Description \| Prix`. C'est ici qu'on corrige un plat ou qu'on saisit les prix. Les rubriques y sont dans l'ordre de lecture du menu. |
| `outils/composer.py` | Met en page `nouveau-menu.txt` ; la répartition des rubriques par colonne est dans `PLAN`. |
| `outils/questions.py` | Le texte de la page 5. Les numéros de plats cités sont retrouvés par leur nom. |
| `outils/mesurer.js` | Mesure la hauteur de chaque rubrique, pour répartir les colonnes dans `PLAN`. |
| `outils/rendre.js` | Rend la page en PDF, refuse une colonne qui déborde et relève la position des cases vides. |
| `outils/champs.py` | Pose un champ de saisie sur chaque case : prix manquants, réponses, cases à cocher. |
| `polices-menu.css` | Polices embarquées (Amatic SC, Cabin, Sacramento, Montserrat — licence OFL). |

## Régénérer le menu

```
pip install pymupdf            # Playwright (Chromium) doit aussi être installé
python3 outils/composer.py     # --sans-questions : le menu seul (4 pages)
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

## Points à confirmer par le restaurant

Ils sont posés page 5 du PDF, dans `outils/questions.py` :

- envoi du 29 novembre : trois prix raturés sur les photos (Monaco, Laluna, Chocolat chaud),
  les deux prix du poulet yassa (« Demi / Complet » est une supposition), trois plats ajoutés
  sans prix, la liste des accompagnements (reprise de l'ancien menu), quatre noms dont
  l'orthographe a été retouchée ;
- plats en double : quatre plats présents dans « Nouveautés du chef » et dans « Nos plats
  africains », les poulets à la machine et braisés, la pintade braisée, et deux doublons
  déjà signalés dans la version 2 ;
- questions du document Word de la version 2 restées sans réponse et utiles à l'impression :
  neuf noms peu lisibles, la composition de sept burgers, deux pizzas.

Les autres questions de la version 2 (pizzas et cocktails de l'ancien menu, suggestions) ne
sont pas reposées.

## Version 2 : le document à remplir (27 novembre 2026)

Ces deux fichiers sont conservés tels qu'ils ont été envoyés au restaurant, qui remplit la
version Word sur papier :

- `KING-FOOD-nouveau-menu-v2-a-completer.docx` — A4, 22 pages : 248 plats, 300 cases de
  prix, 16 questions et 5 suggestions ;
- `KING-FOOD-nouveau-menu-v2-prix-a-completer.pdf` — A3, 6 pages : le même contenu avec des
  champs de saisie.

Les outils du document Word, `word.py` et `word.js`, restent dans `outils/` pour mémoire.
Ils décrivent le questionnaire de la version 2 : ne pas les relancer pour remplacer ce
fichier, car `nouveau-menu.txt` a changé depuis. Les pages de questions du PDF de la
version 2 ont été remplacées par la page 5 de la version 3.

Ce dossier est un document de travail : il n'est pas publié sur le site du menu. Une fois
les prix validés, le contenu sera repris dans `menu.json` (le menu en ligne ouvert par le
code QR).
