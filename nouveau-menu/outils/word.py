#!/usr/bin/env python3
"""Prépare le contenu de la version Word du menu (version 4), que le restaurant peut modifier.

Le restaurant préfère travailler dans Word : ce document reprend tout le menu dans des tableaux
simples, avec les prix déjà inscrits. Tout y est modifiable (noms, descriptions, prix) ; les
cases jaunes sont celles qui attendent encore une réponse : un prix manquant, un X, quelques mots.
Ce script écrit le contenu en JSON ; word.js en fait le fichier .docx.

    (cd outils && python3 word.py ../word-modele.json)
    node outils/word.js word-modele.json KING-FOOD-nouveau-menu-v4.docx

Le menu vient de nouveau-menu.txt (même lecture et mêmes numéros que le PDF). Les points à
confirmer sont ceux de la page 5 du PDF (questions.py), reformulés pour des cases à remplir."""
import json
import pathlib
import sys

import composer
import questions

LOGO = composer.ICI.parent / "qr" / "logo-hd.png"
NBSP = chr(160)


def typo(texte):
    """Espaces insécables de la typographie française, posées à l'écriture du modèle."""
    for avant, apres in ((" :", NBSP + ":"), (" ;", NBSP + ";"), (" ?", NBSP + "?"), (" !", NBSP + "!"), ("« ", "«" + NBSP), (" »", NBSP + "»"),
                         ("n° ", "n°" + NBSP), (" F ", NBSP + "F "), (" F,", NBSP + "F,"), (" F.", NBSP + "F."), (" F)", NBSP + "F)")):
        texte = texte.replace(avant, apres)
    return texte


# ------------------------------------------------------------------ éléments d'un point à confirmer
def choix(*options):
    """Une liste de choix : une case jaune par option, où l'on met un X."""
    return {"type": "choix", "options": [typo(o) for o in options]}


def texte(invite="Votre réponse"):
    """Une case jaune pour une réponse libre."""
    return {"type": "texte", "invite": typo(invite)}


def p(contenu):
    return {"type": "p", "texte": typo(contenu)}


def question(numero, titre, intro, *elements):
    return {"numero": str(numero), "titre": typo(titre), "intro": typo(intro), "elements": list(elements)}


def enumeration(elements):
    elements = [str(x) for x in elements]
    return ", ".join(elements[:-1]) + f" et {elements[-1]}"


# ------------------------------------------------------------------ contenu
def modele():
    rubriques = composer.lire(composer.SOURCE)
    plats = [pl for r in rubriques for pl in r["plats"]]
    nb = len(plats)
    par_titre = {r["titre"]: r for r in rubriques}
    par_nom = {(r["titre"], pl["nom"]): pl for r in rubriques for pl in r["plats"]}
    # une case de prix par format (ceux de la rubrique, sinon ceux du plat, sinon une seule)
    cases = [x.strip() for r in rubriques for pl in r["plats"]
             for x in (pl["prix"].split("/") + [""] * 2)[:len(r["formats"] or pl["formats"] or [None])]]
    vides, imprimes = cases.count(""), len(cases) - cases.count("")

    def plat(rubrique, nom):
        if (rubrique, nom) not in par_nom:
            raise SystemExit(f"word.py : plat introuvable dans nouveau-menu.txt → {rubrique} / {nom}")
        return par_nom[(rubrique, nom)]

    def no(rubrique, nom):
        return f'n° {plat(rubrique, nom)["num"]}'

    frites, cheddar = plat("Sandwichs", "Bol de frites"), plat("Entrées chaudes", "Assiette de frites au cheddar")
    strogonof = plat("Nouveautés du chef", "Poulet strogonof")
    crevettes = "Crevettes sautées à l'ail"
    entree, grillade = plat("Entrées chaudes", crevettes), plat("Brochettes & grillades", crevettes)
    gardees = [plat("Pizzas", n) for n in questions.PIZZAS_GARDEES]
    sans = [pl for pl in par_titre["Burgers"]["plats"] if not pl["desc"]]
    deux = enumeration(f'{article} ({no("Nos plats africains", n)})' for article, n in questions.DEUX_PRIX)

    points = [
        question(1, "Plats retirés de votre document",
                 f'Votre document ne contient plus la rubrique « {questions.RUBRIQUE_RETIREE[0]} » ({questions.RUBRIQUE_RETIREE[1]}), '
                 f'ni ces plats : {questions.PLATS_RETIRES}. Ils ne sont plus au menu.',
                 choix("C'est voulu", "Certains sont à remettre"),
                 texte("Les plats à remettre au menu")),
        question(2, f'Bol de frites ({no("Sandwichs", "Bol de frites")})',
                 f'Vous indiquez {frites["prix"]} F, plus que l\'assiette de frites au cheddar (n° {cheddar["num"]}, {cheddar["prix"]} F). '
                 'Est-ce le bon prix ? Sinon, corrigez-le directement dans le menu.',
                 choix(f'Oui, {frites["prix"]} F est le bon prix', "Non, nous l'avons corrigé dans le menu")),
        question(3, f'Riz frit au poulet ({no("Viandes blanches", "Riz frit au poulet")})',
                 'Votre document écrivait « Riz _ frittes au poulet ». Nous avons compris « Riz frit au poulet ».',
                 choix("C'est bien cela"),
                 texte("Sinon, le bon nom")),
        question(4, f'Poulet strogonof (n° {strogonof["num"]})',
                 f'Votre document donnait deux descriptions. Nous avons retenu votre réponse écrite : « {strogonof["desc"]} ». '
                 'Le tableau du menu disait : « poulet, champignon, sauce aux poivres verts ».',
                 choix("Garder la première", "Prendre la seconde")),
        question(5, crevettes,
                 f'Le plat figure deux fois, à deux prix : en entrée chaude (n° {entree["num"]}, {entree["prix"]} F) et dans les grillades '
                 f'(n° {grillade["num"]}, {grillade["prix"]} F). Vous aviez coché « garder une seule fois ».',
                 choix("Garder les deux", "Garder seulement l'entrée chaude", "Garder seulement la grillade")),
        question(6, f'Trois pizzas gardées (n° {gardees[0]["num"]} à {gardees[-1]["num"]})',
                 f'Vous gardez {enumeration(questions.PIZZAS_GARDEES)}. Leur composition est celle de l\'ancien menu : corrigez-la dans le menu '
                 'si elle a changé. Leurs prix manquent : ce sont les cases jaunes du tableau des pizzas.',
                 choix("Les compositions sont bonnes", "Nous les avons corrigées dans le menu")),
        question(7, f"{len(sans)} burgers sans composition",
                 f'Les burgers n° {enumeration(pl["num"] for pl in sans)} n\'ont pas de composition : {enumeration(pl["nom"] for pl in sans)}. '
                 "Vous pouvez l'écrire dans le menu, sous le nom du burger, entre parenthèses.",
                 choix("Les laisser sans composition", "Nous les avons écrites dans le menu")),
        question(8, "Plats africains : deux prix",
                 f'Pour {deux}, votre feuille donne deux prix sans préciser. Nous avons écrit « demi » et « entier », '
                 'comme pour le kédjénou poulet.',
                 choix("Oui, demi et entier"),
                 texte("Sinon, à quoi correspondent les deux prix")),
        question(9, "Viandes rouges : feuille manquante",
                 "Dans votre document, vous cochiez « Oui, nous vous l'envoyons » pour une feuille manquante avant les viandes rouges. "
                 "Nous ne l'avons pas reçue. Vous pouvez aussi ajouter ces plats directement dans le tableau des viandes rouges.",
                 choix("Nous l'envoyons", "Nous avons ajouté les plats dans le menu", "Le menu est complet ainsi")),
        question(10, "Menu en ligne (code QR)",
                 "Le code QR ouvre encore l'ancien menu. Une fois ce menu validé, il peut afficher le nouveau : le code déjà imprimé ne change pas.",
                 choix("Oui, le mettre à jour", "Pas pour l'instant")),
    ]

    return {
        "logo": str(LOGO),
        "version": "4",
        "mention": typo("KING FOOD · Nouveau menu, version 4 · Document à vérifier et à modifier · 29 novembre 2026"),
        "etiquette": "Version 4 · à vérifier, à modifier et à renvoyer",
        "nb": nb, "vides": vides, "imprimes": imprimes,
        "titre_mode": "Comment utiliser ce document",
        "mode_emploi": [typo(t) for t in [
            "Ouvrez ce fichier avec **Word**, sur un ordinateur ou sur un téléphone.",
            f"**Tout est modifiable.** Le menu reprend votre document : {nb} plats et {imprimes} prix. Pour corriger un nom, une description "
            "ou un prix, touchez-le et retapez-le.",
            "**Ajouter un plat** : ajoutez une ligne au tableau de sa rubrique. **Retirer un plat** : supprimez sa ligne. "
            "Ne vous occupez pas des numéros : nous les referons.",
            f"**Les cases jaunes** attendent une réponse. Dans le menu, ce sont les {vides} prix qui manquent. À la fin, "
            "ce sont les points à confirmer : mettez un **X** ou tapez quelques mots.",
            "**Enregistrez** le fichier et renvoyez-le par WhatsApp.",
        ]],
        "exemple": typo("**Voici une case jaune.** Chaque case comme celle-ci attend un prix, un X ou une réponse."),
        "encadres": [typo(t) for t in [
            "**Vous préférez le papier ?** Imprimez ce document, corrigez à la main, puis envoyez une photo nette de chaque page corrigée.",
        ]],
        "titre_menu": f"1. Le menu : {nb} plats",
        "intro_menu": typo(f"Les prix sont en francs CFA. Corrigez directement ce qui doit l'être. Les {vides} cases jaunes sont les prix qui manquent."),
        "rubriques": [{"titre": r["titre"], "note": typo(r["note"]), "formats": r["formats"],
                       "plats": [{k: pl[k] for k in ("num", "nom", "desc", "formats", "prix")} for pl in r["plats"]]} for r in rubriques],
        "titre_fait": "2. Ce que nous avons fait de votre document",
        "intro_fait": typo("Rien n'est à remplir ici, sauf si un de ces choix ne vous convient pas."),
        "fait": [typo(t) for t in [
            "Tous les prix de votre document sont reportés, avec vos ajouts et vos corrections.",
            f"Les plats sont renumérotés de 1 à {nb}, crêpes comprises.",
            "Pizzas : « Chef » devient « Milano », et la pizza Fruits de mer reçoit de la mozzarella.",
            "Poulets : « complet » et « demi » sont deux lignes sous chaque poulet.",
            "Plats africains et accompagnements : repris de vos deux feuilles. L'orthographe est celle de l'ancien menu (kédjénou, égoussi, "
            "gboma…) et « peau » est écrit « peau de bœuf ». La portion d'accompagnement est à 2000 F.",
            "Orthographe : Panini chicken avocat, Sandwich Philadelphia, Sandwich poulet piquant, Sandwich aux crevettes, Spaghetti bolognaise, "
            "Spaghetti arrabiata, Chawarma poulet sur planche, Crêpe au choix (Oreo, Lotus ou KitKat).",
            "Le menu final gardera la présentation de l'ancien menu imprimé, comme sur le PDF. Ce document Word sert à recueillir "
            "vos corrections.",
        ]],
        "fait_invite": typo("Un de ces choix ne vous convient pas ? Autre chose à corriger ? Dites-le ici"),
        "titre_points": f"3. {len(points)} points à confirmer",
        "intro_points": typo("Pour chaque point, mettez un **X** dans la case jaune de votre choix, ou tapez votre réponse dans la grande case jaune."),
        "points": points,
        "merci": typo("Merci ! Enregistrez ce fichier et renvoyez-le par WhatsApp."),
    }


if __name__ == "__main__":
    sortie = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "word-modele.json")
    m = modele()
    sortie.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sortie.name} : {len(m['rubriques'])} rubriques, {m['nb']} plats, {m['imprimes']} prix inscrits, {m['vides']} à recevoir, "
          f"{len(m['points'])} points à confirmer")
