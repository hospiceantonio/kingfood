#!/usr/bin/env python3
"""Redessine le logo KING FOOD en vectoriel, pour l'impression.

    python3 outils/vectoriser-logo.py            → écrit logo-kingfood.svg

Le seul logo disponible est une image de 600 × 600 pixels (qr/logo-hd.png) : imprimée en grand sur
la couverture du livret, elle tombe à 180 points par pouce et ses contours deviennent flous.
Le logo n'a que deux couleurs à plat, un disque jaune et un dessin noir : on en relève les contours
(bibliothèque potracer, portage Python de Potrace) pour obtenir un tracé net à toutes les tailles.

Dépendances : pip install potracer pymupdf numpy ; ImageMagick (convert) pour l'agrandissement.
Si le restaurant fournit un jour son logo d'origine en vectoriel, il remplace avantageusement ce fichier."""
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import potrace
import pymupdf

ICI = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ICI.parent / "qr" / "logo-hd.png"
SORTIE = ICI / "logo-kingfood.svg"
AGRANDISSEMENT = 4          # on relève les contours sur une image lissée quatre fois plus grande
NOIR = "#000000"


def charger(chemin):
    pm = pymupdf.Pixmap(str(chemin))
    return np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, pm.n)


def trace(masque):
    """Contours d'un masque booléen → attribut « d » d'un chemin SVG (règle pair-impair)."""
    # potracer trace les zones « noires » d'une image, c'est-à-dire les valeurs fausses d'un tableau booléen
    courbes = potrace.Bitmap(np.logical_not(masque)).trace(turdsize=8, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY, alphamax=1.0,
                                           opticurve=True, opttolerance=0.2)
    f = lambda v: f"{v / AGRANDISSEMENT:.2f}".rstrip("0").rstrip(".")
    d = []
    for courbe in courbes:
        d.append(f"M{f(courbe.start_point.x)} {f(courbe.start_point.y)}")
        for s in courbe.segments:
            if s.is_corner:
                d.append(f"L{f(s.c.x)} {f(s.c.y)}L{f(s.end_point.x)} {f(s.end_point.y)}")
            else:
                d.append(f"C{f(s.c1.x)} {f(s.c1.y)} {f(s.c2.x)} {f(s.c2.y)} {f(s.end_point.x)} {f(s.end_point.y)}")
        d.append("Z")
    return "".join(d), len(courbes)


def main():
    petit = charger(SOURCE)
    cote = petit.shape[0]
    with tempfile.TemporaryDirectory() as tmp:
        grand_png = pathlib.Path(tmp) / "grand.png"
        subprocess.run(["convert", str(SOURCE), "-filter", "Lanczos", "-resize", f"{AGRANDISSEMENT * 100}%", str(grand_png)], check=True)
        grand = charger(grand_png)
    alpha = grand[..., 3].astype(int)
    luminance = grand[..., :3].astype(int).sum(axis=2) / 3
    opaque = alpha >= 128
    sombre = opaque & (luminance < 105)                      # le dessin noir ; le jaune a une luminance d'environ 150
    jaunes = petit[(petit[..., 3] == 255) & (petit[..., 0] > 200) & (petit[..., 2] < 60)][:, :3]
    r, v, b = (int(x) for x in np.median(jaunes, axis=0))
    jaune = f"#{r:02X}{v:02X}{b:02X}"
    d_fond, n_fond = trace(opaque)                            # la silhouette entière, remplie en jaune
    d_noir, n_noir = trace(sombre)                            # le dessin noir, posé dessus
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cote} {cote}">\n'
           f'<title>Logo KING FOOD</title>\n'
           f'<path fill="{jaune}" fill-rule="evenodd" d="{d_fond}"/>\n'
           f'<path fill="{NOIR}" fill-rule="evenodd" d="{d_noir}"/>\n</svg>\n')
    SORTIE.write_text(svg, encoding="utf-8")
    print(f"{SORTIE.name} : jaune {jaune}, {n_fond} contour(s) de silhouette, {n_noir} contours noirs, {len(svg) // 1024} Ko")

    # contrôle : le tracé, remis en image à la taille d'origine, doit recouvrir le logo d'origine
    rendu = pymupdf.open(str(SORTIE))[0].get_pixmap(matrix=pymupdf.Matrix(1, 1), alpha=True)
    img = np.frombuffer(rendu.samples, dtype=np.uint8).reshape(rendu.height, rendu.width, rendu.n)
    if img.shape[:2] != petit.shape[:2]:
        sys.exit(f"contrôle impossible : rendu {img.shape[:2]}, logo {petit.shape[:2]}")
    classe = lambda a: np.where(a[..., 3] < 128, 0, np.where(a[..., :3].astype(int).sum(axis=2) / 3 < 105, 1, 2))   # fond, noir, jaune
    ecart = (classe(img) != classe(petit)).mean() * 100
    print(f"contrôle : {ecart:.2f} % de pixels classés autrement que sur le logo d'origine (fond, noir, jaune)")
    if ecart > 1.5:
        sys.exit("le tracé s'écarte trop du logo d'origine")


if __name__ == "__main__":
    main()
