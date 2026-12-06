#!/usr/bin/env python3
"""Génère les infographies SVG du livre (chapitres 6, 10 et 12).
Usage : python3 generer.py  (écrit les fichiers .svg dans ce dossier)"""
import math, random, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
random.seed(7)
V = "#2E6B4F"; T = "#B5523B"; O = "#D9A441"; FOND = "#FBF6EE"

def txt(x, y, t, size=16, w="600", anchor="start", c="#333"):
    return (f'<text x="{x}" y="{y}" font-family="Inter, sans-serif" font-size="{size}" '
            f'font-weight="{w}" text-anchor="{anchor}" fill="{c}">{t}</text>')

def leaf(x, y, a, s=1.0, c=V):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a}) scale({s})">'
            f'<path d="M-34,0 Q0,-17 34,0 Q0,17 -34,0 Z" fill="{c}"/>'
            f'<path d="M-30,0 L30,0" stroke="#CFE3D3" stroke-width="1.6"/></g>')

def bean(x, y, a, c="#8E3F2C"):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="10" ry="6.5" transform="rotate({a} {x:.0f} {y:.0f})" fill="{c}"/>'

def label(x, y, t1, t2, w=150):
    return (f'<rect x="{x-w/2:.0f}" y="{y-26}" width="{w}" height="50" rx="25" fill="#FFFFFF" fill-opacity="0.93"/>'
            + txt(f"{x:.0f}", y-4, t1, 19, "700", "middle", "#1f3b2e")
            + txt(f"{x:.0f}", y+16, t2, 14.5, "400", "middle", "#444"))

def fish(x, y, a, s=1.0, c="#9A4A33", stroke="none"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({a}) scale({s})">'
            f'<path d="M-46,0 Q-10,-24 30,0 Q-10,24 -46,0 Z" fill="{c}" stroke="{stroke}" stroke-width="2"/>'
            f'<path d="M28,0 L50,-16 L50,16 Z" fill="{c}" stroke="{stroke}" stroke-width="2"/>'
            f'<circle cx="-32" cy="-4" r="3" fill="#fff"/></g>')

def glass(x, y, h=120, w=62):
    return (f'<path d="M{x},{y} L{x+w},{y} L{x+w-8},{y+h} L{x+8},{y+h} Z" fill="#DCEFF7" stroke="#8CC3DA" stroke-width="2.5"/>'
            f'<path d="M{x+4},{y+28} L{x+w-4},{y+28} L{x+w-8.5},{y+h-3} L{x+8.5},{y+h-3} Z" fill="#9CD3EA"/>')

def bottle(x, y):
    return (f'<rect x="{x+14}" y="{y}" width="16" height="16" rx="3" fill="{V}"/>'
            f'<path d="M{x+12},{y+16} L{x+32},{y+16} L{x+40},{y+40} L{x+40},{y+110} Q{x+40},{y+118} {x+32},{y+118} '
            f'L{x+12},{y+118} Q{x+4},{y+118} {x+4},{y+110} L{x+4},{y+40} Z" fill="#F7E7B4" stroke="#C9A64B" stroke-width="2.5"/>'
            f'<path d="M{x+6},{y+78} L{x+38},{y+78} L{x+38},{y+110} Q{x+38},{y+116} {x+32},{y+116} L{x+12},{y+116} '
            f'Q{x+6},{y+116} {x+6},{y+110} Z" fill="#E5BE4E"/>')

def orange(x, y, r=34):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F39A2B"/><circle cx="{x-10}" cy="{y-10}" r="{r*0.28:.0f}" fill="#F7B65C"/>'
            f'<path d="M{x},{y-r} q8,-16 26,-14 q-8,14 -26,14 Z" fill="{V}"/>')

def mango(x, y):
    return ('<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#7DB24A"/><stop offset="0.35" stop-color="#F2B233"/>'
            '<stop offset="1" stop-color="#E9692C"/></linearGradient></defs>'
            f'<g transform="translate({x},{y}) rotate(-20)">'
            '<path d="M-44,4 C-46,-30 -6,-44 22,-36 C50,-28 56,6 40,26 C24,44 -10,44 -28,34 C-38,28 -43,18 -44,4 Z" fill="url(#mg)"/>'
            '<path d="M18,-37 q4,-12 14,-16" stroke="#6B4A2B" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            '<path d="M30,-50 q22,-8 30,6 q-20,6 -30,-6 Z" fill="#2E6B4F"/></g>')

def svg_open(w, h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
            f'<rect width="{w}" height="{h}" fill="{FOND}"/>']

def plate(cx, cy, r, labels=True):
    s = [f'<ellipse cx="{cx}" cy="{cy+r+30}" rx="{r*0.9:.0f}" ry="14" fill="#000" fill-opacity="0.07"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r+22}" fill="#FFFFFF" stroke="#E2D9CA" stroke-width="2"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r+6}" fill="none" stroke="#EFE8DC" stroke-width="2"/>',
         f'<path d="M{cx},{cy-r} A{r},{r} 0 0 0 {cx},{cy+r} Z" fill="#8DBF98"/>',
         f'<path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 0 1 {cx+r},{cy} Z" fill="#F0CF83"/>',
         f'<path d="M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0 1 {cx},{cy+r} Z" fill="#E49A82"/>']
    pts = [(-0.62,-0.55,30),(-0.35,-0.78,-20),(-0.80,-0.12,70),(-0.75,0.38,-35),(-0.42,0.72,15),
           (-0.20,-0.45,60),(-0.18,0.45,-60),(-0.55,0.05,10)]
    for i, (dx, dy, a) in enumerate(pts):
        s.append(leaf(cx+dx*r, cy+dy*r, a, 0.95, [V, "#3F8A5E", "#24573F"][i % 3]))
    for dx, dy in [(-0.82,-0.42), (-0.30,0.18)]:
        x, y = cx+dx*r, cy+dy*r
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="#D9442E"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#F07A5E"/>')
    for _ in range(70):
        ang = random.uniform(5, 85); rr = random.uniform(0.18, 0.93)*r
        x = cx+rr*math.cos(math.radians(ang)); y = cy-rr*math.sin(math.radians(ang))
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3.4" transform="rotate({random.randint(0,180)} {x:.1f} {y:.1f})" fill="#C9962F"/>')
    for _ in range(30):
        ang = random.uniform(8, 82); rr = random.uniform(0.2, 0.92)*r
        x = cx+rr*math.cos(math.radians(ang)); y = cy+rr*math.sin(math.radians(ang))
        if (x-cx) > 0.30*r and (y-cy) > 0.52*r: continue   # place du poisson
        s.append(bean(x, y, random.randint(0, 180)))
    s.append(fish(cx+0.55*r, cy+0.70*r, -30, 0.95))
    if labels:
        s += [label(cx-0.5*r, cy, "Légumes", "la moitié"),
              label(cx+0.47*r, cy-0.42*r, "Féculents", "un quart", 140),
              label(cx+0.42*r, cy+0.30*r, "Protéines", "un quart", 140)]
    return s

# 1. L'Assiette qui protège (chapitre 6)
W, H = 820, 540
s = svg_open(W, H) + plate(285, 262, 205) + [
    glass(585, 70), txt(616, 218, "De l’eau", 16, "700", "middle"), txt(616, 238, "comme boisson", 14, "400", "middle"),
    orange(600, 340), txt(600, 408, "Un fruit", 16, "700", "middle"), txt(600, 428, "entier", 14, "400", "middle"),
    bottle(690, 265), txt(712, 408, "Huile", 16, "700", "middle"), txt(712, 428, "en quantité", 14, "400", "middle"),
    txt(712, 446, "mesurée", 14, "400", "middle"), '</svg>']
open('assiette.svg', 'w').write("\n".join(s))

# 2. Version « plat unique » (chapitre 6)
cx, cy, r = 290, 262, 190
s = svg_open(W, H) + [
    f'<ellipse cx="{cx}" cy="{cy+r+40}" rx="{r*0.9:.0f}" ry="14" fill="#000" fill-opacity="0.07"/>',
    f'<circle cx="{cx}" cy="{cy}" r="{r+30}" fill="#C8693F" stroke="#9E4D2D" stroke-width="4"/>',
    f'<circle cx="{cx}" cy="{cy}" r="{r+8}" fill="#A5552F"/>', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3F7D4B"/>']
for _ in range(60):
    ang = random.uniform(0, 360); rr = random.uniform(0, 0.95)*r
    x = cx+rr*math.cos(math.radians(ang)); y = cy+rr*math.sin(math.radians(ang))
    s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.randint(6,14)}" ry="{random.randint(3,6)}" '
             f'transform="rotate({random.randint(0,180)} {x:.0f} {y:.0f})" fill="{random.choice(["#2A5E36","#5E9B5F","#24502F"])}"/>')
for _ in range(10):
    ang = random.uniform(0, 360); rr = random.uniform(0.1, 0.9)*r
    x = cx+rr*math.cos(math.radians(ang)); y = cy+rr*math.sin(math.radians(ang))
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#D9442E" fill-opacity="0.8"/>')
px, py = cx-0.42*r, cy-0.40*r
s.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{0.40*r:.0f}" fill="#F4EEDD" stroke="#E2D6B8" stroke-width="3"/>'
         f'<ellipse cx="{px-18:.0f}" cy="{py-20:.0f}" rx="26" ry="16" fill="#FFFFFF" fill-opacity="0.8"/>')
fx, fy = cx+0.40*r, cy+0.40*r
s.append(fish(fx, fy, -25, 1.45, "#B0703F", "#7E4A25"))
s += [label(px, py+0.40*r+36, "Pâte", "un quart : un poing", 176),
      label(cx+0.34*r, cy-0.34*r, "Sauce aux feuilles", "la moitié", 196),
      label(fx-6, fy+74, "Poisson", "un quart", 140),
      glass(600, 90), txt(631, 238, "De l’eau", 16, "700", "middle"),
      mango(640, 352), txt(640, 420, "Une mangue", 16, "700", "middle"), txt(640, 440, "en dessert", 14, "400", "middle"), '</svg>']
open('plat-unique.svg', 'w').write("\n".join(s))

# 3. Coupe d'un grain de céréale (chapitre 10)
W2, H2 = 820, 470
g = svg_open(W2, H2) + [
    txt(190, 42, "Coupe d’un grain", 20, "700", "middle", "#1f3b2e"),
    '<path d="M190,70 C280,70 300,200 300,250 C300,330 250,400 190,400 C130,400 80,330 80,250 C80,200 100,70 190,70 Z" fill="#9B6532"/>',
    '<path d="M190,86 C268,86 284,205 284,250 C284,322 240,384 190,384 C140,384 96,322 96,250 C96,205 112,86 190,86 Z" fill="#F6EBCF"/>',
    '<path d="M190,384 C165,384 150,372 146,352 C160,340 220,340 234,352 C230,372 215,384 190,384 Z" fill="#E7B53C"/>',
    '<line x1="292" y1="170" x2="370" y2="120" stroke="#555" stroke-width="1.5"/><circle cx="292" cy="170" r="4" fill="#555"/>',
    txt(378, 112, "Le son (l’enveloppe)", 17, "700"), txt(378, 133, "fibres, vitamines B, minéraux", 15, "400"),
    '<line x1="190" y1="240" x2="370" y2="240" stroke="#555" stroke-width="1.5"/><circle cx="190" cy="240" r="4" fill="#555"/>',
    txt(378, 236, "L’amande", 17, "700"), txt(378, 257, "surtout de l’amidon, un peu de protéines", 15, "400"),
    '<line x1="215" y1="362" x2="370" y2="362" stroke="#555" stroke-width="1.5"/><circle cx="215" cy="362" r="4" fill="#555"/>',
    txt(378, 358, "Le germe", 17, "700"), txt(378, 379, "vitamines B et E, minéraux, bonnes graisses", 15, "400"),
    f'<rect x="40" y="414" width="740" height="44" rx="8" fill="{T}" fill-opacity="0.12"/>',
    txt(410, 433, "Le raffinage retire le son et le germe : on perd la plupart des fibres,", 14.5, "600", "middle", "#7a2f1f"),
    txt(410, 451, "des vitamines B, du fer, du zinc et du magnésium.", 14.5, "600", "middle", "#7a2f1f"), '</svg>']
open('grain.svg', 'w').write("\n".join(g))

# 4. Composition des matières grasses (chapitre 12) — valeurs du tableau du chapitre 12
data = [("Huile de colza",7,63,28),("Huile d’olive",14,73,11),("Huile de tournesol",10,20,66),("Huile de soja",15,23,58),
        ("Huile d’arachide",18,48,32),("Beurre de karité",45,45,6),("Huile de palme",50,40,10),("Huile de coco",87,6,2),("Beurre",63,26,4)]
W3 = 820; x0 = 200; bw = 560; rh = 38; top = 86; H3 = top+len(data)*rh+44
b = svg_open(W3, H3)
lx = x0
for n, c in [("Saturés",T),("Mono-insaturés",O),("Polyinsaturés",V),("Autres","#D9D2C5")]:
    b.append(f'<rect x="{lx}" y="22" width="16" height="16" rx="3" fill="{c}"/>'); b.append(txt(lx+22, 35, n, 14.5, "600"))
    lx += 22+len(n)*8.6+28
b.append(txt(x0, 66, "Composition approximative, en % des matières grasses", 13, "400", "start", "#666"))
for i, (n, sa, mo, po) in enumerate(data):
    y = top+i*rh; b.append(txt(x0-12, y+21, n, 15, "600", "end")); x = x0
    for v, c in [(sa,T),(mo,O),(po,V),(100-sa-mo-po,"#D9D2C5")]:
        w = bw*v/100
        b.append(f'<rect x="{x:.1f}" y="{y+4}" width="{w:.1f}" height="{rh-12}" fill="{c}"/>')
        if v >= 9: b.append(txt(f"{x+w/2:.1f}", y+22, f"{v} %", 12.5, "700", "middle", "#fff" if c != "#D9D2C5" else "#555"))
        x += w
for k in range(0, 101, 25):
    xx = x0+bw*k/100
    b.append(f'<line x1="{xx:.0f}" y1="{top-2}" x2="{xx:.0f}" y2="{top+len(data)*rh-6}" stroke="#fff" stroke-width="1" stroke-opacity="0.6"/>')
    b.append(txt(f"{xx:.0f}", top+len(data)*rh+12, f"{k} %", 12, "400", "middle", "#777"))
b.append('</svg>')
open('graisses.svg', 'w').write("\n".join(b))
# 5. Assiette décorative pour la couverture (sans étiquettes, fond transparent)
random.seed(11)
c = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 560" width="560" height="560">'] + plate(280, 266, 228, labels=False) + ['</svg>']
open('couverture-assiette.svg', 'w').write("\n".join(c))
print("SVG générés : assiette, plat-unique, grain, graisses, couverture-assiette")
