"""Page « Points à confirmer », ajoutée à la suite du menu dans le PDF envoyé au restaurant (version 4).

Le menu reprend maintenant le document Word rempli par le restaurant. Cette page dit ce qui a été fait de
ce document et pose les quelques points qui restent ouverts : plats retirés, prix ou libellés douteux,
compositions manquantes.

Les numéros de plats cités sont retrouvés par (rubrique, nom) dans nouveau-menu.txt : ils restent
justes si la numérotation change. Chaque case à cocher et chaque ligne de réponse porte un attribut
data-champ : rendre.js relève sa position et champs.py en fait un champ de saisie du PDF.

`pages()` renvoie, pour chaque page, le HTML de ses quatre colonnes ; composer.py y ajoute le cadre."""
import html

e = html.escape
NB = "\u00a0"   # espace insécable, pour les titres passés par html.escape

# Rubrique et plats de la version 2 que le restaurant a retirés de son document Word
RUBRIQUE_RETIREE = ("Petit déjeuner oriental", "œuf brouillé à la viande, sandwich samaké, sandwich malaké végétarien, fatayer à la viande, "
                    "rouleau aux fromages")
PLATS_RETIRES = "salade tiède de gambas à l'ananas, gambas sautées à l'ail, pintade braisée, Hawaï burger, poissons frits + attiéké"
# Pizzas de l'ancien menu que le restaurant garde (composition de l'ancien menu, prix à recevoir)
PIZZAS_GARDEES = ["Pêcheur", "Italienne", "4 Saisons"]
# Plats africains dont la feuille donne deux prix sans libellé
DEUX_PRIX = [("le poulet yassa", "Poulet yassa"), ("le kédjénou pintade", "Kédjénou pintade"), ("le kédjénou poisson", "Kédjénou poisson")]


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

    def oui_sinon(cle, oui, libelle):
        """« ☐ Oui…   Sinon : ________ »"""
        return ('<div class="choix"><span class="option">' + coche(f"{cle}_oui", f"{libelle} : {oui}") + e(oui) + '</span>'
                '<span class="option large">Sinon&nbsp;:' + ligne(f"{cle}_sinon", f"{libelle} : correction") + '</span></div>')

    # ================================================================ colonne 1 : mode d'emploi
    col_mode = tete + '<div class="etiquette">Version 4 · à vérifier et à renvoyer</div>' + titre("Mode d'emploi") + f'''
<p class="note">Voici la version 4 du projet. Elle reprend votre document Word rempli, vos deux feuilles de plats africains
et vos accompagnements. Le menu compte {nb} plats, pages 1 à {nb_menu}.</p>
<ol class="etapes">
  <li><b>Relisez le menu.</b> Noms, descriptions et prix&nbsp;: {imprimes} prix sont inscrits, d'après votre document.</li>
  <li><b>Les cases vides.</b> Il en reste {vides}, page 2&nbsp;: les prix de trois pizzas. Écrivez-les à l'écran en cliquant dans la case,
  ou à la main.</li>
  <li><b>Cette page.</b> Pour chaque point, cochez une case ou écrivez quelques mots.</li>
  <li><b>Le retour.</b> Renvoyez ce fichier rempli, une photo de cette page, ou répondez simplement par message.</li>
</ol>
<p class="note remarques"><b>Autre chose à corriger&nbsp;?</b> Écrivez-le ici, avec le numéro du plat&nbsp;:</p>''' + reponse("remarques", "Autres corrections", 4)

    # ================================================================ colonne 2 : ce qui a été fait, premiers points
    col_fait = titre("Déjà fait") + f'''
<ul class="fait">
  <li>Tous les prix de votre document sont reportés, avec vos ajouts et vos corrections.</li>
  <li>Les plats sont renumérotés de 1 à {nb}, crêpes comprises.</li>
  <li>Pizzas&nbsp;: «&nbsp;Chef&nbsp;» devient «&nbsp;Milano&nbsp;», et la pizza Fruits de mer reçoit de la mozzarella.</li>
  <li>Poulets&nbsp;: «&nbsp;complet&nbsp;» et «&nbsp;demi&nbsp;» sont réunis sous chaque poulet.</li>
  <li>Plats africains et accompagnements&nbsp;: repris de vos feuilles. L'orthographe est celle de l'ancien menu
  (kédjénou, égoussi, gboma…) et «&nbsp;peau&nbsp;» est écrit «&nbsp;peau de bœuf&nbsp;».</li>
  <li>Orthographe&nbsp;: Panini chicken avocat, Sandwich Philadelphia, Sandwich poulet piquant, Sandwich aux crevettes,
  Spaghetti bolognaise, Spaghetti arrabiata, Chawarma poulet sur planche, Crêpe au choix (Oreo, Lotus ou KitKat).</li>
</ul>'''
    c1 = bloc(1, "Plats retirés de votre document",
              f'<p>Votre document ne contient plus la rubrique «&nbsp;{e(RUBRIQUE_RETIREE[0])}&nbsp;» ({e(RUBRIQUE_RETIREE[1])}), '
              f'ni ces plats&nbsp;: {e(PLATS_RETIRES)}. Ils ne sont plus au menu.</p>'
              + choix("c1", "Plats retirés du document Word", ("voulu", "C'est voulu"), ("remettre", "Certains sont à remettre"))
              + '<p class="serre">Lesquels&nbsp;?</p>' + reponse("c1_lesquels", "Plats à remettre au menu", 2))
    col_deux = col_fait + titre("À confirmer") + c1

    # ================================================================ colonne 3
    frites, cheddar = plat("Sandwichs", "Bol de frites"), plat("Entrées chaudes", "Assiette de frites au cheddar")
    c2 = bloc(2, f'Bol de frites (n°{NB}{frites["num"]})',
              f'<p>Vous indiquez {e(frites["prix"])}&nbsp;F, plus que l\'assiette de frites au cheddar '
              f'(n°&nbsp;{cheddar["num"]}, {e(cheddar["prix"])}&nbsp;F). Est-ce le bon prix&nbsp;?</p>'
              + oui_sinon("c2", f'Oui, {frites["prix"]} F', "Prix du bol de frites"))
    c3 = bloc(3, f'Riz frit au poulet (n°{NB}{num("Viandes blanches", "Riz frit au poulet")})',
              '<p>Votre document écrit «&nbsp;Riz _ frittes au poulet&nbsp;». Nous avons compris «&nbsp;Riz frit au poulet&nbsp;».</p>'
              + oui_sinon("c3", "C'est bien cela", "Nom du riz frit au poulet"))
    strogonof = plat("Nouveautés du chef", "Poulet strogonof")
    c4 = bloc(4, f'Poulet strogonof (n°{NB}{strogonof["num"]})',
              f'<p>Votre document donne deux descriptions. Nous avons retenu votre réponse écrite&nbsp;: «&nbsp;{e(strogonof["desc"])}&nbsp;». '
              'Le tableau du menu disait&nbsp;: «&nbsp;poulet, champignon, sauce aux poivres verts&nbsp;».</p>'
              + choix("c4", "Description du poulet strogonof", ("reponse", "Garder la première"), ("tableau", "Prendre la seconde")))
    crevettes = "Crevettes sautées à l'ail"
    entree, grillade = plat("Entrées chaudes", crevettes), plat("Brochettes & grillades", crevettes)
    c5 = bloc(5, crevettes,
              f'<p>Le plat figure deux fois, à deux prix&nbsp;: en entrée chaude (n°&nbsp;{entree["num"]}, {e(entree["prix"])}&nbsp;F) et dans '
              f'les grillades (n°&nbsp;{grillade["num"]}, {e(grillade["prix"])}&nbsp;F). Vous aviez coché «&nbsp;garder une seule fois&nbsp;».</p>'
              + choix("c5", crevettes, ("deux", "Garder les deux"), ("entree", "Seulement l'entrée chaude"), ("grillade", "Seulement la grillade")))
    gardees = [plat("Pizzas", n) for n in PIZZAS_GARDEES]
    c6 = bloc(6, f'Trois pizzas gardées (n°{NB}{gardees[0]["num"]} à {gardees[-1]["num"]})',
              f'<p>Vous gardez {e(enumeration(PIZZAS_GARDEES))}. Leur composition est celle de l\'ancien menu. '
              'Écrivez leurs prix dans le menu, page 2.</p>'
              + choix("c6", "Composition des trois pizzas gardées", ("bonnes", "Les compositions sont bonnes"), ("corriger", "Elles sont à corriger"))
              + '<p class="serre">Les bonnes compositions&nbsp;:</p>' + reponse("c6_compositions", "Compositions des pizzas Pêcheur, Italienne et 4 Saisons", 2))
    col_trois = titre("À confirmer (suite)") + c2 + c3 + c4 + c5 + c6

    # ================================================================ colonne 4
    sans = [p for p in par_titre["Burgers"]["plats"] if not p["desc"]]
    c7 = bloc(7, f"{len(sans)} burgers sans composition",
              f'<p>Les burgers n°&nbsp;{enumeration(p["num"] for p in sans)} n\'ont pas de composition&nbsp;: {e(enumeration(p["nom"] for p in sans))}.</p>'
              + choix("c7", "Burgers sans composition", ("ainsi", "Les laisser ainsi"), ("envoi", "Nous envoyons les compositions"))
              + '<p class="serre">Ou écrivez-les ici&nbsp;:</p>' + reponse("c7_compositions", "Compositions des burgers", 3))
    deux = enumeration(f'{e(article)} (n°&nbsp;{num("Nos plats africains", n)})' for article, n in DEUX_PRIX)
    c8 = bloc(8, "Plats africains : deux prix",
              f'<p>Pour {deux}, votre feuille donne deux prix sans préciser. Nous avons écrit «&nbsp;demi&nbsp;» et «&nbsp;entier&nbsp;», '
              'comme pour le kédjénou poulet.</p>'
              + oui_sinon("c8", "Oui, demi et entier", "Libellés des deux prix des plats africains"))
    c9 = bloc(9, "Viandes rouges : feuille manquante",
              '<p>Dans votre document, vous cochez «&nbsp;Oui, nous vous l\'envoyons&nbsp;» pour une feuille manquante avant les viandes rouges. '
              'Nous ne l\'avons pas reçue.</p>'
              + choix("c9", "Feuille manquante avant les viandes rouges", ("envoi", "Nous l'envoyons"), ("complet", "Le menu est complet ainsi")))
    c10 = bloc(10, "Menu en ligne (code QR)",
               '<p>Le code QR ouvre encore l\'ancien menu. Une fois ce menu validé, il peut afficher le nouveau&nbsp;: '
               'le code déjà imprimé ne change pas.</p>'
               + choix("c10", "Mettre à jour le menu en ligne", ("oui", "Oui, le mettre à jour"), ("non", "Pas pour l'instant")))
    col_quatre = titre("À confirmer (fin)") + c7 + c8 + c9 + c10

    return [colonnes(col_mode, col_deux, col_trois, col_quatre)]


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
.fait{margin:1mm 0 2.5mm;padding:0 0 0 5mm;font-size:11.4pt;line-height:1.34}
.fait li{margin-bottom:1.5mm;padding-left:.5mm}
.fait li::marker{color:var(--rouge)}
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
