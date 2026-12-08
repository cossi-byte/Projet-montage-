#!/usr/bin/env python3
"""Construit la version finale du livre : PDF A4, PDF A5 et EPUB, avec couverture.

Usage : python3 ebook/outils/construire-livre.py [a4] [a5] [epub]   (par défaut : tout)
Nécessite pandoc (3.x), Node.js avec Playwright (Chromium), pdftotext (poppler) et pikepdf (pip install pikepdf).

Étapes :
 1. préparation des fichiers Markdown (niveaux de titres, infographies, pages spéciales) ;
 2. PDF : conversion en HTML par pandoc, assemblage, puis impression par Chromium en deux passes
    (la première sert à relever les numéros de page de la table des matières) ;
 3. EPUB : conversion par pandoc avec couverture PNG et feuille de style dédiée.
"""
import glob, html, os, re, shutil, subprocess, sys

OUTILS = os.path.dirname(os.path.abspath(__file__))
EBOOK = os.path.dirname(OUTILS)
MANUSCRIT = os.path.join(EBOOK, "manuscrit")
BUILD = os.path.join(EBOOK, "build", "livre")
SORTIE = os.path.join(EBOOK, "livre")
ILLUS = os.path.join(OUTILS, "illustrations")
NOM = "L-Assiette-qui-protege"

TITRE = "L’Assiette qui protège"
SOUS_TITRE = ("Le guide pratique pour réduire vos risques de maladies chroniques grâce à une "
              "alimentation simple, locale et abordable")
AUTEURE = "Jeanne NOAMESHI"

FORMATS = {
    "a4": dict(page="A4", w="210mm", h="297mm", marges="19mm 21mm 20mm 21mm", corps="10.6pt", table="8.3pt", ligne="8.2mm"),
    "a5": dict(page="A5", w="148mm", h="210mm", marges="14mm 12.5mm 15mm 12.5mm", corps="10.1pt", table="7.4pt", ligne="7.2mm"),
}

# Emplacements « ::: illustration » remplacés par une infographie (fichier, rang dans le fichier).
INFOGRAPHIES = {
    ("01-02-chapitre-02", 1): ("corps-chiffres", "Quelques ordres de grandeur sur le fonctionnement du corps humain."),
    ("01-03-chapitre-03", 1): ("digestion", "Le voyage d’un repas, de la bouche à l’élimination, en sept étapes."),
    ("01-04-chapitre-04", 1): ("nutriments", "Les grandes familles de nutriments, leur rôle principal et quelques sources."),
    ("01-06-chapitre-06", 1): ("assiette", "L’Assiette qui protège : la moitié de légumes, un quart de féculents, un quart de protéines, de l’eau comme boisson, un fruit et une huile en quantité mesurée."),
    ("01-06-chapitre-06", 2): ("plat-unique", "La version « plat unique » : les légumes en sauce occupent la moitié du bol, le féculent et le poisson un quart chacun."),
    ("01-06-chapitre-06", 3): ("portions-main", "Les repères de la main pour estimer ses portions, sans balance."),
    ("02-10-chapitre-10", 1): ("grain", "Les trois parties d’un grain de céréale et ce que le raffinage lui retire."),
    ("02-12-chapitre-12", 1): ("graisses", "Composition approximative des principales matières grasses (valeurs du tableau ci-dessus)."),
    ("04-24-chapitre-24", 1): ("chiffres-sante", "Les repères pour interpréter ses chiffres de santé chez l’adulte. Seul un professionnel de santé peut poser un diagnostic."),
    ("05-33-chapitre-33", 1): ("sel", "Moins de 5 g de sel par jour, tout compris : ce que représentent quelques sources courantes."),
    ("05-35-chapitre-35", 1): ("sucre-boissons", "Le sucre des boissons courantes, en morceaux de 5 g, comparé au repère idéal pour toute une journée."),
    ("08-53-chapitre-53", 1): ("habitude", "La boucle de l’habitude : un déclencheur, une routine, une récompense."),
    ("08-55-chapitre-55", 1): ("etiquette", "Lire une étiquette : l’exemple fictif d’un paquet de céréales du petit-déjeuner."),
    ("08-57-chapitre-57", 1): ("ages-vie", "Les repères essentiels à chaque âge de la vie."),
    ("08-59-chapitre-59", 1): ("programme-30-jours", "Le programme de 30 jours : observer, ajouter, réduire, puis organiser, jusqu’au bilan final du jour 30."),
    ("09-03-annexe-b", 1): ("portions-main", "Les cinq repères de la main."),
}


def chemin_image(nom, cible):
    return os.path.join(ILLUS, nom + ".svg") if cible == "pdf" else os.path.join(BUILD, "images", nom + ".png")

ENCADRES = [("🔬", "science"), ("✕", "mythe"), ("🍳", "pratique"), ("💰", "budget"), ("⚠", "precaution"),
            ("🌍", "monde"), ("🔎", "detecteur")]


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def type_fichier(base):
    if base.startswith("00-04"):
        return "tdm"
    if base.startswith("00-"):
        return "liminaire"
    if base.startswith("09-"):
        return "annexe"
    if re.match(r"0[1-8]-00-", base):
        return "partie"
    return "chapitre"


def decaler_titres(texte, de=1, a_partir=1):
    """Ajoute `de` dièses aux titres Markdown de niveau >= a_partir."""
    def rep(m):
        n = len(m.group(1))
        return ("#" * (n + de) if n >= a_partir else m.group(1)) + m.group(2)
    return re.sub(r"^(#{1,5})( )", rep, texte, flags=re.M)


def preparer_markdown(base, texte, cible):
    """Retourne le Markdown adapté à la cible ('pdf' ou 'epub')."""
    t = type_fichier(base)
    # Infographies
    rang = [0]
    def illus(m):
        rang[0] += 1
        cle = (base, rang[0])
        if cle not in INFOGRAPHIES:
            return ""
        nom, legende = INFOGRAPHIES[cle]
        return f"![{legende}]({chemin_image(nom, cible)})\n"
    texte = re.sub(r"^::: illustration\n.*?\n:::\n", illus, texte, flags=re.M | re.S)

    if t == "chapitre":
        texte = decaler_titres(texte, 1, 1)
    elif t == "partie":
        # « # PARTIE N — NOM » puis « ## sous-titre » : page d'ouverture pleine page
        m = re.match(r"# (.*?)\n## (.*?)\n", texte)
        titre, sous = m.group(1), m.group(2)
        reste = texte[m.end():]
        reste = decaler_titres(reste, 1, 2)
        # Pictogramme : au-dessus du titre dans le PDF ; sous le titre dans l'EPUB, où le bloc doit commencer
        # par le titre pour que pandoc découpe le fichier et crée l'entrée de la table des matières.
        picto = f"![]({chemin_image(f'partie-{int(base[:2])}', cible)}){{.picto-partie}}\n\n"
        avant, apres = (picto, "") if cible == "pdf" else ("", picto)
        texte = (f"::: page-partie\n{avant}# {titre}\n\n{apres}::: sous-titre-partie\n{sous}\n:::\n:::\n" + reste)
    elif base.startswith("00-01"):
        # Page de titre : bloc avant le premier séparateur
        avant, apres = texte.split("\n---\n", 1)
        apres = re.sub(r"^## (Droits et mentions légales|Avertissement médical)", r"# \1", apres, flags=re.M)
        apres = decaler_titres(apres, 1, 2)
        if cible == "epub":
            texte = apres
        else:
            texte = "::: page-titre\n" + avant.strip() + "\n:::\n\n" + apres
    else:
        texte = decaler_titres(texte, 1, 2)
    texte = re.sub(r"<!--.*?-->\n?", "", texte)
    return texte


def fichiers_manuscrit():
    return sorted(glob.glob(os.path.join(MANUSCRIT, "*.md")))


# ---------------------------------------------------------------- HTML (PDF)

def classer_encadres(frag):
    def rep(m):
        debut = m.group(0)
        apres = frag[m.end():m.end() + 80]
        for sym, cls in ENCADRES:
            if re.match(r"\s*<p><strong>" + re.escape(sym), apres):
                long = len(frag[m.end():frag.find("</blockquote>", m.end())]) > 2200
                return f'<blockquote class="{cls}{" long" if long else ""}">'
        return debut
    return re.sub(r"<blockquote>", rep, frag)


def structurer_synthese(frag):
    m = re.search(r'<h4 id="[^"]*">L’essentiel à retenir</h4>', frag)
    if not m:
        return frag
    debut = m.start()
    fins = [i for i in (frag.find('<aside id="footnotes"', debut), frag.find('<section id="', debut)) if i != -1]
    fin = min(fins) if fins else len(frag)
    bloc = frag[debut:fin]
    bloc = re.sub(r"\s*<hr\s*/>\s*$", "", bloc)
    bloc = re.sub(r'(<h4 id="[^"]*">Mon action pour demain</h4>.*)$', r'<div class="action-demain">\1</div>', bloc, flags=re.S)
    avant = re.sub(r"<hr\s*/>\s*$", "", frag[:debut].rstrip())
    return avant + '\n<div class="synthese">' + bloc + "</div>\n" + frag[fin:]


def decouper_titre(h, balise):
    """« PARTIE 1 — COMPRENDRE » → spans num / sep / nom (le texte reste lisible dans les signets)."""
    def rep(m):
        attrs, contenu = m.group(1), m.group(2)
        if " — " not in contenu:
            return m.group(0)
        num, nom = contenu.split(" — ", 1)
        return (f'<{balise}{attrs}><span class="num">{num}</span><span class="sep"> — </span>'
                f'<span class="nom">{nom}</span></{balise}>')
    return re.sub(rf"<{balise}([^>]*)>(.*?)</{balise}>", rep, h, count=1, flags=re.S)


def section_vers_div(frag):
    """Pandoc transforme un bloc ::: dont le premier élément est un titre en <section> et y déplace
    l'identifiant du titre. On rétablit un <div> et l'identifiant sur le titre (signets, liens)."""
    for cls in ("page-partie", "page-titre"):
        m = re.search(rf'<section id="([^"]+)"\s+class="{cls}">\s*<(h[1-6])>', frag)
        if m:
            fin = frag.find("</section>", m.end())
            frag = (frag[:m.start()] + f'<div class="{cls}">\n<{m.group(2)} id="{m.group(1)}">'
                    + frag[m.end():fin] + "</div>" + frag[fin + len("</section>"):])
    return frag


def html_fragments(cible_dir):
    os.makedirs(cible_dir, exist_ok=True)
    md_dir = os.path.join(BUILD, "md-pdf")
    os.makedirs(md_dir, exist_ok=True)
    fragments = []
    for f in fichiers_manuscrit():
        base = os.path.basename(f)[:-3]
        t = type_fichier(base)
        if t == "tdm":
            fragments.append((base, t, None))
            continue
        md = preparer_markdown(base, open(f, encoding="utf-8").read(), "pdf")
        chemin_md = os.path.join(md_dir, base + ".md")
        open(chemin_md, "w", encoding="utf-8").write(md)
        sortie = os.path.join(cible_dir, base + ".html")
        run(["pandoc", chemin_md, "--from", "markdown", "--to", "html5", "--wrap=none", "--reference-location=document",
             f"--id-prefix={base}-", "-o", sortie])
        frag = open(sortie, encoding="utf-8").read()
        frag = classer_encadres(frag)
        frag = section_vers_div(frag)
        if t == "chapitre":
            frag = structurer_synthese(frag)
            frag = decouper_titre(frag, "h2")
        if t == "partie":
            frag = decouper_titre(frag, "h1")
        fragments.append((base, t, frag))
    return fragments


def texte_brut(h):
    h = re.sub(r'<span class="repere">.*?</span>', "", h)
    h = re.sub(r'<span class="sep">.*?</span>', " — ", h)
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def construire_tdm(fragments):
    """Entrées : (niveau, id, numéro, titre)."""
    entrees = []
    for base, t, frag in fragments:
        if frag is None:
            continue
        if t in ("liminaire", "annexe"):
            for m in re.finditer(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', frag, re.S):
                titre = texte_brut(m.group(2))
                if base.startswith("00-01") and titre in ("L’Assiette qui protège", "Droits et mentions légales"):
                    continue
                entrees.append((1, m.group(1), "", titre))
        elif t == "partie":
            m = re.search(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', frag, re.S)
            num = re.search(r'class="num">(.*?)<', m.group(2)).group(1)
            nom = re.search(r'class="nom">(.*?)<', m.group(2)).group(1)
            sous = texte_brut(re.search(r'<div class="sous-titre-partie">(.*?)</div>', frag, re.S).group(1))
            entrees.append((1, m.group(1), "", f"{num.capitalize()} — {nom.capitalize()} : {sous[0].lower() + sous[1:]}"))
        elif t == "chapitre":
            m = re.search(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', frag, re.S)
            num = re.search(r'class="num">Chapitre (\d+)<', m.group(2)).group(1)
            nom = texte_brut(re.search(r'class="nom">(.*?)</span>', m.group(2), re.S).group(1))
            entrees.append((2, m.group(1), num, nom))
    return entrees


def html_tdm(entrees, pages=None):
    lignes = ['<nav class="tdm" id="table-des-matieres"><h1 id="tdm-titre">Table des matières</h1><ul>']
    for i, (niv, ident, num, titre) in enumerate(entrees):
        pg = pages.get(ident, "") if pages else "000"
        simple = " simple" if niv == 1 and not titre.startswith("Partie") else ""
        n = f'<span class="n">{num}</span>' if num else ""
        lignes.append(f'<li class="niv{niv}{simple}"><a href="#{ident}">{n}<span class="t">{html.escape(titre)}</span>'
                      f'<span class="points"></span><span class="pg">{pg}</span></a></li>')
    lignes.append("</ul></nav>")
    return "\n".join(lignes)


def ajouter_reperes(frag, entrees, actif):
    if not actif:
        return frag
    for i, (niv, ident, num, titre) in enumerate(entrees):
        frag = re.sub(rf'(<h[12] id="{re.escape(ident)}"[^>]*>)', rf'\1<span class="repere">QZ{i:03d}QZ</span>', frag, count=1)
    return frag


def couverture_html():
    c = open(os.path.join(OUTILS, "couverture.html"), encoding="utf-8").read()
    svg = open(os.path.join(ILLUS, "couverture-assiette.svg"), encoding="utf-8").read()
    return c.replace("<!--ASSIETTE-->", svg)


def assembler(fmt, fragments, entrees, pages, reperes):
    F = FORMATS[fmt]
    css = open(os.path.join(OUTILS, "livre.css"), encoding="utf-8").read()
    css_couv = open(os.path.join(OUTILS, "couverture.css"), encoding="utf-8").read()
    racine = (f":root {{ --page-w: {F['w']}; --page-h: {F['h']}; --corps: {F['corps']}; --table: {F['table']}; "
              f"--ligne-fiche: {F['ligne']}; }}\n@page {{ size: {F['page']}; margin: {F['marges']}; }}\n")
    corps = [f'<div class="couv-page">{couverture_html()}</div>']
    for base, t, frag in fragments:
        if t == "tdm":
            corps.append(f'<section class="unite tdm f-{base}">{html_tdm(entrees, pages)}</section>')
            continue
        frag = ajouter_reperes(frag, entrees, reperes)
        classe = {"liminaire": "unite liminaire", "annexe": "unite annexe", "partie": "partie unite-partie",
                  "chapitre": "chapitre"}[t]
        if base.startswith("00-01"):
            classe = "liminaire f-00-01-bloc"
        corps.append(f'<section class="{classe} f-{base[:5]}" id="f-{base}">\n{frag}\n</section>')
    return ("<!DOCTYPE html>\n<html lang=\"fr\"><head><meta charset=\"utf-8\">\n"
            f"<title>{TITRE} — {AUTEURE}</title>\n<meta name=\"author\" content=\"{AUTEURE}\">\n"
            f"<style>\n{racine}{css}\n{css_couv}\n</style></head><body>\n" + "\n".join(corps) + "\n</body></html>\n")


def imprimer(html_path, pdf_path):
    run(["node", os.path.join(OUTILS, "imprimer-livre.cjs"), html_path, pdf_path])


def pages_des_reperes(pdf_path, n):
    texte = subprocess.run(["pdftotext", "-q", pdf_path, "-"], capture_output=True, text=True, check=True).stdout
    pages = {}
    for no, page in enumerate(texte.split("\f"), start=1):
        for m in re.finditer(r"QZ(\d{3})QZ", page):
            pages.setdefault(int(m.group(1)), no)
    manquants = [i for i in range(n) if i not in pages]
    if manquants:
        raise SystemExit(f"Repères introuvables dans le PDF : {manquants}")
    return pages


def verifier(pdf_path, entrees, pages):
    texte = subprocess.run(["pdftotext", "-q", pdf_path, "-"], capture_output=True, text=True, check=True).stdout.split("\f")
    def norm(s):
        return re.sub(r"[^a-z0-9]", "", s.lower().replace("’", "'"))
    erreurs = []
    for niv, ident, num, titre in entrees:
        p = pages[ident]
        mot = norm(titre.split(" : ")[0].split(" — ")[-1])[:18]
        if mot not in norm(texte[p - 1]):
            erreurs.append(f"{titre} (p. {p})")
    return erreurs, len(texte) - 1


def cle_titre(t):
    return re.sub(r"\W", "", t.lower().replace("’", "'"))


def titres_du_html(page_html):
    """Texte exact de chaque titre, indexé par une clé insensible aux espaces et à la casse."""
    titres = {}
    for m in re.finditer(r"<h[1-6][^>]*>(.*?)</h[1-6]>", page_html, re.S):
        t = re.sub(r"\s+", " ", texte_brut(m.group(1)))
        if t.startswith("PARTIE "):
            num, nom = t.split(" — ", 1)
            t = f"{num.capitalize()} — {nom.capitalize()}"
        titres.setdefault(cle_titre(t), t)
    return titres


def corriger_signets(pdf, titres):
    """Chromium construit les signets à partir du texte mis en page : les retours à la ligne y
    suppriment des espaces, et certains titres reportés à la page suivante y sont dupliqués.
    On rétablit le texte exact des titres."""
    with pdf.open_outline() as plan:
        pile = list(plan.root)
        while pile:
            item = pile.pop()
            cle = cle_titre(item.title)
            moitie = len(cle) // 2
            if cle not in titres and len(cle) % 2 == 0 and cle[:moitie] == cle[moitie:]:
                cle = cle[:moitie]   # titre dupliqué par Chromium quand il chevauche un saut de page
            if cle not in titres:   # début de titre resté en bas de page, suivi du titre complet
                cands = [k for k in titres if cle.endswith(k) and len(k) > len(cle) / 3]
                cle = max(cands, key=len) if cands else cle
            juste = titres.get(cle)
            if juste:
                item.title = juste
            pile.extend(item.children)


def metadonnees_pdf(pdf_path, titres=None):
    """Métadonnées, signets, ouverture sur les signets et compression (flux d'objets) avec pikepdf."""
    import pikepdf
    tmp = pdf_path + ".tmp"
    with pikepdf.open(pdf_path) as pdf:
        if titres:
            corriger_signets(pdf, titres)
        pdf.docinfo["/Title"] = f"{TITRE} — {SOUS_TITRE}"
        pdf.docinfo["/Author"] = AUTEURE
        pdf.docinfo["/Subject"] = "Prévention des maladies chroniques par l’alimentation"
        pdf.docinfo["/Keywords"] = "nutrition, prévention, santé, alimentation, maladies chroniques, recettes, guide pratique"
        with pdf.open_metadata() as meta:
            meta["dc:title"] = TITRE
            meta["dc:creator"] = [AUTEURE]
            meta["dc:language"] = ["fr"]
        pdf.Root.PageMode = pikepdf.Name.UseOutlines
        pdf.save(tmp, object_stream_mode=pikepdf.ObjectStreamMode.generate, compress_streams=True, recompress_flate=True)
    os.replace(tmp, pdf_path)


def construire_pdf(fmt):
    print(f"== PDF {fmt.upper()}")
    frag_dir = os.path.join(BUILD, "fragments")
    fragments = html_fragments(frag_dir)
    entrees = construire_tdm(fragments)
    ids = {i: e[1] for i, e in enumerate(entrees)}
    # Passe 1 : repères invisibles pour relever les pages
    h1 = os.path.join(BUILD, f"{fmt}-passe1.html")
    open(h1, "w", encoding="utf-8").write(assembler(fmt, fragments, entrees, None, True))
    p1 = os.path.join(BUILD, f"{fmt}-passe1.pdf")
    imprimer(h1, p1)
    rep = pages_des_reperes(p1, len(entrees))
    pages = {ids[i]: rep[i] for i in rep}
    # Passe 2 : numéros de page définitifs
    h2 = os.path.join(BUILD, f"{fmt}.html")
    page_finale = assembler(fmt, fragments, entrees, pages, False)
    open(h2, "w", encoding="utf-8").write(page_finale)
    os.makedirs(SORTIE, exist_ok=True)
    pdf = os.path.join(SORTIE, f"{NOM}-{fmt.upper()}.pdf")
    imprimer(h2, pdf)
    erreurs, total = verifier(pdf, entrees, pages)
    metadonnees_pdf(pdf, titres_du_html(page_finale))
    print(f"   {total} pages, {len(entrees)} entrées de table des matières")
    if erreurs:
        print("   ATTENTION, titres non retrouvés à la page annoncée :", *erreurs, sep="\n   - ")
    return pdf


# ---------------------------------------------------------------- Couverture PNG et EPUB

def images_epub():
    img = os.path.join(BUILD, "images")
    os.makedirs(img, exist_ok=True)
    run(["node", os.path.join(OUTILS, "rendre-images.cjs"), ILLUS, img, OUTILS])
    return img


def construire_epub():
    print("== EPUB")
    img = images_epub()
    md_dir = os.path.join(BUILD, "md-epub")
    shutil.rmtree(md_dir, ignore_errors=True)
    os.makedirs(md_dir)
    fichiers = []
    for f in fichiers_manuscrit():
        base = os.path.basename(f)[:-3]
        if type_fichier(base) == "tdm":
            continue
        md = preparer_markdown(base, open(f, encoding="utf-8").read(), "epub")
        chemin = os.path.join(md_dir, base + ".md")
        open(chemin, "w", encoding="utf-8").write(md + "\n")
        fichiers.append(chemin)
    meta = os.path.join(md_dir, "000-metadonnees.yaml")
    open(meta, "w", encoding="utf-8").write(f"""---
title:
- type: main
  text: "{TITRE}"
- type: subtitle
  text: "{SOUS_TITRE}"
creator:
- role: author
  text: "{AUTEURE}"
lang: fr
date: "2026-12"
rights: "© 2026 {AUTEURE}. Tous droits réservés."
subject: "Santé, nutrition, prévention"
description: "Un guide pratique et rigoureux pour réduire ses risques de maladies chroniques (diabète, hypertension, maladies cardiovasculaires) grâce à une alimentation simple, locale et abordable. Fondé sur les recommandations scientifiques internationales : 59 chapitres, 37 recettes, des infographies et un programme de 30 jours."
toc-title: "Table des matières"
---
""")
    os.makedirs(SORTIE, exist_ok=True)
    epub = os.path.join(SORTIE, f"{NOM}.epub")
    run(["pandoc", meta, *fichiers, "--from", "markdown", "--to", "epub3", "-o", epub,
         "--toc", "--toc-depth=2", "--split-level=2",
         f"--epub-cover-image={os.path.join(img, 'couverture.png')}",
         f"--css={os.path.join(OUTILS, 'epub.css')}",
         *[f"--epub-embed-font={p}" for p in polices_epub()]])
    shutil.copy(os.path.join(img, "couverture.png"), os.path.join(SORTIE, f"{NOM}-couverture.png"))
    print("   ", epub)
    return epub


def polices_epub():
    trouvees = []
    for motif in ["Caladea-Regular", "Caladea-Bold", "Caladea-Italic", "Caladea-BoldItalic"]:
        r = subprocess.run(["fc-list", "-f", "%{file}\n", f":postscriptname={motif}"], capture_output=True, text=True).stdout.split()
        if r:
            trouvees.append(r[0])
    return trouvees


if __name__ == "__main__":
    cibles = sys.argv[1:] or ["a4", "a5", "epub"]
    os.makedirs(BUILD, exist_ok=True)
    for c in cibles:
        if c in FORMATS:
            construire_pdf(c)
        elif c == "epub":
            construire_epub()
