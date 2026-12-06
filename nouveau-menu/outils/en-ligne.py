#!/usr/bin/env python3
"""Prépare menu.json, le menu en ligne ouvert par le code QR, à partir de nouveau-menu.txt.

    python3 outils/en-ligne.py            → écrit ../menu.json (à la racine du dépôt)
    python3 outils/en-ligne.py --date 2026-12-06

Le bloc « restaurant » du menu.json existant (adresse, téléphones, horaires…) est gardé tel quel.
Seules la date et la carte changent : une catégorie par rubrique, un article par plat, avec le même
numéro que sur le menu imprimé.

Le format du menu en ligne (menu.schema.json) n'a qu'un champ de prix par article :
  - deux prix s'écrivent « 2500 / 3500 » ;
  - pour une rubrique à deux colonnes (burgers, pizzas), la note de la catégorie dit à quoi ils
    correspondent : « Prix : sandwich / assiette » ;
  - pour un plat qui a ses propres formats (poulets, dakouin…), c'est sa description qui le dit :
    « complet / demi ».

Publier : menu.json doit arriver sur la branche main ; la publication GitHub Pages part toute seule."""
import datetime
import json
import sys

import composer as C

RACINE = C.ICI.parent
MENU = RACINE / "menu.json"


def carte(rubriques):
    categories = []
    for r in rubriques:
        notes = [r["note"]] if r["note"] else []
        if r["formats"]:
            notes.append("Prix : " + " / ".join(f.lower() for f in r["formats"]))
        articles = []
        for p in r["plats"]:
            description = [p["desc"]] if p["desc"] else []
            if p["formats"]:
                description.append(" / ".join(f if f[0].isdigit() else f.lower() for f in p["formats"]))
            article = {"numero": str(p["num"]), "nom": p["nom"]}
            if description:
                article["description"] = " · ".join(description)
            article["prix"] = " / ".join(x.strip() for x in p["prix"].split("/")) if p["prix"] else ""
            articles.append(article)
        categorie = {"id": C.slug(r["titre"]), "label": r["titre"]}
        if notes:
            categorie["note"] = " ".join(notes)
        categorie["items"] = articles
        categories.append(categorie)
    return categories


def main():
    date = sys.argv[sys.argv.index("--date") + 1] if "--date" in sys.argv else datetime.date.today().isoformat()
    ancien = json.loads(MENU.read_text(encoding="utf-8"))
    rubriques = C.lire(C.SOURCE)
    categories = carte(rubriques)
    identifiants = [c["id"] for c in categories]
    if len(set(identifiants)) != len(identifiants):
        raise SystemExit("en-ligne.py : deux rubriques donnent le même identifiant")
    sans_prix = [a["nom"] for c in categories for a in c["items"] if not a["prix"]]
    if sans_prix:
        raise SystemExit(f"en-ligne.py : plats sans prix, à compléter avant de publier → {sans_prix}")
    salle = ancien["salles"][0]
    menu = {"$schema": ancien.get("$schema", "./menu.schema.json"), "version": ancien.get("version", 1), "miseAJour": date,
            "restaurant": ancien["restaurant"],
            "salles": [{"id": salle["id"], "label": salle["label"], "categories": categories}]}
    MENU.write_text(json.dumps(menu, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    nb = sum(len(c["items"]) for c in categories)
    print(f"{MENU.name} : {len(categories)} catégories, {nb} articles, carte du {date}")


if __name__ == "__main__":
    main()
