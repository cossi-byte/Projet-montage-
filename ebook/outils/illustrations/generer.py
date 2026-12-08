#!/usr/bin/env python3
"""Génère les infographies SVG du livre, l'illustration de couverture et les pictogrammes des parties.
Usage : python3 generer.py  (écrit les fichiers .svg dans ce dossier)

Les chiffres reprennent ceux du texte des chapitres : toute modification du texte doit être reportée ici."""
import math, os, random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from dessins import *  # noqa: F401,F403


# ------------------------------------------------------------------ 1. L'Assiette qui protège (chapitre 6)
def fig_assiette():
    s = ouvrir(820, 540) + assiette(285, 268, 200, "a6", seed=5, g=5) + [
        etiquette(285 - 100, 268, "Légumes", "la moitié", 150),
        etiquette(285 + 96, 268 - 88, "Féculents", "un quart", 140, CORAIL_F),
        etiquette(285 + 92, 268 + 64, "Protéines", "un quart", 140, BLEU),
        verre_cote(585, 70), T(616, 218, "De l’eau", 16, 700, "middle"), T(616, 238, "comme boisson", 14, 400, "middle", GRIS),
        orange_fruit(600, 340), T(600, 408, "Un fruit", 16, 700, "middle"), T(600, 428, "entier", 14, 400, "middle", GRIS),
        bouteille_huile(690, 265), T(712, 408, "Huile", 16, 700, "middle"), T(712, 428, "en quantité", 14, 400, "middle", GRIS),
        T(712, 446, "mesurée", 14, 400, "middle", GRIS)]
    ecrire("assiette", s)


# ------------------------------------------------------------------ 2. Version « plat unique » (chapitre 6)
def fig_plat_unique():
    rnd = random.Random(8)
    cx, cy, r = 290, 268, 182
    s = ouvrir(820, 540, defs=(
        '<radialGradient id="pu-rb" cx="50%" cy="50%" r="50%"><stop offset="0.8" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E7DFD2"/></radialGradient>'
        '<radialGradient id="pu-om" cx="50%" cy="50%" r="50%"><stop offset="0.72" stop-color="#000" stop-opacity="0.2"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="pu-pate" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#FFFDF6"/><stop offset="1" stop-color="#E6D9BD"/></radialGradient>'
        f'<clipPath id="pu-sauce"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'))
    s += [f'<circle cx="{cx + 8}" cy="{cy + 14}" r="{r + 58}" fill="url(#pu-om)"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{r + 36}" fill="url(#pu-rb)" stroke="#E0D6C6" stroke-width="1.5"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{r + 8}" fill="#F1ECE3"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#467A36"/>', '<g clip-path="url(#pu-sauce)">']
    for _ in range(170):
        t = rnd.uniform(0, 2 * math.pi); rr = r * math.sqrt(rnd.random())
        x, y = cx + rr * math.cos(t), cy + rr * math.sin(t)
        s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.randint(6, 15)}" ry="{rnd.randint(3, 6)}" '
                 f'transform="rotate({rnd.randint(0, 180)} {x:.0f} {y:.0f})" fill="{rnd.choice(["#2E5E2A", "#5E9B4F", "#24502A", "#6FA555"])}"/>')
    for _ in range(18):
        t = rnd.uniform(0, 2 * math.pi); rr = r * math.sqrt(rnd.uniform(0.05, 0.9))
        s.append(f'<circle cx="{cx + rr * math.cos(t):.0f}" cy="{cy + rr * math.sin(t):.0f}" r="{rnd.uniform(3, 5.5):.1f}" fill="#E0573F" fill-opacity="0.85"/>')
    for _ in range(14):
        t = rnd.uniform(0, 2 * math.pi); rr = r * math.sqrt(rnd.uniform(0.05, 0.9))
        s.append(f'<ellipse cx="{cx + rr * math.cos(t):.0f}" cy="{cy + rr * math.sin(t):.0f}" rx="7" ry="4" fill="#FFFFFF" fill-opacity="0.18"/>')
    s.append("</g>")
    px, py, pr = cx - 0.42 * r, cy - 0.40 * r, 0.42 * r
    s += [ombre(px, py, pr, o=0.22, dx=5, dy=8), f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{pr:.0f}" fill="url(#pu-pate)"/>',
          f'<ellipse cx="{px - 20:.0f}" cy="{py - 22:.0f}" rx="24" ry="14" fill="#FFFFFF" fill-opacity="0.75"/>']
    fx, fy = cx + 0.36 * r, cy + 0.38 * r
    s.append(poisson_entier(fx, fy, -25, 1.3, "pu-ps"))
    s += [etiquette(px, py + pr + 34, "Féculent", "un quart : un poing", 178, CORAIL_F),
          etiquette(cx + 0.36 * r, cy - 0.36 * r, "Légumes en sauce", "la moitié", 196),
          etiquette(fx - 6, fy + 76, "Poisson", "un quart", 140, BLEU),
          verre_cote(600, 90), T(631, 238, "De l’eau", 16, 700, "middle"),
          mangue(640, 352, "pu-mg"), T(640, 420, "Un fruit", 16, 700, "middle"), T(640, 440, "en dessert", 14, 400, "middle", GRIS)]
    ecrire("plat-unique", s)


# ------------------------------------------------------------------ 3. Coupe d'un grain (chapitre 10)
def fig_grain():
    g = ouvrir(820, 470) + [
        T(190, 42, "Coupe d’un grain", 20, 700, "middle", VERT),
        '<path d="M190,70 C280,70 300,200 300,250 C300,330 250,400 190,400 C130,400 80,330 80,250 C80,200 100,70 190,70 Z" fill="#9B6532"/>',
        '<path d="M190,86 C268,86 284,205 284,250 C284,322 240,384 190,384 C140,384 96,322 96,250 C96,205 112,86 190,86 Z" fill="#F6EBCF"/>',
        '<path d="M190,384 C165,384 150,372 146,352 C160,340 220,340 234,352 C230,372 215,384 190,384 Z" fill="#E3AE45"/>',
        '<line x1="292" y1="170" x2="370" y2="120" stroke="#555" stroke-width="1.5"/><circle cx="292" cy="170" r="4" fill="#555"/>',
        T(378, 112, "Le son (l’enveloppe)", 17, 700), T(378, 133, "fibres, vitamines B, minéraux", 15, 400, c=GRIS),
        '<line x1="190" y1="240" x2="370" y2="240" stroke="#555" stroke-width="1.5"/><circle cx="190" cy="240" r="4" fill="#555"/>',
        T(378, 236, "L’amande", 17, 700), T(378, 257, "surtout de l’amidon, un peu de protéines", 15, 400, c=GRIS),
        '<line x1="215" y1="362" x2="370" y2="362" stroke="#555" stroke-width="1.5"/><circle cx="215" cy="362" r="4" fill="#555"/>',
        T(378, 358, "Le germe", 17, 700), T(378, 379, "vitamines B et E, minéraux, bonnes graisses", 15, 400, c=GRIS),
        f'<rect x="40" y="414" width="740" height="44" rx="8" fill="{CORAIL_C}"/>',
        T(410, 433, "Le raffinage retire le son et le germe : on perd la plupart des fibres,", 14.5, 600, "middle", CORAIL_F),
        T(410, 451, "des vitamines B, du fer, du zinc et du magnésium.", 14.5, 600, "middle", CORAIL_F)]
    ecrire("grain", g)


# ------------------------------------------------------------------ 4. Composition des matières grasses (chapitre 12)
def fig_graisses():
    data = [("Huile de colza", 7, 63, 28), ("Huile d’olive", 14, 73, 11), ("Huile de tournesol", 10, 20, 66),
            ("Huile de soja", 15, 23, 58), ("Huile d’arachide", 18, 48, 32), ("Beurre de karité", 45, 45, 6),
            ("Huile de palme", 50, 40, 10), ("Huile de coco", 87, 6, 2), ("Beurre", 63, 26, 4)]
    AUT = "#D9D2C5"
    x0, bw, rh, top = 200, 560, 38, 86
    b = ouvrir(820, top + len(data) * rh + 44)
    lx = x0
    for n, c in [("Saturés", CORAIL), ("Mono-insaturés", VERT_M), ("Polyinsaturés", BLEU), ("Autres", AUT)]:
        b.append(f'<rect x="{lx}" y="22" width="16" height="16" rx="3" fill="{c}"/>')
        b.append(T(lx + 22, 35, n, 14.5, 600))
        lx += 22 + len(n) * 8.6 + 28
    b.append(T(x0, 66, "Composition approximative, en % des matières grasses", 13, 400, c=GRIS))
    for i, (n, sa, mo, po) in enumerate(data):
        y = top + i * rh
        b.append(T(x0 - 12, y + 21, n, 15, 600, "end"))
        x = x0
        for v, c in [(sa, CORAIL), (mo, VERT_M), (po, BLEU), (100 - sa - mo - po, AUT)]:
            w = bw * v / 100
            b.append(f'<rect x="{x:.1f}" y="{y + 4}" width="{w:.1f}" height="{rh - 12}" fill="{c}"/>')
            if v >= 9:
                b.append(T(x + w / 2, y + 22, f"{v} %", 12.5, 700, "middle", "#FFFFFF" if c != AUT else "#555"))
            x += w
    for k in range(0, 101, 25):
        xx = x0 + bw * k / 100
        b.append(f'<line x1="{xx:.0f}" y1="{top - 2}" x2="{xx:.0f}" y2="{top + len(data) * rh - 6}" stroke="#fff" stroke-width="1" stroke-opacity="0.6"/>')
        b.append(T(xx, top + len(data) * rh + 12, f"{k} %", 12, 400, "middle", "#777"))
    ecrire("graisses", b)


# ------------------------------------------------------------------ 5. Le corps en chiffres (chapitre 2)
def silhouette_corps(cx, top, fill, trait):
    formes = [f'<circle cx="{cx}" cy="{top + 42}" r="40"/>',
              f'<rect x="{cx - 14}" y="{top + 74}" width="28" height="24" rx="6"/>',
              f'<rect x="{cx - 62}" y="{top + 92}" width="124" height="214" rx="36"/>',
              f'<rect x="{cx - 90}" y="{top + 98}" width="30" height="186" rx="15" transform="rotate(7 {cx - 79} {top + 110})"/>',
              f'<rect x="{cx + 60}" y="{top + 98}" width="30" height="186" rx="15" transform="rotate(-7 {cx + 79} {top + 110})"/>',
              f'<rect x="{cx - 52}" y="{top + 270}" width="48" height="246" rx="24"/>',
              f'<rect x="{cx + 4}" y="{top + 270}" width="48" height="246" rx="24"/>']
    out = "".join(f.replace("/>", f' fill="{trait}" stroke="{trait}" stroke-width="6"/>') for f in formes)
    return out + "".join(f.replace("/>", f' fill="{fill}"/>') for f in formes)


def fig_corps():
    W, H = 760, 560
    cx, top = 380, 16
    s = ouvrir(W, H) + [silhouette_corps(cx, top, "#E6F0EA", "#B5D0BF")]
    # organes
    s += [f'<ellipse cx="{cx}" cy="{top + 36}" rx="27" ry="19" fill="#F3C4B6"/>',
          f'<path d="M{cx - 20},{top + 38} q5,-8 10,0 t10,0 t10,0 t10,0 M{cx - 14},{top + 28} q6,-6 12,0 t12,0" stroke="#D88E7C" stroke-width="2" fill="none"/>',
          f'<path d="M{cx + 20},{top + 166} C{cx + 8},{top + 156} {cx + 4},{top + 140} {cx + 14},{top + 134} C{cx + 20},{top + 130} {cx + 26},{top + 134} {cx + 28},{top + 140} '
          f'C{cx + 30},{top + 134} {cx + 36},{top + 130} {cx + 42},{top + 134} C{cx + 52},{top + 140} {cx + 48},{top + 156} {cx + 20},{top + 166} Z" fill="{CORAIL}"/>',
          f'<ellipse cx="{cx - 24}" cy="{top + 222}" rx="11" ry="17" fill="#B9604E"/>',
          f'<ellipse cx="{cx + 24}" cy="{top + 222}" rx="11" ry="17" fill="#B9604E"/>',
          f'<path d="M{cx - 34},{top + 252} h68 q12,0 12,11 t-12,11 h-68 q-12,0 -12,11 t12,11 h68" stroke="#E0A07A" stroke-width="14" fill="none" stroke-linecap="round"/>',
          f'<path d="M{cx - 34},{top + 252} h68 q12,0 12,11 t-12,11 h-68 q-12,0 -12,11 t12,11 h68" stroke="#F6CBAA" stroke-width="9" fill="none" stroke-linecap="round"/>']
    gx, gy = 284, top + 222   # globule rouge (bras gauche)
    s += [f'<circle cx="{gx}" cy="{gy}" r="13" fill="#D9442E"/><circle cx="{gx}" cy="{gy}" r="6" fill="#EF7A63"/>']
    for dx, dy in ((0, 0), (12, -6), (10, 9), (-3, 12)):   # cellules (épaule droite)
        s.append(f'<circle cx="{458 + dx}" cy="{top + 128 + dy}" r="7.5" fill="#A9CDB8" stroke="{VERT}" stroke-width="1.5"/>'
                 f'<circle cx="{458 + dx}" cy="{top + 128 + dy}" r="2.4" fill="{VERT}"/>')
    ex, ey = 354, top + 410   # goutte d'eau (jambe)
    s.append(f'<path d="M{ex},{ey - 22} C{ex + 6},{ey - 10} {ex + 16},{ey - 2} {ex + 16},{ey + 8} C{ex + 16},{ey + 18} {ex + 8},{ey + 24} {ex},{ey + 24} '
             f'C{ex - 8},{ey + 24} {ex - 16},{ey + 18} {ex - 16},{ey + 8} C{ex - 16},{ey - 2} {ex - 6},{ey - 10} {ex},{ey - 22} Z" fill="{BLEU_M}"/>'
             f'<path d="M{ex - 8},{ey + 6} q0,8 7,11" stroke="#FFFFFF" stroke-width="2.5" fill="none" stroke-linecap="round"/>')
    cartes = [  # (côté, y, chiffre, lignes, cible, couleur)
        ("g", 18, "20 %", ["de l’énergie consommée", "par le cerveau au repos"], (cx - 27, top + 36), VERT),
        ("g", 148, "120 jours", ["durée de vie d’un", "globule rouge"], (gx - 13, gy), CORAIL_F),
        ("g", 278, "180 litres", ["de plasma filtrés par", "les reins chaque jour"], (cx - 35, top + 222), VERT),
        ("g", 408, "50 à 60 %", ["du poids du corps", "est constitué d’eau"], (ex - 16, ey + 2), BLEU),
        ("d", 18, "330 milliards", ["de cellules remplacées", "chaque jour"], (468, top + 122), CORAIL_F),
        ("d", 148, "100 000", ["battements du cœur", "par jour"], (cx + 46, top + 146), VERT),
        ("d", 278, "Quelques jours", ["pour renouveler la", "paroi de l’intestin"], (cx + 46, top + 263), CORAIL_F),
        ("d", 408, "30 m²", ["de surface interne", "pour l’intestin"], (cx + 46, top + 296), BLEU)]
    for cote, y, chiffre, lignes, (tx, ty), c in cartes:
        x = 14 if cote == "g" else 512
        ax = x + 234 if cote == "g" else x
        s += [carte(x, y, 234, 100), T(x + 18, y + 38, chiffre, 25, 800, c=c), TL(x + 18, y + 64, lignes, 14.5, 400, c=GRIS),
              f'<polyline points="{ax},{y + 50} {ax + (14 if cote == "g" else -14)},{y + 50} {tx:.0f},{ty:.0f}" fill="none" stroke="{ENCRE}" '
              f'stroke-width="1.3" stroke-opacity="0.6"/>', f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="4" fill="{ENCRE}"/>']
    ecrire("corps-chiffres", s)


# ------------------------------------------------------------------ 6. Le voyage d'un repas (chapitre 3)
def fig_digestion():
    W, H = 760, 590
    s = ouvrir(W, H)
    s += [f'<circle cx="380" cy="72" r="48" fill="{VERT_C}" stroke="#B5D0BF" stroke-width="3"/>',
          f'<rect x="362" y="114" width="36" height="34" fill="{VERT_C}"/>',
          f'<path d="M262,196 Q262,150 304,146 L456,146 Q498,150 498,196 L488,566 L272,566 Z" fill="{VERT_C}" stroke="#B5D0BF" stroke-width="3"/>',
          f'<rect x="363" y="112" width="34" height="40" fill="{VERT_C}"/>',
          # bouche
          '<path d="M364,92 Q380,104 396,92" stroke="#B24E39" stroke-width="3.5" fill="none" stroke-linecap="round"/>',
          # œsophage
          '<path d="M380,104 L380,150 C380,182 386,200 402,214" stroke="#E7A190" stroke-width="13" fill="none" stroke-linecap="round"/>',
          '<path d="M380,104 L380,150 C380,182 386,200 402,214" stroke="#F4C1B2" stroke-width="8" fill="none" stroke-linecap="round"/>',
          # foie
          '<path d="M290,214 C304,196 368,194 392,204 C398,222 380,242 354,252 C326,262 298,250 292,236 Z" fill="#B5594A"/>',
          '<path d="M316,214 C330,208 350,208 364,212" stroke="#CF7C6B" stroke-width="3" fill="none" stroke-linecap="round"/>',
          # estomac
          '<path d="M398,206 C422,192 456,200 460,228 C464,258 442,280 414,284 C396,286 386,272 396,260 C404,250 412,242 404,230 Z" fill="#F2A48D" stroke="#D9806A" stroke-width="2.5"/>',
          # côlon
          '<path d="M318,456 L318,326 Q318,302 344,302 L418,302 Q444,302 444,326 L444,452 Q444,484 410,492 L392,496 L386,534" stroke="#C98258" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
          '<path d="M318,456 L318,326 Q318,302 344,302 L418,302 Q444,302 444,326 L444,452 Q444,484 410,492 L392,496 L386,534" stroke="#E9B993" stroke-width="19" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']
    serp = "M352,328 h56" + "".join(" q12,0 12,12 t-12,12 h-56 q-12,0 -12,12 t12,12 h56" for _ in range(3)) + " q12,0 12,12 t-12,12 h-56"
    s += [f'<path d="{serp}" stroke="#E2A47E" stroke-width="15" fill="none" stroke-linecap="round"/>',
          f'<path d="{serp}" stroke="#F7D0B2" stroke-width="10" fill="none" stroke-linecap="round"/>',
          # sang et cellules
          '<path d="M372,206 C384,176 430,182 462,172" stroke="#D9442E" stroke-width="5" fill="none" stroke-linecap="round"/>']
    for dx, dy in ((0, 0), (12, -7), (12, 8), (-1, -13)):
        s.append(f'<circle cx="{468 + dx}" cy="{170 + dy}" r="7.5" fill="#A9CDB8" stroke="{VERT}" stroke-width="1.5"/>'
                 f'<circle cx="{468 + dx}" cy="{170 + dy}" r="2.4" fill="{VERT}"/>')
    etapes = [  # (n, côté, y, titre, lignes, cible)
        (1, "g", 40, "La bouche", ["Les dents broient, la salive", "commence à digérer l’amidon."], (364, 94)),
        (4, "g", 196, "Le foie", ["Il trie, stocke et", "transforme les nutriments."], (300, 226)),
        (6, "g", 352, "Le côlon", ["Les fibres nourrissent les", "bactéries du microbiote."], (318, 404)),
        (5, "d", 40, "Le sang et les cellules", ["Le sang livre l’énergie et", "les matériaux aux cellules."], (478, 166)),
        (2, "d", 186, "L’estomac", ["Le repas y est brassé", "pendant 2 à 4 heures."], (458, 236)),
        (3, "d", 332, "L’intestin grêle", ["Les nutriments passent", "dans le sang."], (420, 382)),
        (7, "d", 478, "L’élimination", ["De la bouche à la sortie :", "1 à 3 jours en général."], (388, 532))]
    for n, cote, y, titre, lignes, (tx, ty) in etapes:
        x = 10 if cote == "g" else 510
        ax = x + 240 if cote == "g" else x
        s += [carte(x, y, 240, 92), pastille(x + 26, y + 30, n), T(x + 50, y + 35, titre, 16, 700, c=VERT),
              TL(x + 18, y + 62, lignes, 14, 400, c=GRIS),
              f'<polyline points="{ax},{y + 46} {ax + (14 if cote == "g" else -14)},{y + 46} {tx},{ty}" fill="none" stroke="{ENCRE}" '
              f'stroke-width="1.3" stroke-opacity="0.6"/>', f'<circle cx="{tx}" cy="{ty}" r="4" fill="{ENCRE}"/>']
    ecrire("digestion", s)


# ------------------------------------------------------------------ 7. La carte des nutriments (chapitre 4)
def icone_nutriment(nom, x, y):
    if nom == "glucides":
        e = "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="5" ry="8" transform="rotate({a} {x + dx} {y + dy})" fill="#D9A55A"/>'
                    for dx, dy, a in ((-6, -10, -25), (6, -10, 25), (-6, 2, -25), (6, 2, 25), (0, -20, 0)))
        return f'<path d="M{x},{y + 20} L{x},{y - 14}" stroke="#B5823E" stroke-width="3" stroke-linecap="round"/>' + e
    if nom == "proteines":
        return (f'<ellipse cx="{x - 6}" cy="{y + 2}" rx="12" ry="15" fill="#FFFDF6" stroke="#D8CDB6" stroke-width="2"/>'
                + haricot(x + 10, y + 10, -30, 1.0))
    if nom == "lipides":
        return (f'<path d="M{x},{y - 18} C{x + 6},{y - 8} {x + 15},{y} {x + 15},{y + 8} C{x + 15},{y + 17} {x + 8},{y + 20} {x},{y + 20} '
                f'C{x - 8},{y + 20} {x - 15},{y + 17} {x - 15},{y + 8} C{x - 15},{y} {x - 6},{y - 8} {x},{y - 18} Z" fill="#E8B54E"/>')
    if nom == "vitamines":
        segs = "".join(f'<line x1="{x}" y1="{y}" x2="{x + 13 * math.cos(math.radians(t)):.1f}" y2="{y + 13 * math.sin(math.radians(t)):.1f}" '
                       f'stroke="#FFE2BC" stroke-width="2"/>' for t in range(0, 360, 45))
        return f'<circle cx="{x}" cy="{y}" r="17" fill="#EE8F2B"/><circle cx="{x}" cy="{y}" r="14" fill="#F7B054"/>' + segs
    if nom == "mineraux":
        return T(x, y + 6, "Ca Fe", 14, 800, "middle", CORAIL_F)
    if nom == "fibres":
        return feuille(x - 2, y + 18, 15, 38, "#4F9A45")
    if nom == "eau":
        return (f'<path d="M{x},{y - 18} C{x + 6},{y - 8} {x + 15},{y} {x + 15},{y + 8} C{x + 15},{y + 17} {x + 8},{y + 20} {x},{y + 20} '
                f'C{x - 8},{y + 20} {x - 15},{y + 17} {x - 15},{y + 8} C{x - 15},{y} {x - 6},{y - 8} {x},{y - 18} Z" fill="{BLEU_M}"/>')
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="7" fill="#6E3A86"/><circle cx="{x + dx - 2}" cy="{y + dy - 2}" r="2" fill="#B58BC8"/>'
                   for dx, dy in ((-7, 4), (7, 4), (0, -7))) + feuille(x + 10, y - 8, 40, 16, "#4F9A45")


def fig_nutriments():
    W = 760
    familles = [
        ("Les macronutriments : l’énergie et les matériaux", VERT, VERT_C, [
            ("glucides", "Glucides", ["Le carburant principal"], ["Céréales, tubercules,", "fruits, légumineuses"]),
            ("proteines", "Protéines", ["Les briques du corps"], ["Légumineuses, poissons,", "œufs, viandes, laitages"]),
            ("lipides", "Lipides", ["Énergie, membranes,", "hormones"], ["Huiles, oléagineux,", "poissons gras"])]),
        ("Les micronutriments : petites quantités, grands rôles", CORAIL_F, CORAIL_C, [
            ("vitamines", "Vitamines", ["Treize régulateurs", "indispensables"], ["Légumes, fruits, céréales", "complètes, poissons"]),
            ("mineraux", "Minéraux", ["Os, sang, nerfs,", "muscles"], ["Feuilles vertes, légumineuses,", "poissons, laitages"])]),
        ("Et aussi", BLEU, BLEU_C, [
            ("fibres", "Fibres", ["Transit, satiété,", "microbiote"], ["Légumes, fruits, légumi-", "neuses, céréales complètes"]),
            ("eau", "Eau", ["Le nutriment oublié"], ["Eau, soupes, fruits", "et légumes"]),
            ("bioactifs", "Composés bioactifs", ["Prometteurs, souvent", "exagérés"], ["Fruits, légumes, épices,", "thé, cacao"])])]
    tw, th, gap = 236, 128, 14
    s = ouvrir(W, 3 * (th + 52) + 6)
    y = 8
    for titre, c, cc, tuiles in familles:
        s.append(T(18, y + 22, titre, 15.5, 700, c=c))
        y += 34
        for i, (ic, nom, role, ex) in enumerate(tuiles):
            x = 18 + i * (tw + gap)
            s += [carte(x, y, tw, th, cc, cc), f'<circle cx="{x + 36}" cy="{y + 40}" r="25" fill="#FFFFFF"/>',
                  icone_nutriment(ic, x + 36, y + 40), T(x + 70, y + 32, nom, 16.5 if len(nom) < 14 else 14.5, 700, c=c),
                  TL(x + 70, y + 52, role, 13.5, 500, c=ENCRE), TL(x + 16, y + 98, ex, 13, 400, c=GRIS, italic=True)]
        y += th + 18
    ecrire("nutriments", s)


# ------------------------------------------------------------------ 8. Les chiffres de la santé (chapitre 24)
def fig_jauges():
    W = 760
    lignes = [
        ("Tension artérielle", "en mmHg", [("Optimale", VERT_M, "moins de 120/80"), ("Normale haute", AMBRE, "120-139 / 80-89"),
                                            ("Hypertension*", CORAIL, "140/90 ou plus"), ("Très élevée", ROUGE, "180/110 ou plus")],
         ["120/80", "140/90", "180/110"]),
        ("Glycémie à jeun", "en g/L", [("Normale", VERT_M, "moins de 1,10"), ("Prédiabète", AMBRE, "1,10 à 1,25"),
                                        ("Diabète*", CORAIL, "1,26 ou plus")], ["1,10", "1,26"]),
        ("Tour de taille", "femmes, en cm", [("Normal", VERT_M, "jusqu’à 80"), ("Risque augmenté", AMBRE, "plus de 80"),
                                              ("Risque très augmenté", CORAIL, "plus de 88")], ["80", "88"]),
        ("Tour de taille", "hommes, en cm", [("Normal", VERT_M, "jusqu’à 94"), ("Risque augmenté", AMBRE, "plus de 94"),
                                              ("Risque très augmenté", CORAIL, "plus de 102")], ["94", "102"]),
        ("IMC", "adultes, en kg/m²", [("Maigreur", BLEU_M, "moins de 18,5"), ("Normale", VERT_M, "18,5 à 24,9"),
                                       ("Surpoids", AMBRE, "25 à 29,9"), ("Obésité", CORAIL, "30 ou plus")], ["18,5", "25", "30"])]
    x0, x1, rh = 200, 742, 92
    s = ouvrir(W, 18 + len(lignes) * rh + 34)
    for i, (titre, unite, segs, seuils) in enumerate(lignes):
        y = 18 + i * rh
        s += [T(18, y + 44, titre, 16.5, 700, c=VERT), T(18, y + 64, unite, 13.5, 400, c=GRIS)]
        n = len(segs); w = (x1 - x0) / n
        for j, (nom, c, plage) in enumerate(segs):
            x = x0 + j * w
            coins = f'rx="8"' if j in (0, n - 1) else ''
            s.append(f'<rect x="{x:.1f}" y="{y + 30}" width="{w - 3:.1f}" height="30" {coins} fill="{c}"/>')
            if 0 < j < n - 1 or n == 1:
                pass
            s.append(T(x + (w - 3) / 2, y + 50, nom, 13.5, 700, "middle", ENCRE if c in (AMBRE, BLEU_M) else "#FFFFFF"))
            s.append(T(x + (w - 3) / 2, y + 79, plage, 13, 400, "middle", GRIS))
        for j, seuil in enumerate(seuils):
            xs = x0 + (j + 1) * w - 1.5
            s += [f'<line x1="{xs:.1f}" y1="{y + 22}" x2="{xs:.1f}" y2="{y + 64}" stroke="{ENCRE}" stroke-width="1.5"/>',
                  T(xs, y + 17, seuil, 13, 700, "middle", ENCRE)]
    s.append(T(18, 18 + len(lignes) * rh + 18, "* Diagnostic posé par un professionnel de santé, après plusieurs mesures ou un examen de confirmation.",
               12.5, 400, c=GRIS, italic=True))
    ecrire("chiffres-sante", s)


# ------------------------------------------------------------------ 9. Le sel (chapitre 33)
def fig_sel():
    W, H = 760, 450
    s = ouvrir(W, H)
    # cuillère à café rase
    s += [ombre(112, 150, 66, 44, o=0.1, dx=3, dy=5),
          '<rect x="158" y="140" width="96" height="16" rx="8" transform="rotate(-10 158 148)" fill="#D5DADD" stroke="#AEB4B9" stroke-width="2"/>',
          '<ellipse cx="112" cy="150" rx="66" ry="44" fill="#DDE1E4" stroke="#AEB4B9" stroke-width="2.5"/>',
          '<ellipse cx="112" cy="148" rx="56" ry="35" fill="#FFFFFF"/>']
    rnd = random.Random(3)
    for _ in range(60):
        t = rnd.uniform(0, 2 * math.pi); rr = math.sqrt(rnd.random())
        s.append(f'<rect x="{112 + 50 * rr * math.cos(t):.1f}" y="{148 + 30 * rr * math.sin(t):.1f}" width="2.4" height="2.4" fill="#C9CED2"/>')
    s += [T(130, 236, "1 cuillère à café rase", 16, 700, "middle", ENCRE), T(130, 268, "≈ 5 g de sel", 26, 800, "middle", CORAIL_F),
          TL(130, 296, ["c’est le maximum pour", "toute la journée,", "tout compris (OMS)"], 14, 400, "middle", GRIS)]
    # budget sel
    x0, g = 300, 84  # 1 g = 84 px
    s.append(T(x0, 34, "Ce que représentent quelques sources de sel", 15.5, 700, c=VERT))
    for k in range(6):
        xx = x0 + k * g
        s += [f'<line x1="{xx}" y1="58" x2="{xx}" y2="368" stroke="{SABLE}" stroke-width="1"/>',
              T(xx, 52, f"{k} g", 12.5, 700 if k == 5 else 600, "middle", CORAIL_F if k == 5 else GRIS)]
    xl = x0 + 5 * g
    s += [f'<line x1="{xl}" y1="58" x2="{xl}" y2="372" stroke="{CORAIL_F}" stroke-width="2.5" stroke-dasharray="7 5"/>']
    sources = [("Une pincée de sel", 0.5, "≈ 0,5 g"), ("Un cube de bouillon de 4 g", 2.0, "≈ 2 g"),
               ("Une cuillère à soupe de sauce soja", 2.15, "plus de 2 g"), ("Une baguette de pain", 3.9, "près de 4 g")]
    y = 82
    for nom, v, lab in sources:
        s += [T(x0, y, nom, 14.5, 500), f'<rect x="{x0}" y="{y + 8}" width="{v * g:.0f}" height="20" rx="5" fill="{CORAIL}"/>',
              T(x0 + v * g + 8, y + 24, lab, 14, 700, c=CORAIL_F)]
        y += 62
    s += [T(x0, y, "Consommation moyenne d’un adulte dans le monde", 14.5, 500),
          f'<rect x="{x0}" y="{y + 8}" width="{5 * g + 22}" height="22" rx="5" fill="{ROUGE}"/>',
          f'<path d="M{x0 + 5 * g + 22},{y + 6} l14,13 l-14,13 Z" fill="{ROUGE}"/>',
          T(x0 + 12, y + 24, "plus du double du repère, soit plus de 10 g", 13, 700, c="#FFFFFF"),
          T(xl - 6, 392, "repère maximal : 5 g", 13, 700, "end", CORAIL_F)]
    s += [f'<rect x="18" y="{H - 46}" width="{W - 36}" height="34" rx="8" fill="{BLEU_C}"/>',
          T(W / 2, H - 23, "Sur les étiquettes : sodium × 2,5 = sel. Par exemple, 0,8 g de sodium correspond à 2 g de sel.", 14, 600, "middle", BLEU)]
    ecrire("sel", s)


# ------------------------------------------------------------------ 10. Le sucre des boissons (chapitre 35)
def morceau(x, y, plein=True, s=24):
    if plein:
        return (f'<polygon points="{x},{y} {x + 5},{y - 5} {x + s + 5},{y - 5} {x + s},{y}" fill="#F3EEE6" stroke="#CBC2B2" stroke-width="1.2"/>'
                f'<polygon points="{x + s},{y} {x + s + 5},{y - 5} {x + s + 5},{y + s - 5} {x + s},{y + s}" fill="#E3DACB" stroke="#CBC2B2" stroke-width="1.2"/>'
                f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="#FFFFFF" stroke="#CBC2B2" stroke-width="1.2"/>'
                f'<circle cx="{x + 7}" cy="{y + 8}" r="1.2" fill="#DDD5C7"/><circle cx="{x + 16}" cy="{y + 15}" r="1.2" fill="#DDD5C7"/>')
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="none" stroke="#B9AE9B" stroke-width="1.5" '
            f'stroke-dasharray="4 3"/>')


def icone_boisson(kind, x, y):
    if kind == "canette":
        return (f'<rect x="{x - 12}" y="{y - 22}" width="24" height="44" rx="5" fill="{CORAIL}"/>'
                f'<rect x="{x - 9}" y="{y - 25}" width="18" height="5" rx="2" fill="#B9BEC2"/><rect x="{x - 12}" y="{y - 6}" width="24" height="9" fill="#FFFFFF" fill-opacity="0.5"/>')
    if kind == "energie":
        return (f'<rect x="{x - 9}" y="{y - 25}" width="18" height="50" rx="4" fill="{BLEU}"/>'
                f'<path d="M{x + 2},{y - 14} L{x - 5},{y + 2} L{x + 1},{y + 2} L{x - 2},{y + 14} L{x + 6},{y - 3} L{x},{y - 3} Z" fill="#FFFFFF"/>')
    if kind == "bouteille":
        return (f'<rect x="{x - 4}" y="{y - 26}" width="8" height="7" rx="2" fill="#6F7B76"/>'
                f'<path d="M{x - 5},{y - 19} L{x + 5},{y - 19} L{x + 11},{y - 8} L{x + 11},{y + 22} Q{x + 11},{y + 25} {x + 8},{y + 25} L{x - 8},{y + 25} Q{x - 11},{y + 25} {x - 11},{y + 22} L{x - 11},{y - 8} Z" fill="#D9934A"/>'
                f'<rect x="{x - 11}" y="{y}" width="22" height="10" fill="#FFFFFF" fill-opacity="0.5"/>')
    if kind == "brique":
        return (f'<path d="M{x - 12},{y - 14} L{x - 6},{y - 24} L{x + 6},{y - 24} L{x + 12},{y - 14} L{x + 12},{y + 24} L{x - 12},{y + 24} Z" fill="#F0A24A"/>'
                f'<circle cx="{x}" cy="{y + 6}" r="7" fill="#FFFFFF" fill-opacity="0.6"/><rect x="{x + 3}" y="{y - 32}" width="3" height="10" fill="#6F7B76"/>')
    if kind == "jus":
        return (f'<path d="M{x - 13},{y - 20} L{x + 13},{y - 20} L{x + 10},{y + 24} L{x - 10},{y + 24} Z" fill="#FFFFFF" stroke="#B9C3C8" stroke-width="1.5"/>'
                f'<path d="M{x - 11.5},{y - 8} L{x + 11.5},{y - 8} L{x + 9},{y + 22} L{x - 9},{y + 22} Z" fill="#F4A13A"/>')
    if kind == "tasse":
        return (f'<path d="M{x - 15},{y - 8} L{x + 11},{y - 8} L{x + 8},{y + 16} Q{x + 7},{y + 20} {x + 3},{y + 20} L{x - 9},{y + 20} Q{x - 13},{y + 20} {x - 13},{y + 16} Z" fill="#FFFFFF" stroke="#9E8B76" stroke-width="2"/>'
                f'<path d="M{x + 10},{y - 2} q10,0 9,8 q-1,7 -11,6" fill="none" stroke="#9E8B76" stroke-width="2"/>'
                f'<ellipse cx="{x - 2}" cy="{y - 7}" rx="11" ry="2.5" fill="#8C5A35"/>'
                f'<path d="M{x - 6},{y - 14} q-3,-5 0,-10 M{x + 2},{y - 14} q-3,-5 0,-10" stroke="#B9AE9B" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    return (f'<path d="M{x - 13},{y - 20} L{x + 13},{y - 20} L{x + 10},{y + 24} L{x - 10},{y + 24} Z" fill="#FFFFFF" stroke="#8DB9CF" stroke-width="1.8"/>'
            f'<path d="M{x - 11.5},{y - 6} L{x + 11.5},{y - 6} L{x + 9},{y + 22} L{x - 9},{y + 22} Z" fill="#BFDDEC"/>')


def fig_sucre():
    W = 760
    boissons = [("canette", "Soda au cola", "canette de 33 cl", 7, 7, "7 morceaux"),
                ("energie", "Boisson énergisante", "canette de 25 cl", 5, 6, "5 à 6"),
                ("bouteille", "Thé glacé industriel", "bouteille de 50 cl", 4, 7, "4 à 7"),
                ("brique", "Nectar de fruits", "25 cl", 5, 7, "5 à 7"),
                ("jus", "Jus « 100 % pur jus »", "verre de 25 cl", 4, 5, "4 à 5"),
                ("tasse", "Thé ou café sucré", "3 cuillères de sucre", 3, 3, "3"),
                ("eau", "Eau", "à volonté", 0, 0, "0")]
    x0, pas, rh, top = 330, 34, 60, 78
    H = top + len(boissons) * rh + 44
    s = ouvrir(W, H)
    xl = x0 + 5 * pas - 5
    s += [f'<rect x="{x0 - 12}" y="{top - 30}" width="{5 * pas + 7}" height="{len(boissons) * rh + 18}" rx="8" fill="{VERT_C}"/>',
          T(x0 - 6, 26, "Repère idéal pour toute la journée :", 14, 700, c=VERT),
          T(x0 - 6, 45, "moins de 25 g de sucres libres, soit environ 5 morceaux (OMS)", 13.5, 400, c=VERT),
          f'<line x1="{xl}" y1="{top - 30}" x2="{xl}" y2="{top + len(boissons) * rh - 12}" stroke="{VERT}" stroke-width="2" stroke-dasharray="6 4"/>']
    for i, (ic, nom, vol, mn, mx, lab) in enumerate(boissons):
        y = top + i * rh
        s += [icone_boisson(ic, 40, y + 12), T(80, y + 10, nom, 15.5, 700), T(80, y + 29, vol, 13, 400, c=GRIS)]
        for k in range(mx):
            s.append(morceau(x0 + k * pas, y, k < mn))
        if mx == 0:
            s.append(T(x0, y + 18, "aucun sucre", 14, 600, c=VERT, italic=True))
        s.append(T(x0 + 8 * pas + 8, y + 18, lab, 16, 800, c=CORAIL_F if mx >= 5 else (VERT if mx == 0 else ENCRE)))
    s += [morceau(18, H - 30, True, 16),
          T(46, H - 17, "1 morceau de sucre ≈ 5 g. Valeurs moyennes : lisez l’étiquette de vos boissons.", 13, 400, c=GRIS)]
    ecrire("sucre-boissons", s)


# ------------------------------------------------------------------ 11. La boucle de l'habitude (chapitre 53)
def icone_habitude(kind, x, y):
    if kind == "declencheur":
        return (f'<path d="M{x - 14},{y + 8} C{x - 14},{y - 18} {x + 14},{y - 18} {x + 14},{y + 8} L{x + 18},{y + 13} L{x - 18},{y + 13} Z" fill="#FFFFFF"/>'
                f'<circle cx="{x}" cy="{y + 18}" r="4" fill="#FFFFFF"/><circle cx="{x}" cy="{y - 17}" r="3" fill="#FFFFFF"/>')
    if kind == "routine":
        return (f'<path d="M{x - 15},{y} A15,15 0 0 1 {x + 12},{y - 9}" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path d="M{x + 15},{y} A15,15 0 0 1 {x - 12},{y + 9}" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path d="M{x + 5},{y - 15} L{x + 15},{y - 10} L{x + 9},{y - 1} Z" fill="#FFFFFF"/>'
                f'<path d="M{x - 5},{y + 15} L{x - 15},{y + 10} L{x - 9},{y + 1} Z" fill="#FFFFFF"/>')
    pts = " ".join(f"{x + (17 if k % 2 == 0 else 7) * math.cos(math.radians(-90 + k * 36)):.1f},"
                   f"{y + (17 if k % 2 == 0 else 7) * math.sin(math.radians(-90 + k * 36)):.1f}" for k in range(10))
    return f'<polygon points="{pts}" fill="#FFFFFF"/>'


def boucle(cx, cyc, titre, ex, centre, uid):
    R = 92
    noeuds = [("declencheur", "Déclencheur", BLEU, -90), ("routine", "Routine", CORAIL, 30), ("recompense", "Récompense", VERT_M, 150)]
    s = [T(cx, 28, titre, 16, 700, "middle", VERT)]
    for a0, a1 in ((-90, 30), (30, 150), (150, 270)):
        b0, b1 = math.radians(a0 + 30), math.radians(a1 - 30)
        s.append(f'<path d="M{cx + R * math.cos(b0):.1f},{cyc + R * math.sin(b0):.1f} A{R},{R} 0 0 1 {cx + R * math.cos(b1):.1f},{cyc + R * math.sin(b1):.1f}" '
                 f'stroke="{GRIS}" stroke-width="2.5" fill="none" marker-end="url(#{uid})"/>')
    for (kind, nom, c, a), (l1, l2) in zip(noeuds, ex):
        x, y = cx + R * math.cos(math.radians(a)), cyc + R * math.sin(math.radians(a))
        s += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="36" fill="{c}"/>', icone_habitude(kind, x, y)]
        if kind == "declencheur":
            s += [T(x, y - 66, nom, 14.5, 700, "middle", c), T(x, y - 48, f"{l1} {l2}", 13, 400, "middle", GRIS, italic=True)]
        else:
            s += [T(x, y + 62, nom, 14.5, 700, "middle", c), TL(x, y + 80, [l1, l2], 13, 400, "middle", GRIS, italic=True)]
    s.append(TL(cx, cyc - 4, centre, 13, 600, "middle", ENCRE))
    return s


def fig_habitude():
    W, H = 760, 450
    s = ouvrir(W, H, defs=fleche_defs("hb-f"))
    s += boucle(190, 232, "Une habitude installée",
                [("rentrer du travail", "fatigué"), ("soda et biscuits", "à la boutique"), ("le plaisir du sucre,", "la détente")],
                ["répétée, elle devient", "automatique"], "hb-f")
    s.append(f'<line x1="380" y1="20" x2="380" y2="388" stroke="{SABLE}" stroke-width="1.5"/>')
    s += boucle(570, 232, "Une nouvelle habitude : « si… alors… »",
                [("si j’ai faim à 16 h", "au bureau…"), ("…alors la banane et", "les arachides apportées"), ("faim calmée, fierté", "de cocher la case")],
                ["66 jours en moyenne", "pour l’automatiser"], "hb-f")
    s += [f'<rect x="18" y="{H - 46}" width="{W - 36}" height="34" rx="8" fill="{VERT_C}"/>',
          T(W / 2, H - 23, "Commencez petit et pardonnez-vous les oublis : ils n’empêchent pas l’habitude de se former.",
            13.5, 600, "middle", VERT)]
    ecrire("habitude", s)


# ------------------------------------------------------------------ 12. Lire une étiquette (chapitre 55)
def fig_etiquette():
    W, H = 760, 590
    s = ouvrir(W, H)
    # face avant du paquet
    s += [f'<ellipse cx="150" cy="404" rx="112" ry="9" fill="#000" fill-opacity="0.08"/>',
          '<path d="M42,62 L232,62 L252,48 L62,48 Z" fill="#C7DCEB"/>', '<path d="M232,62 L252,48 L252,388 L232,402 Z" fill="#A9C7DC"/>',
          '<rect x="42" y="62" width="190" height="340" fill="#DCEAF5"/>',
          T(137, 104, "CÉRÉALES", 20, 800, "middle", BLEU), T(137, 126, "du matin", 17, 400, "middle", BLEU, italic=True),
          '<ellipse cx="137" cy="300" rx="70" ry="22" fill="#FFFFFF"/>', '<path d="M67,300 Q70,356 137,358 Q204,356 207,300 Z" fill="#FFFFFF" stroke="#C9D6E0" stroke-width="2"/>']
    rnd = random.Random(6)
    for _ in range(26):
        x, y = rnd.uniform(82, 192), rnd.uniform(288, 306)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(5, 8):.1f}" fill="{rnd.choice(["#C98A45", "#B5743A", "#D9A05A"])}"/>')
    badges = [("Riche en", "vitamines", 96, 172, CORAIL), ("Source", "de fibres", 182, 196, VERT_M), ("Céréales", "complètes", 100, 236, BLEU_M)]
    for l1, l2, x, y, c in badges:
        s += [f'<circle cx="{x}" cy="{y}" r="36" fill="{c}"/>', T(x, y - 3, l1, 12.5, 700, "middle", "#FFFFFF"), T(x, y + 13, l2, 12.5, 700, "middle", "#FFFFFF")]
    s += [pastille(222, 150, 3, 14, CORAIL_F, size=14), T(137, 432, "Face avant", 14, 700, "middle", GRIS)]
    # dos : ingrédients et tableau
    x0 = 300
    s += [carte(x0, 30, 440, 382, "#FFFFFF", "#BDB3A3", 6), T(x0 + 18, 60, "Ingrédients :", 15, 800),
          f'<text x="{x0 + 18}" y="84" font-size="13.5" fill="{ENCRE}">céréales complètes 45 % (blé, avoine), '
          f'<tspan font-weight="800" fill="{CORAIL_F}">sucre</tspan>, farine de riz,</text>',
          f'<text x="{x0 + 18}" y="104" font-size="13.5" fill="{ENCRE}"><tspan font-weight="800" fill="{CORAIL_F}">sirop de glucose</tspan>, '
          f'huile de tournesol, cacao maigre 4 %, sel,</text>',
          T(x0 + 18, 124, "arômes, vitamines (B1, B2, B6) et fer.", 13.5),
          pastille(x0 + 422, 70, 1, 14, CORAIL_F, size=14)]
    s += [T(x0 + 18, 166, "Valeurs nutritionnelles", 14.5, 800), T(x0 + 422, 166, "pour 100 g", 13.5, 700, "end"),
          f'<line x1="{x0 + 18}" y1="176" x2="{x0 + 422}" y2="176" stroke="{ENCRE}" stroke-width="2"/>']
    tab = [("Énergie", "1 640 kJ / 388 kcal", False), ("Matières grasses", "4,5 g", False), ("   dont acides gras saturés", "1,1 g", False),
           ("Glucides", "76 g", False), ("   dont sucres", "28 g", True), ("Fibres alimentaires", "7 g", False),
           ("Protéines", "8,5 g", False), ("Sel", "0,85 g", False)]
    y = 198
    for nom, val, fort in tab:
        if fort:
            s.append(f'<rect x="{x0 + 12}" y="{y - 17}" width="416" height="25" rx="4" fill="{CORAIL_C}"/>')
        s += [T(x0 + 18, y, nom.strip(), 13.5, 700 if fort else 400, c=CORAIL_F if fort else ENCRE) if not nom.startswith(" ")
              else T(x0 + 34, y, nom.strip(), 13.5, 700 if fort else 400, c=CORAIL_F if fort else ENCRE),
              T(x0 + 422, y, val, 13.5, 800 if fort else 500, "end", CORAIL_F if fort else ENCRE),
              f'<line x1="{x0 + 18}" y1="{y + 9}" x2="{x0 + 422}" y2="{y + 9}" stroke="{SABLE}" stroke-width="1"/>']
        y += 26
    s += [pastille(x0 + 440, 302, 2, 14, CORAIL_F, size=14), pastille(x0 + 440, 354, 4, 14, BLEU, size=14),
          pastille(x0 + 440, 380, 5, 14, BLEU, size=14), T(x0 + 220, 402, "Dos du paquet (exemple fictif)", 13, 600, "middle", GRIS)]
    notes = [(1, CORAIL_F, "Le sucre arrive en 2e position", "et revient sous un autre nom."),
             (2, CORAIL_F, "28 g de sucres pour 100 g : élevé", "(plus de 22,5 g), plus d’un quart du produit."),
             (3, CORAIL_F, "Les promesses de la face avant", "ne disent rien du sucre."),
             (4, BLEU, "Sel 0,85 g : teneur moyenne", "(entre 0,3 et 1,5 g pour 100 g)."),
             (5, BLEU, "Fibres 7 g : riche en fibres", "(6 g ou plus pour 100 g).")]
    for i, (n, c, l1, l2) in enumerate(notes):
        x = 18 + (i % 2) * 372 if i < 4 else 18
        y = 458 + (i // 2) * 44
        s += [pastille(x + 14, y + 4, n, 13, c, size=13), T(x + 36, y, l1, 13.5, 700), T(x + 36, y + 18, l2, 13, 400, c=GRIS)]
    ecrire("etiquette", s)


# ------------------------------------------------------------------ 13. Les âges de la vie (chapitre 57)
def icone_age(k, x, y):
    b = 'stroke="#FFFFFF" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if k == 0:
        return (f'<path d="M{x},{y + 13} C{x - 16},{y + 2} {x - 17},{y - 10} {x - 9},{y - 13} C{x - 4},{y - 15} {x},{y - 10} {x},{y - 7} '
                f'C{x},{y - 10} {x + 4},{y - 15} {x + 9},{y - 13} C{x + 17},{y - 10} {x + 16},{y + 2} {x},{y + 13} Z" {b}/>')
    if k == 1:
        return (f'<path d="M{x},{y - 16} C{x + 5},{y - 7} {x + 12},{y - 1} {x + 12},{y + 6} C{x + 12},{y + 13} {x + 6},{y + 16} {x},{y + 16} '
                f'C{x - 6},{y + 16} {x - 12},{y + 13} {x - 12},{y + 6} C{x - 12},{y - 1} {x - 5},{y - 7} {x},{y - 16} Z" {b}/>')
    if k == 2:
        return (f'<circle cx="{x}" cy="{y + 2}" r="14" {b}/><path d="M{x - 2},{y - 12} q6,-6 8,1" {b}/>'
                f'<circle cx="{x - 5}" cy="{y}" r="1.6" fill="#FFFFFF"/><circle cx="{x + 5}" cy="{y}" r="1.6" fill="#FFFFFF"/>'
                f'<path d="M{x - 5},{y + 7} q5,4 10,0" {b}/>')
    if k == 3:
        return f'<path d="M{x - 16},{y} L{x + 16},{y} C{x + 16},{y + 12} {x + 8},{y + 16} {x},{y + 16} C{x - 8},{y + 16} {x - 16},{y + 12} {x - 16},{y} Z" {b}/><path d="M{x + 6},{y - 4} L{x + 16},{y - 17}" {b}/>'
    if k == 4:
        return (f'<path d="M{x},{y - 6} C{x - 4},{y - 12} {x - 16},{y - 11} {x - 15},{y + 2} C{x - 14},{y + 14} {x - 5},{y + 18} {x},{y + 15} '
                f'C{x + 5},{y + 18} {x + 14},{y + 14} {x + 15},{y + 2} C{x + 16},{y - 11} {x + 4},{y - 12} {x},{y - 6} Z" {b}/>'
                f'<path d="M{x},{y - 6} C{x},{y - 11} {x + 2},{y - 15} {x + 6},{y - 17}" {b}/>')
    return f'<path d="M{x + 2},{y + 18} L{x + 2},{y - 8} C{x + 2},{y - 18} {x - 12},{y - 18} {x - 12},{y - 8}" {b}/>'


def fig_ages():
    W, H = 800, 290
    etapes = [("Grossesse", "", ["Acide folique,", "fer, iode,", "calcium"], VERT),
              ("Allaitement", "", ["Repas réguliers,", "boire selon sa", "soif, sel iodé"], VERT_M),
              ("De 0 à 6 mois", "", ["Lait maternel", "seul, sans eau", "ni tisane"], BLEU),
              ("De 6 mois", "à 2 ans", ["Bouillies", "épaisses,", "aliments variés,", "allaitement", "poursuivi"], BLEU_M),
              ("Enfants et", "adolescents", ["Petit-déjeuner,", "eau, une heure", "d’activité", "par jour"], CORAIL),
              ("Personnes", "âgées", ["Protéines à", "chaque repas,", "boire sans", "attendre la soif"], CORAIL_F)]
    s = ouvrir(W, H)
    xs = [70 + i * 132 for i in range(6)]
    s.append(f'<line x1="{xs[0]}" y1="60" x2="{xs[-1]}" y2="60" stroke="{SABLE}" stroke-width="6" stroke-linecap="round"/>')
    for i, (t1, t2, lignes, c) in enumerate(etapes):
        x = xs[i]
        s += [f'<circle cx="{x}" cy="60" r="36" fill="{c}" stroke="{FOND}" stroke-width="5"/>', icone_age(i, x, 60)]
        if t2:
            s += [T(x, 122, t1, 14.5, 700, "middle", c), T(x, 140, t2, 14.5, 700, "middle", c)]
        else:
            s.append(T(x, 131, t1, 14.5, 700, "middle", c))
        s.append(carte(x - 62, 154, 124, 5 * 16.5 + 26, "#FFFFFF", SABLE, 8))
        y0 = 154 + 13 + (5 - len(lignes)) * 16.5 / 2 + 12.5
        s.append(TL(x, y0, lignes, 12.8, 400, "middle", ENCRE, lh=1.29))
    ecrire("ages-vie", s)


# ------------------------------------------------------------------ 14. Le programme de 30 jours (chapitre 59)
def fig_programme():
    W, H = 760, 366
    semaines = [("Observer", "et s’hydrater", "Jours 1 à 7", ["Journal alimentaire", "Mes chiffres santé", "L’eau comme boisson"], BLEU),
                ("Ajouter", "", "Jours 8 à 14", ["Deux fruits entiers", "Des légumineuses", "Des céréales complètes"], VERT_M),
                ("Réduire", "", "Jours 15 à 21", ["Le demi-cube", "Une journée sans soda", "Moins de friture"], CORAIL),
                ("Organiser", "et ancrer", "Jours 22 à 30", ["Le planning des repas", "Préparer ses bases", "Bouger 30 minutes"], VERT)]
    s = ouvrir(W, H)
    cw, gap = 166, 12
    xs = [18 + i * (cw + gap) + cw / 2 for i in range(4)]
    s += [f'<path d="M{xs[0] - 60},62 L{W - 34},62" stroke="#CFC6B6" stroke-width="18" stroke-linecap="round"/>',
          f'<path d="M{xs[0] - 50},62 L{W - 44},62" stroke="#FFFFFF" stroke-width="2.5" stroke-dasharray="12 10"/>',
          f'<path d="M{W - 30},64 L{W - 30},16" stroke="{ENCRE}" stroke-width="3" stroke-linecap="round"/>',
          f'<path d="M{W - 29},18 L{W - 4},26 L{W - 29},36 Z" fill="{CORAIL_F}"/>']
    for i, (t1, t2, jours, actions, c) in enumerate(semaines):
        x = xs[i]
        s += [f'<circle cx="{x}" cy="62" r="30" fill="{c}" stroke="{FOND}" stroke-width="4"/>',
              T(x, 58, "SEMAINE", 9.5, 700, "middle", "#FFFFFF", ls=1), T(x, 78, str(i + 1), 20, 800, "middle", "#FFFFFF"),
              carte(x - cw / 2, 104, cw, 248, "#FFFFFF", SABLE, 10), T(x, 134, t1, 17, 800, "middle", c)]
        y = 134
        if t2:
            y += 20; s.append(T(x, y, t2, 17, 800, "middle", c))
        s.append(T(x, y + 22, jours, 13, 600, "middle", GRIS))
        for j, a in enumerate(actions):
            yy = 210 + j * 44
            s += [f'<circle cx="{x - cw / 2 + 22}" cy="{yy - 5}" r="9" fill="{c}" fill-opacity="0.18"/>',
                  f'<path d="M{x - cw / 2 + 17},{yy - 5} l4,4 l7,-8" stroke="{c}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']
            mots = a.split(" ")
            if len(a) > 16:
                coupe = max(k for k in range(1, len(mots)) if len(" ".join(mots[:k])) <= 16)
                s.append(TL(x - cw / 2 + 38, yy, [" ".join(mots[:coupe]), " ".join(mots[coupe:])], 13.2, 500, c=ENCRE, lh=1.25))
            else:
                s.append(T(x - cw / 2 + 38, yy, a, 13.2, 500, c=ENCRE))
    ecrire("programme-30-jours", s)


# ------------------------------------------------------------------ 15. Les portions avec la main (annexe B)
def fig_mains():
    W, H = 800, 300
    s = ouvrir(W, H)
    cols = [(main_deux, "Deux mains en coupe", ["une portion", "de légumes"]),
            (main_poing, "Un poing", ["une portion de féculents", "ou de légumineuses cuits"]),
            (main_paume, "La paume", ["une portion de poisson,", "viande, œufs ou tofu"]),
            (main_creux, "Le creux d’une main", ["une poignée d’oléagineux,", "environ 30 g"]),
            (main_pouce, "Le pouce", ["une cuillère à soupe", "de matière grasse"])]
    for i, (f, titre, lignes) in enumerate(cols):
        x = 80 + i * 160
        s += [f'<circle cx="{x}" cy="106" r="70" fill="#FFFFFF"/>', f(x, 112 if f is not main_paume else 104),
              T(x, 214, titre, 14.5, 700, "middle", VERT), TL(x, 236, lignes, 13, 400, "middle", GRIS)]
    ecrire("portions-main", s)


# ------------------------------------------------------------------ 16. Couverture
def fig_couverture():
    W, H = 800, 660
    s = ouvrir(W, H, fond=None)
    s.append('<circle cx="400" cy="340" r="306" fill="#E6EFE8"/>')
    rnd = random.Random(21)
    # éléments autour de l'assiette
    s.append(brin(36, 196, 58, 170, "#3F7F35"))
    s.append(brin(120, 30, 148, 120, "#4C8C3A"))
    s.append(bol_pois_chiches(58, 372, 82))
    s.append(citron_moitie(118, 590, 56))
    s.append(verre_dessus(708, 120, 64))
    s.append(avocat(728, 392, 18, 1.12))
    s += [tomate_entiere(650, 600, 23), tomate_entiere(694, 622, 20), tomate_entiere(612, 640, 18)]
    s.append(brin(760, 560, -130, 110, "#4C8C3A"))
    for _ in range(9):
        x, y = rnd.choice([(rnd.uniform(200, 300), rnd.uniform(600, 650)), (rnd.uniform(560, 640), rnd.uniform(40, 90)),
                           (rnd.uniform(10, 150), rnd.uniform(470, 520))])
        s.append(pois_chiche(x, y, 7))
    for _ in range(40):
        x, y = rnd.choice([(rnd.uniform(160, 340), rnd.uniform(590, 655)), (rnd.uniform(520, 660), rnd.uniform(20, 100))])
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="2.6" ry="1.5" transform="rotate({rnd.randint(0, 180)} {x:.1f} {y:.1f})" fill="#E9D9B8"/>')
    s += assiette(400, 340, 200, "cv", seed=5, g=3)
    ecrire("couverture-assiette", s)


# ------------------------------------------------------------------ 17. Pictogrammes des parties
def pictos():
    for nom, svg in PICTOS.items():
        open(f"{nom}.svg", "w", encoding="utf-8").write(svg)


if __name__ == "__main__":
    for f in (fig_assiette, fig_plat_unique, fig_grain, fig_graisses, fig_corps, fig_digestion, fig_nutriments, fig_jauges,
              fig_sel, fig_sucre, fig_habitude, fig_etiquette, fig_ages, fig_programme, fig_mains, fig_couverture, pictos):
        f()
    print("SVG générés :", ", ".join(sorted(f[:-4] for f in os.listdir(".") if f.endswith(".svg"))))
