"""Bibliothèque de dessins vectoriels pour les infographies du livre (aliments, mains, pictogrammes).

Palette volontairement neutre, sans référence à un drapeau : vert profond, corail, bleu ardoise,
crème, et les couleurs naturelles des aliments."""
import math, random

VERT = "#2D6250"; VERT_M = "#5E9C7A"; VERT_C = "#E4EFE8"
CORAIL = "#E07A5F"; CORAIL_F = "#B24E39"; CORAIL_C = "#FBE9E3"
BLEU = "#3D6A8C"; BLEU_M = "#7FA8C6"; BLEU_C = "#E3EDF5"
ENCRE = "#22302A"; GRIS = "#5F6762"; FOND = "#FAF6F0"; SABLE = "#E6DCCB"
AMBRE = "#EFAE5E"; ROUGE = "#B4412F"

STYLE = '<style>text{font-family:Inter,"DejaVu Sans",sans-serif}</style>'
VERTS_FEUILLES = ["#3E7D3A", "#4F9A45", "#2F6B34", "#67A84F", "#5B8F3B", "#477F2E"]


# ------------------------------------------------------------------ outils

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")


def T(x, y, t, size=15, w=400, anchor="start", c=ENCRE, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    l = f' letter-spacing="{ls}"' if ls else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{w}" '
            f'text-anchor="{anchor}" fill="{c}"{st}{l}>{esc(t)}</text>')


def TL(x, y, lignes, size=15, w=400, anchor="start", c=ENCRE, lh=1.32, italic=False):
    return "".join(T(x, y + i * size * lh, l, size, w, anchor, c, italic) for i, l in enumerate(lignes))


def ouvrir(w, h, fond=FOND, defs=""):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">', STYLE]
    if defs:
        s.append(f"<defs>{defs}</defs>")
    if fond:
        s.append(f'<rect width="{w}" height="{h}" fill="{fond}"/>')
    return s


def ecrire(nom, s):
    open(nom + ".svg", "w", encoding="utf-8").write("\n".join(s + ["</svg>"]))


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(a[k] + (b[k] - a[k]) * t):02X}" for k in range(3))


def carte(x, y, w, h, fill="#FFFFFF", stroke=SABLE, r=12, sw=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def pastille(x, y, n, r=15, fill=CORAIL, c="#FFFFFF", size=15):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'
            + T(x, y + size * 0.36, str(n), size, 700, "middle", c))


def fleche_defs(uid, c=GRIS):
    return (f'<marker id="{uid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 Z" fill="{c}"/></marker>')


def ombre(x, y, rx, ry=None, o=0.13, dx=2, dy=3):
    ry = rx if ry is None else ry
    return f'<ellipse cx="{x + dx:.1f}" cy="{y + dy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#000" fill-opacity="{o}"/>'


# ------------------------------------------------------------------ aliments

def feuille(x, y, a, L, c):
    """Feuille large, base en (x, y), longueur L, orientée selon l'angle a."""
    s = L / 63
    v = mix(c, "#FFFFFF", 0.35)
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f}) scale({s:.3f})">'
            f'<path d="M0,0 C-15,-5 -26,-22 -24,-38 C-22,-53 -11,-61 0,-63 C11,-61 22,-53 24,-38 C26,-22 15,-5 0,0 Z" fill="{c}"/>'
            f'<path d="M0,-2 L0,-56 M0,-16 L-13,-29 M0,-16 L13,-29 M0,-32 L-11,-44 M0,-32 L11,-44" stroke="{v}" '
            f'stroke-width="{2 / max(s, 0.4):.1f}" fill="none" stroke-linecap="round"/></g>')


def tomate(x, y, r, rot=0):
    """Demi-tomate cerise vue de dessus."""
    s = [ombre(x, y, r), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#D83A2E"/>',
         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.84:.1f}" fill="#EF5B47"/>']
    for k in range(3):
        a = math.radians(rot + k * 120)
        ex, ey = x + 0.43 * r * math.cos(a), y + 0.43 * r * math.sin(a)
        s.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{0.3 * r:.1f}" ry="{0.19 * r:.1f}" '
                 f'transform="rotate({rot + k * 120 + 90:.0f} {ex:.1f} {ey:.1f})" fill="#F8A48C"/>')
        for j in (-1, 0, 1):
            b = a + j * 0.32
            s.append(f'<circle cx="{x + 0.44 * r * math.cos(b):.1f}" cy="{y + 0.44 * r * math.sin(b):.1f}" '
                     f'r="{0.055 * r + 0.5:.1f}" fill="#FCE3B4"/>')
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.13 * r:.1f}" fill="#F7836B"/>')
    return "".join(s)


def tomate_entiere(x, y, r):
    calice = " ".join(f"{x + 0.42 * r * math.cos(math.radians(a)):.1f},{y - 0.15 * r + 0.42 * r * math.sin(math.radians(a)):.1f} "
                      f"{x + 0.1 * r * math.cos(math.radians(a + 36)):.1f},{y - 0.15 * r + 0.1 * r * math.sin(math.radians(a + 36)):.1f}"
                      for a in range(-90, 270, 72))
    return (ombre(x, y, r, o=0.16, dx=3, dy=4) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#D7372B"/>'
            f'<circle cx="{x - 0.15 * r:.1f}" cy="{y + 0.1 * r:.1f}" r="{0.82 * r:.1f}" fill="#E54A3A"/>'
            f'<ellipse cx="{x - 0.38 * r:.1f}" cy="{y - 0.32 * r:.1f}" rx="{0.24 * r:.1f}" ry="{0.14 * r:.1f}" '
            f'transform="rotate(-35 {x - 0.38 * r:.1f} {y - 0.32 * r:.1f})" fill="#FFFFFF" fill-opacity="0.45"/>'
            f'<polygon points="{calice}" fill="#4D8A2F"/>')


def concombre(x, y, r):
    s = [ombre(x, y, r), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#3E7A35"/>',
         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.88:.1f}" fill="#DCEBBE"/>',
         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.56:.1f}" fill="#C5DD9C"/>']
    for k in range(8):
        a = k * 45
        ex = x + 0.37 * r * math.cos(math.radians(a)); ey = y + 0.37 * r * math.sin(math.radians(a))
        s.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{0.1 * r:.1f}" ry="{0.055 * r:.1f}" '
                 f'transform="rotate({a + 90} {ex:.1f} {ey:.1f})" fill="#F4F8E6"/>')
    return "".join(s)


def carotte(x, y, r):
    s = [ombre(x, y, r), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#EC7F22"/>',
         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.72:.1f}" fill="#F39A3C"/>']
    for k in range(8):
        a = math.radians(k * 45 + 10)
        s.append(f'<line x1="{x + 0.34 * r * math.cos(a):.1f}" y1="{y + 0.34 * r * math.sin(a):.1f}" '
                 f'x2="{x + 0.66 * r * math.cos(a):.1f}" y2="{y + 0.66 * r * math.sin(a):.1f}" stroke="#F7B867" stroke-width="1"/>')
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.3:.1f}" fill="#F7B867"/>')
    return "".join(s)


def chou(x, y, a, L):
    """Lanière de chou violet."""
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f})">'
            f'<path d="M0,0 q{L * 0.5:.1f},{-L * 0.32:.1f} {L:.1f},0" stroke="#6B2C7C" stroke-width="{max(3.2, L * 0.12):.1f}" '
            f'fill="none" stroke-linecap="round"/>'
            f'<path d="M{L * 0.1:.1f},{-L * 0.04:.1f} q{L * 0.4:.1f},{-L * 0.26:.1f} {L * 0.8:.1f},0" stroke="#B279C4" '
            f'stroke-width="1.3" fill="none" stroke-linecap="round"/></g>')


def brocoli(x, y, r, rot=0):
    a = math.radians(rot)
    sx, sy = x + 0.85 * r * math.cos(a), y + 0.85 * r * math.sin(a)
    s = [ombre(x, y, r * 1.05), f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{0.5 * r:.1f}" ry="{0.3 * r:.1f}" '
                                f'transform="rotate({rot} {sx:.1f} {sy:.1f})" fill="#A2CB7E"/>']
    cols = ["#2F6B2C", "#3B7D36", "#2A5F28"]
    pts = [(0, 0)] + [(0.55 * r * math.cos(math.radians(k * 60 + 15)), 0.55 * r * math.sin(math.radians(k * 60 + 15))) for k in range(6)]
    for i, (dx, dy) in enumerate(pts):
        s.append(f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="{0.45 * r:.1f}" fill="{cols[i % 3]}"/>')
        for k in range(3):
            b = math.radians(k * 120 + i * 40)
            s.append(f'<circle cx="{x + dx + 0.2 * r * math.cos(b):.1f}" cy="{y + dy + 0.2 * r * math.sin(b):.1f}" '
                     f'r="{0.07 * r:.1f}" fill="#5FA052"/>')
    return "".join(s)


def grain_riz(x, y, a, c, k=1.0):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{4.6 * k:.1f}" ry="{2.3 * k:.1f}" '
            f'transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="{c}"/>')


def pois_chiche(x, y, r=7):
    return (ombre(x, y, r, o=0.12, dx=1, dy=1.5) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#D9AC6B"/>'
            f'<circle cx="{x - 0.25 * r:.1f}" cy="{y - 0.25 * r:.1f}" r="{0.5 * r:.1f}" fill="#EBCB92"/>'
            f'<circle cx="{x + 0.45 * r:.1f}" cy="{y + 0.4 * r:.1f}" r="{0.12 * r:.1f}" fill="#B98848"/>')


def haricot(x, y, a, k=1.0, c="#8A2A28"):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f}) scale({k:.2f})">'
            f'<path d="M-10,0 C-10,-6 -4,-7 0,-5 C4,-7 10,-6 10,0 C10,6 4,7.5 0,7.5 C-4,7.5 -10,6 -10,0 Z" fill="{c}"/>'
            f'<ellipse cx="-3.5" cy="-0.5" rx="3.2" ry="1.6" fill="#FFFFFF" fill-opacity="0.25"/></g>')


def persil(x, y, k=1.0, c="#4A8A2C"):
    return "".join(f'<circle cx="{x + dx * k:.1f}" cy="{y + dy * k:.1f}" r="{2.6 * k:.1f}" fill="{c}"/>'
                   for dx, dy in ((0, -2.5), (-2.4, 1.6), (2.4, 1.6)))


def filet_poisson(x, y, a, L, uid):
    s = L / 130
    corps = "M-62,-12 C-40,-30 34,-30 60,-12 C68,-6 68,8 60,14 C34,30 -40,30 -62,12 C-70,6 -70,-6 -62,-12 Z"
    marques = "".join(f'<line x1="{dx - 20}" y1="-30" x2="{dx + 20}" y2="30" stroke="#7E4B2E" stroke-width="6" '
                      f'stroke-opacity="0.5" stroke-linecap="round"/>' for dx in range(-50, 61, 22))
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f}) scale({s:.3f})">'
            f'<clipPath id="{uid}"><path d="{corps}"/></clipPath>'
            f'<path d="{corps}" fill="#000" fill-opacity="0.15" transform="translate(3,5)"/>'
            f'<path d="{corps}" fill="#E3A675"/>'
            f'<path d="{corps}" fill="#F0C59C" transform="scale(0.82,0.7)"/>'
            f'<g clip-path="url(#{uid})">{marques}</g></g>')


def poisson_entier(x, y, a, k, uid):
    corps = "M-72,0 C-52,-28 18,-32 50,-9 L80,-28 C74,-10 74,10 80,28 L50,9 C18,32 -52,28 -72,0 Z"
    marques = "".join(f'<line x1="{dx - 12}" y1="-30" x2="{dx + 12}" y2="30" stroke="#5E3520" stroke-width="5" '
                      f'stroke-opacity="0.45" stroke-linecap="round"/>' for dx in range(-40, 41, 20))
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f}) scale({k:.2f})">'
            f'<clipPath id="{uid}"><path d="{corps}"/></clipPath>'
            f'<path d="{corps}" fill="#000" fill-opacity="0.16" transform="translate(3,6)"/>'
            f'<path d="{corps}" fill="#B9784A"/>'
            f'<path d="M-60,4 C-40,20 14,22 44,8 C14,14 -40,12 -60,4 Z" fill="#D8A274"/>'
            f'<g clip-path="url(#{uid})">{marques}</g>'
            f'<path d="M-46,-14 Q-40,0 -46,14" stroke="#7A4A2A" stroke-width="2.5" fill="none"/>'
            f'<circle cx="-58" cy="-4" r="4.5" fill="#FFFFFF"/><circle cx="-58" cy="-4" r="2.2" fill="#2B2B2B"/></g>')


def citron_quartier(x, y, a, r):
    segs = "".join(f'<line x1="0" y1="0" x2="{0.8 * r * math.cos(math.radians(t)):.1f}" '
                   f'y2="{-0.8 * r * math.sin(math.radians(t)):.1f}" stroke="#FFF2BC" stroke-width="1.6"/>' for t in (45, 90, 135))
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f})">'
            f'<path d="M{-r:.1f},0 A{r:.1f},{r:.1f} 0 0 1 {r:.1f},0 Z" fill="#000" fill-opacity="0.14" transform="translate(2,3)"/>'
            f'<path d="M{-r:.1f},0 A{r:.1f},{r:.1f} 0 0 1 {r:.1f},0 Z" fill="#EDBE2C"/>'
            f'<path d="M{-0.86 * r:.1f},0 A{0.86 * r:.1f},{0.86 * r:.1f} 0 0 1 {0.86 * r:.1f},0 Z" fill="#F8DE76"/>{segs}</g>')


def citron_moitie(x, y, r):
    segs = "".join(f'<path d="M{x:.1f},{y:.1f} L{x + 0.8 * r * math.cos(math.radians(t)):.1f},{y + 0.8 * r * math.sin(math.radians(t)):.1f}" '
                   f'stroke="#FFF4CC" stroke-width="{0.05 * r:.1f}"/>' for t in range(0, 360, 40))
    return (ombre(x, y, r, o=0.16, dx=4, dy=6) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EDBE2C"/>'
            f'<circle cx="{x}" cy="{y}" r="{0.9 * r:.1f}" fill="#FFF4CC"/>'
            f'<circle cx="{x}" cy="{y}" r="{0.82 * r:.1f}" fill="#F7D854"/>{segs}'
            f'<circle cx="{x}" cy="{y}" r="{0.1 * r:.1f}" fill="#FFF4CC"/>'
            f'<ellipse cx="{x - 0.35 * r:.1f}" cy="{y - 0.4 * r:.1f}" rx="{0.25 * r:.1f}" ry="{0.1 * r:.1f}" '
            f'transform="rotate(-40 {x - 0.35 * r:.1f} {y - 0.4 * r:.1f})" fill="#FFFFFF" fill-opacity="0.5"/>')


def oeuf_moitie(x, y, a, r):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f})">'
            f'<ellipse cx="2" cy="3" rx="{r:.1f}" ry="{0.76 * r:.1f}" fill="#000" fill-opacity="0.13"/>'
            f'<ellipse cx="0" cy="0" rx="{r:.1f}" ry="{0.76 * r:.1f}" fill="#FFFDF6" stroke="#ECE4D2" stroke-width="1.2"/>'
            f'<circle cx="{0.08 * r:.1f}" cy="0" r="{0.44 * r:.1f}" fill="#F2AE35"/>'
            f'<circle cx="{-0.04 * r:.1f}" cy="{-0.1 * r:.1f}" r="{0.2 * r:.1f}" fill="#F7C65E"/></g>')


def brin(x, y, a, L, c="#3F7F35"):
    """Brin d'herbe aromatique (persil plat, basilic)."""
    s = [f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f})">',
         f'<path d="M0,0 Q{L * 0.08:.1f},{-L * 0.5:.1f} 0,{-L:.1f}" stroke="#5E8F3A" stroke-width="3" fill="none" stroke-linecap="round"/>']
    for i in range(6):
        t = 0.2 + i * 0.14
        py = -L * t
        sz = L * (0.2 - i * 0.017)
        for side in (-1, 1):
            s.append(feuille(L * 0.04 * t * (1 - t) * 4, py, side * 55, sz, c))
    s.append(feuille(0, -L * 0.98, 0, L * 0.17, c))
    s.append("</g>")
    return "".join(s)


def avocat(x, y, a, k=1.0):
    ext = "M0,-60 C22,-60 34,-34 36,-6 C40,30 24,58 0,58 C-24,58 -40,30 -36,-6 C-34,-34 -22,-60 0,-60 Z"
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.0f}) scale({k:.2f})">'
            f'<path d="{ext}" fill="#000" fill-opacity="0.16" transform="translate(4,6)"/>'
            f'<path d="{ext}" fill="#3C5A25"/>'
            f'<path d="{ext}" fill="#B9CF6C" transform="scale(0.9)"/>'
            f'<path d="{ext}" fill="#DCE79F" transform="scale(0.78)"/>'
            f'<circle cx="0" cy="16" r="21" fill="#86522E"/><circle cx="-6" cy="10" r="7" fill="#A97047"/></g>')


def verre_dessus(x, y, r):
    """Verre d'eau vu de dessus, avec une rondelle de citron et des glaçons."""
    s = [ombre(x, y, r, o=0.12, dx=4, dy=6),
         f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EDF5F9" stroke="#C3DAE6" stroke-width="3"/>',
         f'<circle cx="{x}" cy="{y}" r="{0.84 * r:.1f}" fill="#D9EBF3"/>']
    for dx, dy, rot in ((-0.35, -0.22, 18), (0.05, -0.45, -12)):
        cx_, cy_ = x + dx * r, y + dy * r
        s.append(f'<rect x="{cx_ - 0.18 * r:.1f}" y="{cy_ - 0.18 * r:.1f}" width="{0.36 * r:.1f}" height="{0.36 * r:.1f}" rx="{0.07 * r:.1f}" '
                 f'transform="rotate({rot} {cx_:.1f} {cy_:.1f})" fill="#FFFFFF" fill-opacity="0.6" stroke="#FFFFFF" stroke-width="1.5"/>')
    lx, ly, lr = x + 0.22 * r, y + 0.22 * r, 0.42 * r
    s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{lr:.1f}" fill="#EDBE2C" fill-opacity="0.9"/>'
             f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{0.85 * lr:.1f}" fill="#F9E48A" fill-opacity="0.95"/>')
    for t in range(0, 360, 45):
        s.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{lx + 0.8 * lr * math.cos(math.radians(t)):.1f}" '
                 f'y2="{ly + 0.8 * lr * math.sin(math.radians(t)):.1f}" stroke="#FFF6CF" stroke-width="1.6"/>')
    s.append(f'<path d="M{x - 0.7 * r:.1f},{y - 0.2 * r:.1f} A{0.72 * r:.1f},{0.72 * r:.1f} 0 0 1 {x - 0.1 * r:.1f},{y - 0.7 * r:.1f}" '
             f'stroke="#FFFFFF" stroke-width="{0.06 * r:.1f}" fill="none" stroke-linecap="round" stroke-opacity="0.9"/>')
    return "".join(s)


def bol_pois_chiches(x, y, r, seed=4):
    rnd = random.Random(seed)
    s = [ombre(x, y, r, o=0.15, dx=4, dy=7), f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#E2D8C8" stroke-width="2"/>',
         f'<circle cx="{x}" cy="{y}" r="{0.82 * r:.1f}" fill="#EFE7DA"/>']
    pts = []
    while len(pts) < 46:
        rr = 0.7 * r * math.sqrt(rnd.random()); t = rnd.uniform(0, 2 * math.pi)
        px, py = x + rr * math.cos(t), y + rr * math.sin(t)
        if all((px - a) ** 2 + (py - b) ** 2 > (0.17 * r) ** 2 for a, b in pts):
            pts.append((px, py))
        if rnd.random() < 0.002:
            break
    for px, py in sorted(pts, key=lambda p: p[1]):
        s.append(pois_chiche(px, py, 0.1 * r))
    return "".join(s)


def verre_cote(x, y, h=120, w=62):
    return (f'<path d="M{x},{y} L{x + w},{y} L{x + w - 8},{y + h} L{x + 8},{y + h} Z" fill="#E4F1F7" stroke="#8DB9CF" stroke-width="2.5"/>'
            f'<path d="M{x + 4},{y + 28} L{x + w - 4},{y + 28} L{x + w - 8.5},{y + h - 3} L{x + 8.5},{y + h - 3} Z" fill="#A9D2E6"/>'
            f'<path d="M{x + 12},{y + 36} L{x + 15},{y + h - 12}" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-opacity="0.7"/>')


def bouteille_huile(x, y):
    return (f'<rect x="{x + 14}" y="{y}" width="16" height="16" rx="3" fill="#6F7B76"/>'
            f'<path d="M{x + 12},{y + 16} L{x + 32},{y + 16} L{x + 40},{y + 40} L{x + 40},{y + 110} Q{x + 40},{y + 118} {x + 32},{y + 118} '
            f'L{x + 12},{y + 118} Q{x + 4},{y + 118} {x + 4},{y + 110} L{x + 4},{y + 40} Z" fill="#F7EBC6" stroke="#C9A85A" stroke-width="2.5"/>'
            f'<path d="M{x + 6},{y + 78} L{x + 38},{y + 78} L{x + 38},{y + 110} Q{x + 38},{y + 116} {x + 32},{y + 116} L{x + 12},{y + 116} '
            f'Q{x + 6},{y + 116} {x + 6},{y + 110} Z" fill="#E8C561"/>')


def orange_fruit(x, y, r=34):
    return (ombre(x, y, r, o=0.12) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F0952B"/>'
            f'<circle cx="{x - 10}" cy="{y - 10}" r="{r * 0.28:.0f}" fill="#F6B862"/>'
            f'<path d="M{x},{y - r} q8,-16 26,-14 q-8,14 -26,14 Z" fill="{VERT_M}"/>')


def mangue(x, y, uid="mg"):
    return (f'<defs><linearGradient id="{uid}" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#F7CF4F"/><stop offset="1" stop-color="#EE8A2E"/></linearGradient></defs>'
            + ombre(x, y + 6, 42, 30, o=0.1) +
            f'<g transform="translate({x},{y}) rotate(-20)">'
            f'<path d="M-44,4 C-46,-30 -6,-44 22,-36 C50,-28 56,6 40,26 C24,44 -10,44 -28,34 C-38,28 -43,18 -44,4 Z" fill="url(#{uid})"/>'
            '<path d="M18,-37 q4,-12 14,-16" stroke="#6B4A2B" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            f'<path d="M30,-50 q22,-8 30,6 q-20,6 -30,-6 Z" fill="{VERT_M}"/></g>')


# ------------------------------------------------------------------ assiette

def _zone_ok(px, py, cx, cy, r, zone, marge, g):
    dx, dy = px - cx, py - cy
    if dx * dx + dy * dy > (r - marge) ** 2:
        return False
    if zone == "leg":
        return dx < -g - marge * 0.6
    if zone == "fec":
        return dx > g + marge * 0.6 and dy < -g - marge * 0.6
    return dx > g + marge * 0.6 and dy > g + marge * 0.6


def _placer(rnd, items, cx, cy, r, zone, g, deja, essais=4000):
    """Place des objets ronds (rayon, fonction) sans trop de chevauchement."""
    out = []
    for rad, f in items:
        for _ in range(essais):
            if zone == "leg":
                t = rnd.uniform(math.pi / 2, 3 * math.pi / 2)
            elif zone == "fec":
                t = rnd.uniform(-math.pi / 2, 0)
            else:
                t = rnd.uniform(0, math.pi / 2)
            rr = r * math.sqrt(rnd.uniform(0.02, 1))
            px, py = cx + rr * math.cos(t), cy + rr * math.sin(t)
            if not _zone_ok(px, py, cx, cy, r, zone, rad, g):
                continue
            if all((px - a) ** 2 + (py - b) ** 2 > ((rad + rb) * 0.92) ** 2 for a, b, rb in deja):
                deja.append((px, py, rad))
                out.append(f(px, py))
                break
    return out


def assiette(cx, cy, r, uid="as", seed=5, g=4.0):
    """Assiette protectrice vue de dessus : moitié légumes, quart céréales, quart protéines."""
    rnd = random.Random(seed)
    k = r / 200
    R = r + 30 * k
    h = math.sqrt(r * r - g * g)
    s = [f'<defs><radialGradient id="{uid}-rb" cx="50%" cy="50%" r="50%"><stop offset="0.84" stop-color="#FFFFFF"/>'
         f'<stop offset="1" stop-color="#E9E2D6"/></radialGradient>'
         f'<radialGradient id="{uid}-om" cx="50%" cy="50%" r="50%"><stop offset="0.72" stop-color="#000" stop-opacity="0.2"/>'
         f'<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="{uid}-leg"><path d="M{cx - g:.1f},{cy - h:.1f} A{r},{r} 0 0 0 {cx - g:.1f},{cy + h:.1f} Z"/></clipPath>'
         f'<clipPath id="{uid}-fec"><path d="M{cx + g:.1f},{cy - g:.1f} L{cx + g:.1f},{cy - h:.1f} A{r},{r} 0 0 1 {cx + h:.1f},{cy - g:.1f} Z"/></clipPath>'
         f'<clipPath id="{uid}-pro"><path d="M{cx + g:.1f},{cy + g:.1f} L{cx + h:.1f},{cy + g:.1f} A{r},{r} 0 0 1 {cx + g:.1f},{cy + h:.1f} Z"/></clipPath>'
         '</defs>',
         f'<circle cx="{cx + 8 * k:.1f}" cy="{cy + 14 * k:.1f}" r="{R + 22 * k:.1f}" fill="url(#{uid}-om)"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="url(#{uid}-rb)" stroke="#E0D6C6" stroke-width="1.5"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r + 7 * k:.1f}" fill="#FFFFFF" stroke="#EEE7DC" stroke-width="{2.5 * k:.1f}"/>']

    # Légumes : un lit de feuilles, puis crudités et légumes cuits
    leg = [f'<g clip-path="url(#{uid}-leg)">', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#8DBA6A"/>']
    for _ in range(int(42)):
        t = rnd.uniform(math.pi / 2, 3 * math.pi / 2); rr = r * math.sqrt(rnd.uniform(0, 1))
        leg.append(feuille(cx + rr * math.cos(t), cy + rr * math.sin(t), rnd.uniform(0, 360), r * rnd.uniform(0.3, 0.42),
                           rnd.choice(VERTS_FEUILLES)))
    for _ in range(18):
        t = rnd.uniform(math.pi / 2, 3 * math.pi / 2); rr = r * math.sqrt(rnd.uniform(0.05, 0.85))
        leg.append(chou(cx + rr * math.cos(t), cy + rr * math.sin(t), rnd.uniform(0, 360), r * rnd.uniform(0.12, 0.18)))
    objets = ([(0.09 * r, lambda x, y: tomate(x, y, 0.09 * r, rnd.uniform(0, 120)))] * 7
              + [(0.095 * r, lambda x, y: concombre(x, y, 0.095 * r))] * 6
              + [(0.068 * r, lambda x, y: carotte(x, y, 0.068 * r))] * 7
              + [(0.12 * r, lambda x, y: brocoli(x, y, 0.12 * r, rnd.uniform(0, 360)))] * 3)
    rnd.shuffle(objets)
    leg += _placer(rnd, objets, cx, cy, r, "leg", g, [])
    leg.append("</g>")

    # Céréales complètes : riz complet et quelques herbes
    fec = [f'<g clip-path="url(#{uid}-fec)">', f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#EFE1C2"/>']
    cols = ["#F1E6CC", "#E9D8B0", "#E0C894", "#F6EEDB", "#D7BB84", "#E6D2A6"]
    for _ in range(int(720 * k * k)):
        t = rnd.uniform(-math.pi / 2, 0); rr = r * math.sqrt(rnd.uniform(0, 1))
        c = "#6B5238" if rnd.random() < 0.035 else rnd.choice(cols)
        fec.append(grain_riz(cx + rr * math.cos(t), cy + rr * math.sin(t), rnd.uniform(0, 180), c, k))
    for _ in range(14):
        t = rnd.uniform(-math.pi / 2, 0); rr = r * math.sqrt(rnd.uniform(0.05, 0.9))
        fec.append(persil(cx + rr * math.cos(t), cy + rr * math.sin(t), k * rnd.uniform(0.8, 1.2)))
    fec.append("</g>")

    # Protéines : filet de poisson grillé, pois chiches, haricots rouges, œuf
    pro = [f'<g clip-path="url(#{uid}-pro)">']
    fx, fy = cx + 0.53 * r, cy + 0.53 * r
    pro.append(filet_poisson(fx, fy, -45, 0.78 * r, f"{uid}-fp"))
    pro.append(citron_quartier(fx + 0.2 * r, fy - 0.2 * r, -45, 0.13 * r))
    for i in range(5):
        pro.append(persil(fx - 0.18 * r + i * 0.07 * r, fy + 0.12 * r - i * 0.07 * r, k))
    deja = [(fx + dx * r, fy - dx * r, 0.16 * r) for dx in (-0.25, -0.12, 0, 0.12, 0.25)]
    objets = ([(0.045 * r, lambda x, y: pois_chiche(x, y, 0.045 * r))] * 16
              + [(0.055 * r, lambda x, y: haricot(x, y, rnd.uniform(0, 180), 0.95 * k))] * 12)
    oeuf = [(0.12 * r, lambda x, y: oeuf_moitie(x, y, rnd.uniform(-30, 30), 0.12 * r))] * 1
    pro += _placer(rnd, oeuf + objets, cx, cy, r, "pro", g, deja)
    pro.append("</g>")
    return s + leg + fec + pro


def etiquette(x, y, t1, t2, w=150, c=VERT):
    return (f'<rect x="{x - w / 2:.0f}" y="{y - 26}" width="{w}" height="52" rx="26" fill="#FFFFFF" fill-opacity="0.94" '
            f'stroke="{c}" stroke-width="1.5"/>'
            + T(x, y - 3, t1, 19, 700, "middle", c) + T(x, y + 17, t2, 14.5, 400, "middle", GRIS))


# ------------------------------------------------------------------ mains (repères de portions)

MAIN_F, MAIN_S = "#DCEBE2", VERT


def _silhouette(formes, sw=5):
    """Dessine un ensemble de formes avec un contour extérieur unique."""
    contour = "".join(f.replace("FILL", MAIN_S).replace("/>", f' stroke="{MAIN_S}" stroke-width="{sw}" stroke-linejoin="round"/>', 1)
                      for f in formes)
    remplissage = "".join(f.replace("FILL", MAIN_F) for f in formes)
    return contour + remplissage


def main_paume(x, y):
    f = [f'<rect x="-30" y="-8" width="60" height="60" rx="18" fill="FILL"/>',
         f'<rect x="-29" y="-56" width="13.5" height="56" rx="6.75" fill="FILL"/>',
         f'<rect x="-14.5" y="-66" width="13.5" height="66" rx="6.75" fill="FILL"/>',
         f'<rect x="0" y="-62" width="13.5" height="62" rx="6.75" fill="FILL"/>',
         f'<rect x="14.5" y="-48" width="13.5" height="50" rx="6.75" fill="FILL"/>',
         f'<rect x="-44" y="4" width="15" height="42" rx="7.5" transform="rotate(-35 -30 40)" fill="FILL"/>']
    return (f'<g transform="translate({x},{y})">{_silhouette(f)}'
            f'<rect x="-25" y="-3" width="50" height="50" rx="14" fill="{CORAIL}" fill-opacity="0.38"/></g>')


def main_poing(x, y):
    f = ['<rect x="-20" y="26" width="40" height="26" rx="6" fill="FILL"/>',
         '<rect x="-34" y="-30" width="68" height="62" rx="20" fill="FILL"/>',
         '<rect x="-40" y="2" width="50" height="17" rx="8.5" transform="rotate(-12 -15 10)" fill="FILL"/>']
    plis = "".join(f'<path d="M{x0},-27 L{x0},-6" stroke="{MAIN_S}" stroke-width="2.2" stroke-linecap="round"/>' for x0 in (-14, 2, 18))
    return (f'<g transform="translate({x},{y})">{_silhouette(f)}{plis}'
            f'<rect x="-34" y="-30" width="68" height="62" rx="20" fill="{CORAIL}" fill-opacity="0.3"/></g>')


def main_pouce(x, y):
    f = ['<rect x="-18" y="34" width="36" height="22" rx="6" fill="FILL"/>',
         '<rect x="-28" y="-8" width="56" height="48" rx="16" fill="FILL"/>',
         '<rect x="-30" y="-58" width="19" height="60" rx="9.5" fill="FILL"/>']
    plis = "".join(f'<path d="M-6,{y0} L24,{y0}" stroke="{MAIN_S}" stroke-width="2.2" stroke-linecap="round"/>' for y0 in (4, 16, 28))
    return (f'<g transform="translate({x},{y})">{_silhouette(f)}{plis}'
            f'<rect x="-27.5" y="-55.5" width="14" height="52" rx="7" fill="{CORAIL}" fill-opacity="0.5"/></g>')


def _coupe(lx, prof):
    return (f'M{-lx},-8 C{-lx},{prof} {-lx * 0.45:.0f},{prof + 14} 0,{prof + 14} C{lx * 0.45:.0f},{prof + 14} {lx},{prof} {lx},-8 '
            f'L{lx - 12},-10 C{lx - 14},{prof - 12} {lx * 0.35:.0f},{prof - 4} 0,{prof - 4} C{-lx * 0.35:.0f},{prof - 4} {-lx + 14},{prof - 12} {-lx + 12},-10 Z')


def main_creux(x, y, seed=2):
    rnd = random.Random(seed)
    noix = ""
    for _ in range(22):
        nx, ny = rnd.uniform(-30, 30), rnd.uniform(-20, 6)
        noix += (f'<ellipse cx="{nx:.1f}" cy="{ny:.1f}" rx="7" ry="4.6" transform="rotate({rnd.randint(0, 180)} {nx:.1f} {ny:.1f})" '
                 f'fill="{rnd.choice(["#C48A4F", "#B07640", "#D6A468"])}" stroke="#8E5D2E" stroke-width="0.8"/>')
    coupe = f'<path d="{_coupe(46, 34)}" fill="FILL"/>'
    return (f'<g transform="translate({x},{y + 10})"><g transform="translate(0,4)">{noix}</g>{_silhouette([coupe])}'
            f'<path d="M30,-6 L40,-30" stroke="{MAIN_S}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M30,-6 L40,-30" stroke="{MAIN_F}" stroke-width="7" stroke-linecap="round"/></g>')


def main_deux(x, y, seed=3):
    rnd = random.Random(seed)
    contenu = "".join(feuille(rnd.uniform(-52, 52), rnd.uniform(-4, 10), rnd.uniform(-70, 70), rnd.uniform(26, 36),
                              rnd.choice(VERTS_FEUILLES)) for _ in range(16))
    contenu += "".join(tomate(rnd.uniform(-40, 40), rnd.uniform(-22, -4), 7, rnd.uniform(0, 120)) for _ in range(4))
    contenu += "".join(carotte(rnd.uniform(-40, 40), rnd.uniform(-18, 0), 5.5) for _ in range(3))
    coupe = f'<path d="{_coupe(66, 30)}" fill="FILL"/>'
    return (f'<g transform="translate({x},{y + 12})">{contenu}{_silhouette([coupe])}'
            f'<path d="M0,26 L0,40" stroke="{MAIN_S}" stroke-width="2.4" stroke-linecap="round"/></g>')


# ------------------------------------------------------------------ pictogrammes des parties (trait)

def _pic(contenu):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" fill="none" '
            f'stroke="{VERT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{contenu}</svg>')


PICTOS = {
    "partie-1": _pic('<circle cx="50" cy="50" r="30"/><path d="M72,72 L100,100" stroke-width="9"/>'
                     f'<path d="M37,62 C35,44 49,34 66,36 C67,53 56,64 37,62 Z" fill="{CORAIL}" fill-opacity="0.3" stroke="{CORAIL}"/>'
                     f'<path d="M40,59 L60,40" stroke="{CORAIL}" stroke-width="3"/>'),
    "partie-2": _pic('<path d="M38,56 C38,24 82,24 82,56"/><path d="M20,56 L100,56 L90,100 L30,100 Z"/>'
                     '<path d="M44,56 L48,100 M60,56 L60,100 M76,56 L72,100 M25,76 L95,76"/>'
                     f'<circle cx="52" cy="44" r="10" fill="{CORAIL}" fill-opacity="0.35" stroke="{CORAIL}"/>'
                     f'<path d="M66,50 C66,36 76,30 86,32 C86,44 78,50 66,50 Z" fill="{VERT_M}" fill-opacity="0.35"/>'),
    "partie-3": _pic('<path d="M60,100 C30,80 14,64 14,44 C14,28 26,18 39,18 C49,18 56,24 60,32 C64,24 71,18 81,18 '
                     'C94,18 106,28 106,44 C106,64 90,80 60,100 Z"/>'
                     f'<path d="M26,56 L44,56 L52,40 L62,72 L70,52 L94,52" stroke="{CORAIL}" stroke-width="4.5"/>'),
    "partie-4": _pic('<path d="M60,14 L98,28 L98,58 C98,84 82,100 60,108 C38,100 22,84 22,58 L22,28 Z"/>'
                     f'<path d="M42,60 L55,73 L80,46" stroke="{CORAIL}" stroke-width="6"/>'),
    "partie-5": _pic('<path d="M40,46 C40,30 48,22 60,22 C72,22 80,30 80,46 L84,100 L36,100 Z"/><path d="M40,46 L80,46"/>'
                     '<circle cx="52" cy="33" r="2" fill="#2D6250"/><circle cx="60" cy="30" r="2" fill="#2D6250"/>'
                     '<circle cx="68" cy="33" r="2" fill="#2D6250"/>'
                     f'<path d="M100,40 L100,82 M88,70 L100,82 L112,70" stroke="{CORAIL}" stroke-width="5"/>'),
    "partie-6": _pic('<rect x="16" y="40" width="70" height="52" rx="10"/><path d="M16,54 L86,54"/>'
                     '<path d="M30,40 L30,32 C30,26 34,24 40,24 L62,24 C68,24 72,26 72,32 L72,40"/>'
                     f'<ellipse cx="94" cy="96" rx="16" ry="6" stroke="{CORAIL}"/><path d="M78,96 L78,86 M110,96 L110,86" stroke="{CORAIL}"/>'
                     f'<ellipse cx="94" cy="86" rx="16" ry="6" stroke="{CORAIL}" fill="{CORAIL}" fill-opacity="0.3"/>'
                     f'<path d="M78,86 L78,76 M110,86 L110,76" stroke="{CORAIL}"/><ellipse cx="94" cy="76" rx="16" ry="6" stroke="{CORAIL}"/>'),
    "partie-7": _pic('<path d="M22,56 L98,56 L92,96 C91,101 87,104 82,104 L38,104 C33,104 29,101 28,96 Z"/>'
                     '<path d="M14,62 L22,62 M98,62 L106,62"/><path d="M26,56 C30,44 90,44 94,56"/><path d="M54,44 C54,38 66,38 66,44"/>'
                     f'<path d="M44,32 C38,26 50,20 44,12 M60,30 C54,24 66,18 60,10 M76,32 C70,26 82,20 76,12" stroke="{CORAIL}" stroke-width="3.5"/>'),
    "partie-8": _pic('<rect x="18" y="26" width="84" height="76" rx="10"/><path d="M18,46 L102,46 M40,18 L40,34 M80,18 L80,34"/>'
                     '<path d="M32,60 L38,66 L48,56 M56,60 L62,66 L72,56 M80,60 L86,66 L96,56" stroke-width="3.5"/>'
                     f'<path d="M32,82 L38,88 L48,78 M56,82 L62,88 L72,78" stroke-width="3.5"/>'
                     f'<path d="M81,85 L88,92 L102,76" stroke="{CORAIL}" stroke-width="5"/>'),
}
