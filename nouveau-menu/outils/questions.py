"""Page « Points à confirmer », ajoutée à la suite du menu dans le PDF envoyé au restaurant.

Elle reprend les points nés du retour du 29 novembre (prix raturés, plats en double, noms ajoutés…)
et les questions du document Word de la version 2 qui comptent pour l'impression et sont restées
sans réponse.

Les numéros de plats cités sont retrouvés par (rubrique, nom) dans nouveau-menu.txt : ils restent
justes si la numérotation change. Chaque case à cocher et chaque ligne de réponse porte un attribut
data-champ : rendre.js relève sa position et champs.py en fait un champ de saisie du PDF.

`pages()` renvoie, pour chaque page, le HTML de ses quatre colonnes ; composer.py y ajoute le cadre.
Les constantes en tête de fichier servent aussi à word.py (document Word de la version 2)."""
import html

e = html.escape

# Rubriques de l'ancien menu imprimé dont aucune feuille reçue ne parlait au 27 novembre (document Word de la version 2)
RUBRIQUES_ABSENTES = [
    "Grillades : choukouya, ailerons de dinde, mouton braisé",
    "Sauces gluantes et liquides",
    "Plats africains : kédjénou, tchiep, n'dolé…",
    "Suggestions du chef : ragoût d'igname…",
    "Accompagnements",
]
# Plats de l'ancien menu imprimé absents des nouvelles listes (comparaison avec menu.json en ligne)
PIZZAS_DISPARUES = "Pêcheur, Italienne, 4 Saisons, Love, Surprise"
COCKTAILS_DISPARUS = "Pink Banana, Milky Mango, Green or Red Moon, Papaye ou t'es, Kid dit wi, Mangua Gogo"
# Noms de pizzas dont la lecture est incertaine : (clé du champ, nom retenu, ce qui est écrit)
NOMS_PIZZAS = [("crazy", "Crazy Bun's"), ("capri", "Capri", "(écrit «\u00a0Capi\u00a0»)"), ("thonata", "Thonata", "(«\u00a0Thanata\u00a0»)"),
               ("miami", "Miami", "(«\u00a0Miani\u00a0»)"), ("triskell", "Triskell"), ("dg", "DG")]
# Burgers dont la composition est coupée sur la capture d'écran reçue
BURGERS_COUPES = ["Double chicken cheese burger", "Chilli cheese burger", "Burger King Food", "Hawaï burger", "American burger BBQ"]
# Rubriques de plats cuisinés : c'est là qu'une description manquante gêne le client
RUBRIQUES_CUISINE = ["Petit déjeuner", "Petit déjeuner oriental", "Nos entrées froides", "Entrées chaudes", "Sandwichs", "Burgers",
                     "Nos pâtes", "Fruits de mer", "Menu enfants", "Viandes rouges", "Brochettes & grillades", "Viandes blanches",
                     "Nouveautés du chef"]

# Retour du 29 novembre : prix écrits par-dessus un autre sur les photos (clé, rubrique, plat)
PRIX_RATURES = [("monaco", "Cocktails", "Monaco"), ("laluna", "Cocktails", "Laluna"), ("chocolat", "Boissons chaudes", "Chocolat chaud")]
# Plats ajoutés le 29 novembre sans leur prix (rubrique, plat, précision)
PRIX_MANQUANTS = [("Nos plats africains", "Poulet kédjénou", ""), ("Brochettes & grillades", "Poulet à la machine", "complet et demi"),
                  ("Brochettes & grillades", "Poulet braisé", "demi et complet")]
# Noms ajoutés par message dont nous avons retouché l'orthographe (clé, rubrique, nom retenu, ce qui était écrit)
NOMS_AJOUTES = [("tablie", "Menu enfants", "Chawarma poulet tablié", "(«\u00a0tablie\u00a0»)"),
                ("arayes", "Chawarmas", "Arayes kafta", "(«\u00a0Arayesse\u00a0»)"),
                ("bolognaise", "Nos pâtes", "Spaghetti bolognaise", "(«\u00a0bolo\u00a0»)"),
                ("arrabiata", "Nos pâtes", "Spaghetti arrabiata", "(«\u00a0arabiata\u00a0»)")]
# Plats présents à la fois dans « Nouveautés du chef » (sans prix) et dans « Nos plats africains » (avec prix)
DOUBLONS_AFRICAINS = [("Dakouin", "Dakouin du chef", "Dakouin"), ("Monyo", "Monyo", "Monyo aux poissons"),
                      ("Sauce aux poissons frais", "Sauce aux poissons frais", "Sauce aux poissons frais (500 g)"),
                      ("Poulet yassa", "Poulet yassa", "Poulet yassa")]
# Poulets proches dans « Brochettes & grillades » : (clé, plat, précision, ajouté le 29 novembre ?)
POULETS_PROCHES = [("chair_machine", "Poulet chair à la machine", "télévisé", False), ("machine", "Poulet à la machine", "complet, demi", True),
                   ("braise_ail", "Poulet braisé à l'ail", "", False), ("demi_charbon", "Demi-poulet chair braisé au charbon", "", False),
                   ("braise", "Poulet braisé", "demi, complet", True)]
# Noms peu lisibles sur les feuilles du 24 novembre (clé, rubrique, nom retenu, ce qui est écrit)
NOMS_FEUILLES = [("malake", "Petit déjeuner oriental", "Sandwich malaké végétarien", ""), ("venito", "Sandwichs", "Panini Vénito", ""),
                 ("farfalle", "Nos pâtes", "Farfalle King Food", "(«\u00a0Fafal\u00a0»)")]


# ------------------------------------------------------------------ briques
def coche(nom, libelle):
    return f'<span class="coche" data-champ="{nom}" data-type="case" data-libelle="{e(libelle, quote=True)}"></span>'


def choix(prefixe, question, *options):
    """Une rangée de cases à cocher : choix('c8', 'Pintade braisée', ('meme', 'Oui…'), ('deux', 'Non…'))."""
    return '<div class="choix">' + "".join(
        f'<span class="option">{coche(f"{prefixe}_{cle}", f"{question} : {texte}")}{e(texte)}</span>' for cle, texte in options) + '</div>'


def reponse(nom, libelle, lignes=2):
    return (f'<div class="reponse" data-champ="{nom}" data-type="texte" data-libelle="{e(libelle, quote=True)}">'
            + '<i></i>' * lignes + '</div>')


def ligne(nom, libelle):
    return f'<span class="champ-ligne" data-champ="{nom}" data-type="texte" data-libelle="{e(libelle, quote=True)}"></span>'


def bloc(numero, titre, corps):
    return (f'<div class="q"><div class="q-tete"><span class="q-num">{numero}</span>'
            f'<span class="q-titre">{e(titre)}</span></div>{corps}</div>')


def titre(texte):
    return f'<h2 class="titre"><span>{e(texte)}</span></h2>'


def sous_titre(texte):
    return f'<p class="sous-titre">{e(texte)}</p>'


def colonnes(*cols):
    return "".join(f'<div class="col">{c}</div>' for c in cols)


def enumeration(elements):
    elements = [str(x) for x in elements]
    return ", ".join(elements[:-1]) + f" et {elements[-1]}"


# ------------------------------------------------------------------ contenu
def pages(rubriques, tete, deco):
    plats = [p for r in rubriques for p in r["plats"]]
    nb = len(plats)
    par_titre = {r["titre"]: r for r in rubriques}
    par_nom = {(r["titre"], p["nom"]): p for r in rubriques for p in r["plats"]}
    # une case de prix par format (ceux de la rubrique, sinon ceux du plat, sinon une seule)
    cases = [x.strip() for r in rubriques for p in r["plats"]
             for x in (p["prix"].split("/") + [""] * 2)[:len(r["formats"] or p["formats"] or [None])]]
    vides, imprimes = cases.count(""), len(cases) - cases.count("")
    nb_menu = 4

    def plat(rubrique, nom):
        if (rubrique, nom) not in par_nom:
            raise SystemExit(f"questions.py : plat introuvable dans nouveau-menu.txt → {rubrique} / {nom}")
        return par_nom[(rubrique, nom)]

    def num(rubrique, nom):
        return plat(rubrique, nom)["num"]

    def no(rubrique, nom):
        return f'n°&nbsp;{num(rubrique, nom)}'

    def rang(cle, numero, texte, note, libelle_ok, libelle_sinon):
        """Une ligne de grille : « 12 — Nom (note) », une case « c'est bon », une ligne « sinon »."""
        return (f'<span class="rang-nom">{numero} — {texte}{f" <em>{e(note)}</em>" if note else ""}</span>'
                + coche(f"{cle}_ok", libelle_ok) + ligne(f"{cle}_sinon", libelle_sinon))

    def rang_nom(cle, numero, texte, note, libelle_ok, libelle_sinon):
        """« ☐ 12 — Nom (note) ________ » : la ligne de réponse prend la place restante, ou passe dessous si le nom est long."""
        return (f'<div class="rang"><span class="option">{coche(f"{cle}_ok", libelle_ok)}<span>{numero} — {texte}'
                f'{f" <em>{e(note)}</em>" if note else ""}</span></span>{ligne(f"{cle}_sinon", libelle_sinon)}</div>')

    def grille_noms(entete_ok, rangs):
        return (f'<div class="grille-noms"><span></span><span class="tete-col">{entete_ok}</span><span class="tete-col gauche">Sinon</span>'
                + "".join(rangs) + '</div>')

    # ================================================================ colonne 1 : mode d'emploi
    col_mode = tete + '<div class="etiquette">Version 3 · à compléter et à renvoyer</div>' + titre("Mode d'emploi") + f'''
<p class="note">Voici la version 3 du projet&nbsp;: vos prix et vos ajouts du 29&nbsp;novembre y sont reportés. Le menu compte
maintenant {nb} plats, pages 1 à {nb_menu}.</p>
<ol class="etapes">
  <li><b>Les prix manquants.</b> Il reste {vides} cases vides, pages 1 à {nb_menu}. Écrivez le prix dans la case placée avant le «&nbsp;F&nbsp;»&nbsp;:
  à l'écran en cliquant dans la case, ou à la main.</li>
  <li><b>Les prix imprimés.</b> {imprimes} prix sont déjà inscrits, d'après vos feuilles&nbsp;: vérifiez-les.</li>
  <li><b>Cette page.</b> Pour chaque point, cochez une case ou écrivez quelques mots.</li>
  <li><b>Le retour.</b> Renvoyez ce fichier rempli, ou une photo nette de chaque page.</li>
</ol>
<div class="encadre"><b>Des prix déjà écrits sur le document Word imprimé&nbsp;?</b> Ne recopiez rien&nbsp;: envoyez une photo de ces pages,
nous les reporterons. Attention, les numéros des plats ont changé avec vos ajouts.</div>
<p class="note remarques"><b>Autre chose à corriger&nbsp;?</b> Écrivez-le ici, avec le numéro du plat&nbsp;:</p>''' + reponse("remarques", "Autres corrections", 3)

    # ================================================================ colonne 2 : votre envoi du 29 novembre
    c1 = bloc(1, "Trois prix raturés",
              '<p>Sur vos photos, ces trois prix sont écrits par-dessus un autre. Avons-nous bien lu&nbsp;?</p>'
              + grille_noms("Exact", [rang(f"c1_{cle}", num(r, n), f'{e(n)}&nbsp;: {e(plat(r, n)["prix"])}&nbsp;F', "",
                                           f"Prix de {n} : exact", f"Bon prix de {n}") for cle, r, n in PRIX_RATURES]))
    yassa = plat("Nos plats africains", "Poulet yassa")
    prix_yassa = [x.strip() for x in yassa["prix"].split("/")]
    c2 = bloc(2, f'Poulet yassa (n°\u00a0{yassa["num"]})',
              f'<p>Votre feuille donne deux prix, {e(prix_yassa[0])} et {e(prix_yassa[1])}, sans dire à quoi ils correspondent. '
              'Nous avons écrit «&nbsp;demi&nbsp;» et «&nbsp;complet&nbsp;».</p>'
              '<div class="choix"><span class="option">' + coche("c2_oui", "Poulet yassa : demi et complet") + 'Oui, demi et complet</span>'
              '<span class="option large">Sinon&nbsp;:' + ligne("c2_sinon", "Poulet yassa : à quoi correspondent les deux prix") + '</span></div>')
    manquants = "".join(f'<li>{no(r, n)} — {e(n)}{f" ({e(d)})" if d else ""}</li>' for r, n, d in PRIX_MANQUANTS)
    c3 = bloc(3, "Trois plats ajoutés sans prix",
              f'<p>Écrivez leur prix dans le menu, page 3&nbsp;:</p><ul class="rappel">{manquants}</ul>')
    portion = plat("Accompagnements", "La portion")
    c4 = bloc(4, f'Accompagnements (n°\u00a0{portion["num"]})',
              f'<p>Vous indiquez {e(portion["prix"])}&nbsp;F la portion. La liste imprimée page 3 est celle de l\'ancien menu.</p>'
              + choix("c4", "Liste des accompagnements", ("bonne", "La liste est bonne"), ("corriger", "Elle est à corriger"))
              + '<p class="serre">La liste à jour&nbsp;:</p>' + reponse("c4_liste", "Liste des accompagnements à jour", 2))
    c5 = bloc(5, "Quatre noms ajoutés",
              '<p>Nous avons écrit ces noms ainsi. Cochez la case si le nom est bon. Sinon, écrivez le bon nom sur la ligne.</p>'
              + "".join(rang_nom(f"c5_{cle}", num(r, n), e(n), note, f"{n} : nom bien écrit", f"Bon nom à la place de {n}")
                        for cle, r, n, note in NOMS_AJOUTES))
    col_envoi = titre("À confirmer") + sous_titre("Votre envoi du 29 novembre") + c1 + c2 + c3 + c4 + c5

    # ================================================================ colonne 3 : plats en double
    doubles = enumeration([f'{e(court)} (n°&nbsp;{num("Nouveautés du chef", a)} et {num("Nos plats africains", b)})'
                           for court, a, b in DOUBLONS_AFRICAINS])
    c6 = bloc(6, "Nouveautés du chef et plats africains",
              '<p>Quatre plats figurent deux fois&nbsp;: dans «&nbsp;Nouveautés du chef&nbsp;», sans prix, et dans «&nbsp;Nos plats africains&nbsp;», '
              f'avec leur prix&nbsp;: {doubles}. Où les garder&nbsp;?</p>'
              + choix("c6", "Plats présents dans Nouveautés du chef et dans Nos plats africains",
                      ("africains", "Seulement dans les plats africains"), ("deux", "Aux deux endroits")))
    grille_poulets = '<div class="grille"><span></span><span class="tete-col">Garder</span><span class="tete-col">Supprimer</span>' + "".join(
        f'<span>{num("Brochettes & grillades", n)} — {e(n)}{f" <em>({e(d)})</em>" if d else ""}{" <em>· ajouté</em>" if ajoute else ""}</span>'
        + coche(f"c7_{cle}_garder", f"{n} : garder") + coche(f"c7_{cle}_supprimer", f"{n} : supprimer")
        for cle, n, d, ajoute in POULETS_PROCHES) + '</div>'
    c7 = bloc(7, "Poulets à la machine et braisés",
              '<p>Vous ajoutez «&nbsp;Poulet à la machine&nbsp;» et «&nbsp;Poulet braisé&nbsp;». La liste contenait déjà trois plats proches. '
              'Lesquels garder&nbsp;?</p>' + grille_poulets)
    pintade, pintade_bbq = plat("Brochettes & grillades", "Pintade braisée"), plat("Nos plats africains", "Pintade braisée BBQ")
    c8 = bloc(8, "Pintade braisée",
              f'<p>«&nbsp;Pintade braisée&nbsp;» (n°&nbsp;{pintade["num"]}, sans prix) et «&nbsp;Pintade braisée BBQ&nbsp;» '
              f'(n°&nbsp;{pintade_bbq["num"]}, {e(pintade_bbq["prix"])}&nbsp;F)&nbsp;: est-ce le même plat&nbsp;?</p>'
              + choix("c8", "Pintade braisée et Pintade braisée BBQ",
                      ("meme", f'Oui : garder seulement le n°\u00a0{pintade_bbq["num"]}'), ("deux", "Non : garder les deux")))
    crevettes = "Crevettes sautées à l'ail"
    c9 = bloc(9, "Deux autres plats en double",
              f'<p>«&nbsp;{e(crevettes)}&nbsp;» figure aux ' + no("Entrées chaudes", crevettes)
              + f' et {num("Brochettes & grillades", crevettes)}&nbsp;; «&nbsp;Rouleaux aux fromages&nbsp;» aux '
              + no("Petit déjeuner oriental", "Rouleau aux fromages") + f' et {num("Entrées chaudes", "Rouleaux aux fromages")}.</p>'
              + choix("c9", "Crevettes sautées à l'ail et Rouleaux aux fromages", ("deux", "Garder les deux fois"), ("un", "Garder une seule fois"))
              + '<p class="serre">Dans quelle rubrique les garder&nbsp;?</p>' + reponse("c9_rubrique", "Rubrique où garder les plats en double", 1))
    col_doubles = titre("Plats en double ?") + c6 + c7 + c8 + c9

    # ================================================================ colonne 4 : questions du document Word restées sans réponse
    rangs_noms = [rang_nom(f"c10_{cle}", num(r, n), e(n), note, f"{n} : bien lu", f"Bon nom à la place de {n}")
                  for cle, r, n, note in NOMS_FEUILLES]
    rangs_noms += [rang_nom(f"c10_pizza_{n[0]}", num("Pizzas", n[1]), f'Pizza {e(n[1])}', n[2] if len(n) > 2 else "",
                            f"Pizza {n[1]} : bien lu", f"Bon nom à la place de la pizza {n[1]}")
                   for n in sorted(NOMS_PIZZAS, key=lambda n: num("Pizzas", n[1]))]
    c10 = bloc(10, "Neuf noms difficiles à lire",
               '<p>Avons-nous bien lu vos feuilles&nbsp;? Cochez la case si le nom est bon. Sinon, écrivez le bon nom sur la ligne.</p>'
               + "".join(rangs_noms))
    coupes = enumeration(num("Burgers", n) for n in BURGERS_COUPES)
    c11 = bloc(11, "Burgers",
               f'<p>La capture d\'écran était coupée&nbsp;: la composition des burgers n°&nbsp;{coupes} est illisible.</p>'
               + choix("c11_coupes", "Burgers sans composition", ("sans", "Les laisser sans composition"), ("envoi", "Nous envoyons les compositions"))
               + '<p class="serre"><b>Burger végétarien</b> (' + no("Burgers", "Burger végétarien") + ')&nbsp;: deux compositions reçues. Laquelle garder&nbsp;?</p>'
               + choix("c11_vege", "Composition du burger végétarien",
                       ("capture", "Laitue, tomate, choux, frites, sauce cocktail, champignon, oignon"),
                       ("feuille", "Aubergine, tomate, oignon, frites, cornichon"))
               + '<p class="serre"><b>Zinger burger</b> (' + no("Burgers", "Zinger burger") + ')&nbsp;: quelle est sa composition&nbsp;?</p>'
               + reponse("c11_zinger", "Composition du Zinger burger", 1))
    c12 = bloc(12, "Deux pizzas",
               '<p><b>Fruits de mer</b> (' + no("Pizzas", "Fruits de mer") + ')&nbsp;: aucun fromage n\'est écrit, alors que les autres pizzas ont de la mozzarella.</p>'
               + choix("c12_fromage", "Pizza Fruits de mer", ("ajouter", "Ajouter « mozzarella »"), ("sans", "Sans fromage"))
               + '<p class="serre"><b>Country</b> (' + no("Pizzas", "Country") + ')&nbsp;: nous lisons «&nbsp;émincé de poulet saucisse&nbsp;». Poulet et saucisse&nbsp;?</p>'
               + '<div class="choix"><span class="option">' + coche("c12_country_oui", "Pizza Country : poulet et saucisse") + 'Oui</span>'
               + '<span class="option large">Non&nbsp;:' + ligne("c12_country_non", "Pizza Country : bonne composition") + '</span></div>')
    col_attente = titre("Questions en attente") + sous_titre("Déjà posées dans le document Word") + c10 + c11 + c12

    return [colonnes(col_mode, col_envoi, col_doubles, col_attente)]


CSS = """
/* ---------- Page « mode d'emploi, points à confirmer » ---------- */
.page-notes .col{padding-bottom:3mm}
.page-notes .deco{min-height:0}
.etiquette{align-self:center;margin:-3mm 0 5.5mm;padding:1.6mm 4.5mm;white-space:nowrap;border-radius:99mm;background:var(--rouge);color:#fff;
  font-weight:700;font-size:10.2pt;letter-spacing:.03em;text-transform:uppercase;text-align:center}
.note{margin:1mm 0 3mm;font-size:12pt;line-height:1.36}
.note.remarques{margin:4.5mm 0 0}
.etapes{margin:0;padding:0;list-style:none;counter-reset:etape}
.etapes li{position:relative;padding:0 0 2.6mm 10.5mm;font-size:11.8pt;line-height:1.34}
.etapes li::before{counter-increment:etape;content:counter(etape);position:absolute;left:0;top:.3mm;width:7.4mm;height:7.4mm;border-radius:50%;
  background:var(--noir);color:var(--jaune);font-weight:700;font-size:11.5pt;display:grid;place-items:center}
.encadre{margin:1.5mm 0 0;padding:3mm 3.5mm;border:.5mm solid var(--rouge);border-radius:2.5mm;font-size:11.4pt;line-height:1.34}
.encadre b{color:var(--rouge)}
.sous-titre{margin:-.6mm 0 1mm;text-align:center;font-size:10.4pt;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--rouge)}
.q{padding:1.3mm 0 3mm;border-bottom:.3mm dotted #999}
.q:last-of-type{border-bottom:0}
.q-tete{display:flex;align-items:center;gap:2.4mm;margin-bottom:1.3mm}
.q-num{flex:0 0 auto;min-width:7.2mm;height:7.2mm;padding:0 1.6mm;border-radius:2mm;background:var(--noir);color:var(--jaune);font-weight:700;
  font-size:11.8pt;display:inline-grid;place-items:center}
.q-titre{font-weight:700;font-size:13.6pt;line-height:1.2}
.q p{margin:0 0 1.6mm;font-size:11.2pt;line-height:1.34}
.q p.serre{margin:2.2mm 0 0}
.q em{font-style:normal;color:var(--rouge);font-weight:400}
.rappel{margin:0;padding:0 0 0 5mm;font-size:11.2pt;font-weight:700;line-height:1.4}
.rappel li::marker{color:var(--rouge)}
.choix{display:flex;flex-wrap:wrap;align-items:flex-end;gap:1.6mm 6mm;font-size:11.2pt;font-weight:600;margin:1.5mm 0 0}
.option{display:inline-flex;align-items:flex-start;gap:1.9mm;line-height:1.2;max-width:100%}
.option.large{flex:1 1 30mm;align-items:flex-end}
.rang{display:flex;flex-wrap:wrap;align-items:flex-end;gap:.5mm 3mm;font-size:11.2pt;font-weight:700;margin:1.9mm 0 0}
.rang .champ-ligne{flex:1 1 26mm;min-width:26mm;height:5.4mm}
.coche{flex:0 0 auto;display:inline-block;width:4.6mm;height:4.6mm;border:.4mm solid var(--noir);border-radius:.7mm;background:#fff}
.champ-ligne{flex:1 1 16mm;min-width:16mm;height:6mm;border-bottom:.25mm solid #9a9a9a}
.reponse{margin:.6mm 0 0}
.reponse i{display:block;height:7.4mm;border-bottom:.25mm solid #9a9a9a}
.grille{display:grid;grid-template-columns:1fr auto auto;gap:1.9mm 5mm;align-items:center;font-size:11.2pt;font-weight:600;margin:1.6mm 0 0;line-height:1.22}
.tete-col{font-size:8.6pt;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:#666;text-align:center}
.tete-col.gauche{text-align:left}
.grille .coche,.grille-noms .coche{justify-self:center}
.grille-noms{display:grid;grid-template-columns:auto auto 1fr;gap:1.5mm 4mm;align-items:end;font-size:11.2pt;font-weight:700;margin:1.4mm 0 0}
.grille-noms .champ-ligne{min-width:0}
"""
