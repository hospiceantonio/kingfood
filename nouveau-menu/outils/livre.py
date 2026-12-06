#!/usr/bin/env python3
"""Compose le menu KING FOOD en livret A4 portrait : un « menu livre », agrafé ou relié en spirale.

    python3 outils/livre.py            → livre.html (12 pages A4)
    python3 outils/livre.py --mesure   → une rubrique par colonne, pour mesurer.js

Page 1 : la couverture (nom, logo, adresse, téléphones). Page 2 : le sommaire.
Pages 3 à 11 : le menu, deux colonnes par page. Page 12 : le dos, avec un message aux clients.

Le contenu vient de nouveau-menu.txt, lu et mis en forme par composer.py (mêmes plats, mêmes
numéros, même présentation que le menu A3). La répartition en colonnes est dans PLAN.
Douze pages : un multiple de quatre, donc le livret peut être agrafé au pli (trois feuilles A3
pliées) ou relié en spirale (six feuilles A4 recto verso). La marge côté reliure est plus large."""
import html
import sys

import composer as C

SORTIE = C.ICI / "livre.html"
e = html.escape

# Coordonnées du restaurant (ancien menu imprimé et courrier à en-tête) : une ligne par adresse.
# La mise en page s'adapte au nombre d'adresses.
ADRESSES = [
    ("Aïbatin", "Carrefour BOA", ["+229 01 96 96 96 93", "+229 01 51 54 54 15"]),
]
VILLE = "Cotonou · Bénin"
HORAIRES = "Ouvert tous les jours à partir de 10 h"
LIVRAISON = "Service livraison disponible"
RESEAUX = "Facebook · Instagram · TikTok : KING FOOD COTONOU"
DEVISE = "Vous êtes entre de bonnes mains"

# Le message aux clients, au dos du livret : une proposition, à ajuster avec le restaurant
MESSAGE = [
    "Merci d'avoir choisi KING FOOD.",
    "Depuis une dizaine d'années, nous cuisinons pour vous les saveurs du Bénin et celles d'ailleurs : plats africains, grillades, "
    "pizzas, chawarmas, burgers… Notre équipe met tout son cœur à vous servir.",
    "Votre avis nous aide à faire mieux. Une remarque, une envie, une allergie à signaler ? Parlez-en à notre équipe : "
    "nous sommes là pour vous.",
    "Envie de KING FOOD à la maison ou au bureau ? Nous livrons : appelez-nous.",
]

# Le menu : pages 3 à 11, deux colonnes par page. Même écriture que PLAN dans composer.py.
PREMIERE_PAGE_MENU = 3
PLAN = [
    # page 3
    [("section", "Petit déjeuner"), ("section", "Nos entrées froides")],
    [("section", "Entrées chaudes"), ("deco", "soupe", "a")],
    # page 4
    [("section", "Sandwichs"), ("deco", "burger", "b")],
    [("section", "Chawarmas", 0, 15)],
    # page 5
    [("section", "Chawarmas", 15, None), ("deco", "frites", "c")],
    [("section", "Burgers")],
    # page 6
    [("section", "Pizzas", 0, 16)],
    [("section", "Pizzas", 16, 32)],
    # page 7
    [("section", "Pizzas", 32, None), ("section", "Nos pâtes"), ("section", "Fruits de mer")],
    [("section", "Menu enfants"), ("section", "Viandes rouges"), ("deco", "steak", "a")],
    # page 8
    [("section", "Brochettes & grillades"), ("section", "Viandes blanches"), ("deco", "brochette", "b")],
    [("section", "Nouveautés du chef"), ("section", "Nos plats africains", 0, 13)],
    # page 9
    [("section", "Nos plats africains", 13, None), ("section", "Nos accompagnements")],
    [("section", "Crêpes"), ("section", "Gaufres"), ("section", "Gâteaux"), ("section", "Glaces"), ("deco", "gateau", "c")],
    # page 10
    [("section", "Cocktails", 0, 19)],
    [("section", "Cocktails", 19, None), ("deco", "verre", "a")],
    # page 11
    [("section", "Jus nature"), ("section", "Jus mixte"), ("section", "Boissons chaudes"), ("deco", "tasse", "b")],
    [("section", "Boissons"), ("section", "Chicha"), ("deco", "bouteille", "c")],
]
# Le sommaire : les rubriques par grandes familles ; les SOMMAIRE_GAUCHE premières familles vont dans la colonne de gauche
SOMMAIRE_GAUCHE = 3
FAMILLES = [
    ("Pour commencer", ["Petit déjeuner", "Nos entrées froides", "Entrées chaudes"]),
    ("Sur le pouce", ["Sandwichs", "Chawarmas", "Burgers", "Pizzas"]),
    ("Les plats", ["Nos pâtes", "Fruits de mer", "Menu enfants", "Viandes rouges", "Brochettes & grillades", "Viandes blanches",
                   "Nouveautés du chef", "Nos plats africains", "Nos accompagnements"]),
    ("Les desserts", ["Crêpes", "Gaufres", "Gâteaux", "Glaces"]),
    ("Les boissons", ["Cocktails", "Jus nature", "Jus mixte", "Boissons chaudes", "Boissons", "Chicha"]),
]

def arcs_couv(cote):
    return (f'<svg class="couv-arcs {cote}" viewBox="0 0 100 100"><g fill="none" stroke="#FDC40F" stroke-width="1.3">'
            '<circle cx="50" cy="50" r="48"/><circle cx="50" cy="50" r="40"/><circle cx="50" cy="50" r="32"/><circle cx="50" cy="50" r="24"/></g></svg>')

CSS = """
/* ---------- Livret A4 portrait : deux colonnes par page, marge plus large côté reliure ---------- */
@page{size:210mm 297mm;margin:0}
.page{width:210mm;height:297mm}
.cadre{top:9mm;bottom:14mm;grid-template-columns:repeat(2,1fr)}
.recto .cadre{left:15mm;right:10mm}
.verso .cadre{left:10mm;right:15mm}
.filet-jaune{top:12.5mm;bottom:10.5mm}
.recto .filet-jaune{left:18.5mm;right:6.5mm}
.verso .filet-jaune{left:6.5mm;right:18.5mm;border-right:0;border-left:1.1mm solid var(--jaune)}
.folio{bottom:4.2mm;font-size:8.6pt;font-weight:700;color:#555;letter-spacing:.08em}
.recto .folio{right:10mm;left:auto}
.verso .folio{left:10mm;right:auto}
.deco{min-height:24mm}
.scene{max-height:54mm}      /* une colonne A4 est plus étroite qu'une colonne A3 */

/* ---------- Couverture ---------- */
.couv{position:absolute;top:9mm;bottom:9mm;left:15mm;right:10mm;display:flex;flex-direction:column;overflow:hidden;border-radius:3mm;background:var(--noir);border:1.3mm solid var(--noir)}
.couv-haut{position:relative;flex:1 1 auto;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:6mm 10mm 8mm;color:#fff;text-align:center;overflow:hidden}
.couv-arcs{position:absolute;width:120mm;height:120mm;opacity:.55}
.couv-arcs.a{right:-60mm;top:-60mm}
.couv-arcs.b{width:96mm;height:96mm;left:-48mm;bottom:-48mm}
.couv-pois{position:absolute;width:34mm;height:34mm;opacity:.75}
.couv-pois.a{left:6mm;top:8mm}
.couv-pois.b{right:6mm;bottom:8mm}
.couv-kicker{position:relative;font-family:'KF Marque',sans-serif;font-weight:800;font-size:15pt;letter-spacing:.42em;text-transform:uppercase;color:var(--jaune);margin-bottom:8mm;padding-left:.42em}
.couv-haut img{position:relative;width:84mm;height:84mm;object-fit:contain}
.couv-nom{position:relative;font-family:'KF Marque',sans-serif;font-weight:800;font-size:54pt;line-height:1;letter-spacing:.06em;text-transform:uppercase;margin-top:8mm}
.couv-devise{position:relative;font-family:'KF Script',cursive;font-size:25pt;line-height:1.1;color:var(--jaune);margin-top:3mm}
.couv-bandeau{position:relative;flex:0 0 auto;height:27.3mm;margin-top:-.3mm;background:var(--jaune);display:flex;align-items:center;justify-content:center;gap:9mm}
.couv-bandeau span{font-family:'KF Titre',sans-serif;font-weight:700;font-size:66pt;line-height:1;letter-spacing:.09em;text-transform:uppercase;color:var(--noir);-webkit-text-stroke:.5mm var(--noir)}
.couv-bandeau i{flex:0 0 22mm;height:1.1mm;background:var(--noir)}
.couv-blanc{position:relative;flex:0 0 auto;margin-top:-.3mm;padding-top:.3mm;background:#fff}
.couv-bas{padding:7mm 9mm 0;text-align:center}
.couv-ville{font-family:'KF Marque',sans-serif;font-weight:800;font-size:11pt;letter-spacing:.32em;text-transform:uppercase;color:var(--rouge);padding-left:.32em}
.couv-adresses{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;margin-top:5mm}
.couv-adresse{padding:0 5mm}
.couv-adresse + .couv-adresse{border-left:.5mm solid var(--jaune)}
.couv-adresse h3{margin:0;font-family:'KF Marque',sans-serif;font-weight:800;font-size:17pt;letter-spacing:.05em;text-transform:uppercase}
.couv-adresse p{margin:1.2mm 0 0;font-size:12.5pt;line-height:1.3}
.couv-adresse .tel{margin-top:2.6mm;font-weight:700;font-size:13pt;line-height:1.4}
.couv-adresses.seule .couv-adresse h3{font-size:20pt}
.couv-adresses.seule .couv-adresse p{font-size:13.5pt}
.couv-adresses.seule .couv-adresse .tel{font-size:15pt;margin-top:3.2mm}
.couv-adresses.seule .tel span + span::before{content:"·";margin:0 3.2mm;color:var(--rouge)}
.couv-pied{padding:6mm 8mm 6.5mm;text-align:center;font-size:10.6pt;line-height:1.5;color:#333}
.couv-pied b{color:var(--noir)}
.couv-pied .pastilles{display:flex;justify-content:center;gap:4mm;margin-bottom:3mm}
.couv-pied .pastilles span{padding:1.5mm 4.5mm;border-radius:99mm;background:var(--noir);color:var(--jaune);font-weight:700;font-size:10.4pt;letter-spacing:.02em}

/* ---------- Sommaire ---------- */
.sommaire{grid-column:1 / -1;display:flex;flex-direction:column;padding:0 4mm 3mm;overflow:hidden}
.sommaire .titre{margin-bottom:5mm}
.som-corps{flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr;gap:0 10mm;padding:2mm 5mm 0}
.som-col{display:flex;flex-direction:column;min-height:0}
.som-col .deco{flex:1 1 0;min-height:0}
.som-famille{margin:0 0 7.5mm}
.som-famille h3{margin:0 0 2mm;font-family:'KF Script',cursive;font-weight:400;font-size:29pt;line-height:1;color:var(--rouge)}
.som-ligne{display:flex;align-items:flex-end;font-size:14.6pt;font-weight:700;line-height:1.62}
.som-ligne .points{flex:1 1 4mm}
.som-ligne .p{flex:0 0 auto;min-width:6mm;text-align:right}
.som-pied{flex:0 0 auto;margin:0 5mm;padding:4mm 0 2mm;border-top:.5mm solid var(--jaune);display:flex;align-items:center;gap:6mm;font-size:11.4pt;line-height:1.45}
.som-pied img{flex:0 0 22mm;width:22mm;height:22mm;object-fit:contain}
.som-pied b{font-weight:700}

/* ---------- Dos : message aux clients ---------- */
.dos{grid-column:1 / -1;display:flex;flex-direction:column;overflow:hidden}
.dos .titre{margin:0 0 0}
.dos-corps{flex:1 1 auto;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:4mm 15mm 2mm;text-align:center}
.dos-corps img{width:30mm;height:30mm;object-fit:contain;margin-bottom:5mm}
.dos-salut{font-family:'KF Script',cursive;font-size:34pt;line-height:1;color:var(--rouge);margin:0 0 6mm}
.dos-corps p{margin:0 0 5mm;font-size:15pt;line-height:1.5}
.dos-corps p.fort{font-weight:700;font-size:17pt}
.dos-fin{margin-top:3mm;font-family:'KF Script',cursive;font-size:30pt;line-height:1.1}
.dos-signature{margin-top:2.5mm;font-family:'KF Marque',sans-serif;font-weight:800;font-size:13pt;letter-spacing:.14em;text-transform:uppercase}
.dos-devise{margin-top:1.4mm;font-size:11.6pt;font-weight:700;color:var(--rouge)}
.dos-pied{flex:0 0 auto;background:var(--noir);color:#fff;display:flex;align-items:center;gap:7mm;padding:6mm 8mm}
.dos-qr{flex:0 0 34mm;width:34mm;height:34mm;padding:1.6mm;background:#fff;border-radius:1.5mm}
.dos-qr img{display:block;width:100%;height:100%}
.dos-contact{flex:1 1 auto;font-size:10.6pt;line-height:1.45}
.dos-adresses{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:0 6mm;margin:2.2mm 0 1.8mm}
.dos-adresses div{white-space:nowrap}
.dos-contact .accroche{font-family:'KF Titre',sans-serif;font-weight:700;font-size:27pt;line-height:1;letter-spacing:.05em;text-transform:uppercase;color:var(--jaune);margin-bottom:2mm}
.dos-contact b{color:var(--jaune);font-weight:700}
"""


def page_de(plan, titre):
    """Numéro de la page où commence une rubrique."""
    for i, col in enumerate(plan):
        if any(b[0] == "section" and b[1] == titre and (len(b) < 3 or b[2] == 0) for b in col):
            return PREMIERE_PAGE_MENU + i // 2
    raise SystemExit(f"livre.py : rubrique absente du PLAN → {titre}")


def couverture():
    seule = len(ADRESSES) == 1                 # une seule adresse : centrée, ses téléphones sur une ligne
    adresses = "".join(
        f'<div class="couv-adresse"><h3>{e(quartier)}</h3><p>{e(lieu)}</p><p class="tel">'
        + ("" if seule else "<br>").join(f"<span>{e(t)}</span>" for t in tels) + '</p></div>'
        for quartier, lieu, tels in ADRESSES)
    return (f'<div class="page recto couverture"><div class="couv">'
            f'<div class="couv-haut">{arcs_couv("a")}{arcs_couv("b")}{C.semis("couv-pois a", "#FDC40F", rayon=3.7, pas=20, rond=False)}{C.semis("couv-pois b", "#FDC40F", rayon=3.7, pas=20, rond=False)}'
            f'<div class="couv-kicker">Restaurant</div><img src="logo-kingfood.svg" alt="">'
            f'<div class="couv-nom">King Food</div><div class="couv-devise">{e(DEVISE)}</div></div>'
            f'<div class="couv-bandeau"><i></i><span>Le menu</span><i></i></div>'
            f'<div class="couv-blanc"><div class="couv-bas"><div class="couv-ville">{e(VILLE)}</div><div class="couv-adresses{" seule" if seule else ""}">{adresses}</div></div>'
            f'<div class="couv-pied"><div class="pastilles"><span>{e(HORAIRES)}</span><span>{e(LIVRAISON)}</span></div>'
            f'{e(RESEAUX)}</div></div></div></div>')


def sommaire(plan, rubriques):
    oubliees = set(rubriques) - {t for _, titres in FAMILLES for t in titres}
    if oubliees:
        raise SystemExit(f"livre.py : rubriques absentes du sommaire → {sorted(oubliees)}")
    def famille(nom, titres):
        return (f'<div class="som-famille"><h3>{e(nom)}</h3>' + "".join(
            f'<div class="som-ligne"><span>{e(t)}</span><span class="points"></span><span class="p">{page_de(plan, t)}</span></div>'
            for t in titres) + '</div>')
    gauche = "".join(famille(*f) for f in FAMILLES[:SOMMAIRE_GAUCHE])
    droite = "".join(famille(*f) for f in FAMILLES[SOMMAIRE_GAUCHE:])
    familles = f'<div class="som-col">{gauche}</div><div class="som-col">{droite}{C.rendu_deco("toque", "a")}</div>'
    dernier = max(n for r in rubriques.values() for p in r["plats"] for n in p["nums"])
    pied = (f'<div class="som-pied"><img src="logo-kingfood.svg" alt=""><div><b>Les prix sont en francs CFA.</b> Les numéros vont '
            f'de 1 à {dernier}&nbsp;: pour commander, donnez simplement le numéro. Quand un plat existe en deux formats '
            f'(sandwich ou assiette, petite ou grande, complet ou demi…), chaque format a son numéro, inscrit sous son prix.'
            f'<br>{e(HORAIRES)} · {e(LIVRAISON)}.</div></div>')
    return (f'<div class="sommaire"><h2 class="titre"><span>Sommaire</span></h2><div class="som-corps">{familles}</div>{pied}</div>')


def dos():
    paragraphes = "".join(('<p class="fort">' if i == 0 else '<p>') + e(t) + '</p>' for i, t in enumerate(MESSAGE))
    entre = " · " if len(ADRESSES) == 1 else "<br>"       # une seule adresse : ses téléphones sur une ligne
    contacts = '<div class="dos-adresses">' + "".join(
        f'<div><b>{e(quartier)}</b> · {e(lieu)}<br>' + entre.join(e(t) for t in tels) + '</div>' for quartier, lieu, tels in ADRESSES) + '</div>'
    return (f'<div class="dos"><h2 class="titre"><span>Un mot pour vous</span></h2>'
            f'<div class="dos-corps"><img src="logo-kingfood.svg" alt=""><div class="dos-salut">Chers clients,</div>{paragraphes}'
            f'<div class="dos-fin">À très bientôt&nbsp;!</div><div class="dos-signature">L\'équipe King Food</div>'
            f'<div class="dos-devise">{e(DEVISE)}</div></div>'
            f'<div class="dos-pied"><div class="dos-qr"><img src="../qr/qr-carte-simple.svg" alt=""></div>'
            f'<div class="dos-contact"><div class="accroche">Le menu sur votre téléphone</div>'
            f'Scannez ce code avec l\'appareil photo de votre téléphone.{contacts}{e(RESEAUX)}</div></div></div>')


def composer_livre(mesure=False):
    liste = C.lire(C.SOURCE)
    rubriques = {r["titre"]: r for r in liste}
    plan = [[("section", t)] for t in rubriques] if mesure else PLAN
    plan = plan + [[] for _ in range(-len(plan) % 2)]            # pages complètes de 2 colonnes
    C.verifier_plan(plan, rubriques)
    nb_menu = len(plan) // 2

    def page(contenu, numero, folio=True):
        cote = "recto" if numero % 2 else "verso"
        pied = f'<div class="folio">King Food · {numero}</div>' if folio else ""
        return f'<div class="page {cote}"><div class="filet-jaune"></div><div class="cadre">{contenu}</div>{pied}</div>'

    pages = []
    if not mesure:
        pages += [couverture(), page(sommaire(plan, rubriques), 2)]
    for p in range(nb_menu):
        cols = []
        for col in plan[2 * p:2 * p + 2]:
            blocs = []
            for b in col:
                if b[0] == "deco":
                    blocs.append(C.rendu_deco(b[1], b[2]))
                else:
                    r = rubriques[b[1]]
                    blocs.append(C.rendu_section(r, *C.tranche(b, r)))
            cols.append(f'<div class="col">{"".join(blocs)}</div>')
        pages.append(page("".join(cols), (1 if mesure else PREMIERE_PAGE_MENU) + p))
    if not mesure:
        pages.append(page(dos(), len(pages) + 1, folio=False))
    doc = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="UTF-8">\n<title>KING FOOD — le menu (livret)</title>\n'
           '<link rel="stylesheet" href="polices-menu.css">\n<style>' + C.CSS + CSS + '</style>\n</head>\n<body>\n'
           + "\n".join(pages) + '\n<script>' + C.SCRIPT + '</script>\n</body>\n</html>\n')
    SORTIE.write_text(doc, encoding="utf-8")
    nb = sum(len(r["plats"]) for r in liste)
    numeros = sum(len(p["nums"]) for r in liste for p in r["plats"])
    print(f"{SORTIE.name} : {len(pages)} pages A4 · {len(liste)} rubriques, {nb} plats, {numeros} numéros sur {nb_menu} pages de menu")
    if not mesure and len(pages) % 4:
        print(f"attention : {len(pages)} pages, ce n'est pas un multiple de 4 (livret agrafé impossible, spirale possible)")


if __name__ == "__main__":
    composer_livre(mesure="--mesure" in sys.argv[1:])
