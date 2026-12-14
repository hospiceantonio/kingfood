#!/usr/bin/env python3
"""nouveau-menu.txt → KING-FOOD-articles-L-ADDITION.xlsx : la liste des articles à importer dans le logiciel
de caisse « L'ADDITION ». Un article par numéro du menu (348), donc un article par format quand un plat en a
plusieurs (sandwich et assiette, petite et grande, complet et demi…).

Feuille « Articles » : une ligne d'en-tête, puis une ligne par article, sans cellule fusionnée, sans formule,
sans ligne de total. Les feuilles « Familles » et « Notes » ne servent qu'à la personne qui installe.

    python3 outils/articles-addition.py
"""
import importlib.util
import pathlib

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

ICI = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("composer", ICI / "composer.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

SORTIE = ICI.parent / "KING-FOOD-articles-L-ADDITION.xlsx"
VERSION_MENU = "version 6 du 6 décembre 2026"

# Sur le menu, le nom se lit sous le titre de sa rubrique. Sur un ticket de caisse, il se lit seul :
# ces rubriques reçoivent donc un préfixe, et ces noms une désignation complète.
PREFIXE = {"Pizzas": "Pizza "}
DESIGNATION = {
    ("Jus nature", "Ananas ou orange"): "Jus d'ananas ou d'orange",
    ("Jus nature", "Pastèque"): "Jus de pastèque",
    ("Jus nature", "Banane"): "Jus de banane",
    ("Jus nature", "Gingembre"): "Jus de gingembre",
    ("Jus nature", "Pomme"): "Jus de pomme",
    ("Jus nature", "Papaye"): "Jus de papaye",
    ("Nos accompagnements", "La portion"): "Accompagnement (la portion)",
    ("Boissons", "Boisson"): "Boisson (Coca-Cola, Fanta, Sprite, Pepsi)",
    # Le même nom figure dans deux rubriques, à deux prix : la désignation doit les distinguer.
    ("Entrées chaudes", "Crevettes sautées à l'ail"): "Crevettes sautées à l'ail (entrée)",
    ("Brochettes & grillades", "Crevettes sautées à l'ail"): "Crevettes sautées à l'ail (grillade)",
}


def articles():
    """Une ligne par numéro du menu : code, désignation, famille, prix, description, nom et format du menu."""
    lignes, modifs = [], []
    for r in C.lire(C.SOURCE):
        for p in r["plats"]:
            base = DESIGNATION.get((r["titre"], p["nom"]), PREFIXE.get(r["titre"], "") + p["nom"])
            formats = r["formats"] or p["formats"] or [""]
            prix = [x.strip() for x in p["prix"].split("/")]
            if len(prix) != len(formats) or len(formats) != len(p["nums"]):
                raise SystemExit(f"« {p['nom']} » : {len(formats)} format(s), {len(prix)} prix, {len(p['nums'])} numéro(s)")
            desc = p["desc"]
            if (r["titre"], p["nom"]) == ("Nos accompagnements", "La portion"):
                desc = "Au choix : " + r["note"][0].lower() + r["note"][1:].rstrip(".")
            for num, fmt, px in zip(p["nums"], formats, prix):
                if not px.isdigit():
                    raise SystemExit(f"« {p['nom']} » : prix « {px} » illisible")
                nom = f"{base} ({fmt.lower()})" if fmt else base
                lignes.append({"code": num, "designation": nom, "famille": r["titre"], "prix": int(px),
                               "description": desc, "nom_menu": p["nom"], "format": fmt})
            if base != p["nom"]:
                modifs.append((r["titre"], p["nom"], base, p["nums"]))
    noms = [x["designation"] for x in lignes]
    doubles = sorted({n for n in noms if noms.count(n) > 1})
    if doubles:
        raise SystemExit(f"Désignations en double : {doubles}")
    if [x["code"] for x in lignes] != list(range(1, len(lignes) + 1)):
        raise SystemExit("Les codes ne se suivent pas de 1 au dernier")
    return lignes, modifs


POLICE = "Arial"
NORMAL = Font(name=POLICE, size=10)
GRAS = Font(name=POLICE, size=10, bold=True)
ENTETE = Font(name=POLICE, size=10, bold=True, color="FFFFFF")
FOND = PatternFill("solid", start_color="1F2937")
TRAIT = Border(bottom=Side(style="thin", color="D1D5DB"))


def entete(ws, titres, largeurs):
    ws.append(titres)
    for i, largeur in enumerate(largeurs, 1):
        c = ws.cell(row=1, column=i)
        c.font, c.fill = ENTETE, FOND
        c.alignment = Alignment(vertical="center", horizontal="left")
        ws.column_dimensions[c.column_letter].width = largeur
    ws.row_dimensions[1].height = 20
    ws.freeze_panes = "A2"


def classeur():
    lignes, modifs = articles()
    wb = Workbook()

    # 1. Articles : la feuille à importer. Codes et prix sont des nombres entiers, sans mise en forme.
    ws = wb.active
    ws.title = "Articles"
    entete(ws, ["Code", "Désignation", "Famille", "Prix de vente", "Description"], [8, 50, 26, 14, 90])
    for x in lignes:
        ws.append([x["code"], x["designation"], x["famille"], x["prix"], x["description"] or None])
    dernier = ws.max_row
    for rangee in ws.iter_rows(min_row=2, max_row=dernier):
        for c in rangee:
            c.font = NORMAL
            c.alignment = Alignment(vertical="top")
    ws.auto_filter.ref = f"A1:E{dernier}"

    # 2. Familles : à créer dans le logiciel avant l'import si celui-ci ne les crée pas lui-même.
    wf = wb.create_sheet("Familles")
    entete(wf, ["Ordre", "Famille", "Nombre d'articles", "Premier code", "Dernier code"], [8, 30, 18, 14, 14])
    familles = list(dict.fromkeys(x["famille"] for x in lignes))
    plage_c, plage_a = f"Articles!$C$2:$C${dernier}", f"Articles!$A$2:$A${dernier}"
    for i, f in enumerate(familles, 1):
        n = i + 1
        wf.append([i, f, f"=COUNTIF({plage_c},B{n})", f"=INDEX({plage_a},MATCH(B{n},{plage_c},0))",
                   f"=LOOKUP(2,1/({plage_c}=B{n}),{plage_a})"])
    fin = len(familles) + 1
    wf.append([None, "Total", f"=SUM(C2:C{fin})"])
    for rangee in wf.iter_rows(min_row=2, max_row=fin + 1):
        for c in rangee:
            c.font = GRAS if c.row == fin + 1 else NORMAL

    # 3. Notes : d'où viennent les données, et ce qui diffère du menu imprimé.
    wn = wb.create_sheet("Notes")
    wn.column_dimensions["A"].width = 34
    wn.column_dimensions["B"].width = 46
    wn.column_dimensions["C"].width = 46
    wn.column_dimensions["D"].width = 16

    def ligne(*valeurs, gras=False):
        wn.append(list(valeurs))
        for c in wn[wn.max_row]:
            c.font = GRAS if gras else NORMAL
            c.alignment = Alignment(vertical="top", wrap_text=True)

    ligne("KING FOOD : articles pour le logiciel L'ADDITION", gras=True)
    ligne("Source", f"Menu livret A4, {VERSION_MENU} (nouveau-menu.txt)")
    ligne("Feuille à importer", "Articles (les feuilles Familles et Notes sont des aides)")
    ligne("Nombre d'articles", f"=COUNT(Articles!$A$2:$A${dernier})")
    ligne("Nombre de familles", f"=COUNTA(Familles!$B$2:$B${fin})")
    ligne("Code", "Le numéro imprimé sur le menu : un numéro par format (sandwich, assiette, petite, grande, complet, demi…).")
    ligne("Désignation", "Le nom du menu, suivi du format entre parenthèses quand le plat en a plusieurs.")
    ligne("Famille", "Le titre de la rubrique du menu.")
    ligne("Prix de vente", "Le prix du menu, en F CFA : celui que paie le client.")
    ligne("Description", "La composition écrite sur le menu. Colonne facultative.")
    ligne("Non renseigné", "Groupe de taxation e-MECeF, TVA, imprimante de préparation, stock : à définir dans le logiciel.")
    ligne()
    ligne("Désignations qui diffèrent du nom imprimé sur le menu", gras=True)
    ligne("Famille", "Nom sur le menu", "Désignation dans ce fichier", "Codes", gras=True)
    for famille in PREFIXE:
        codes = [x["code"] for x in lignes if x["famille"] == famille]
        ligne(famille, "Tous les articles", f"Précédés de « {PREFIXE[famille].strip()} »", f"{codes[0]} à {codes[-1]}")
    for famille, nom, base, nums in modifs:
        if famille not in PREFIXE:
            ligne(famille, nom, base, " et ".join(map(str, nums)))
    wn.sheet_view.showGridLines = False

    wb.save(SORTIE)
    return lignes, familles, modifs


if __name__ == "__main__":
    lignes, familles, modifs = classeur()
    print(f"{SORTIE.name} : {len(lignes)} articles, {len(familles)} familles, "
          f"total des prix {sum(x['prix'] for x in lignes)}, désignation la plus longue "
          f"{max(len(x['designation']) for x in lignes)} caractères")
