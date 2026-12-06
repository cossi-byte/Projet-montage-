# L'Assiette qui protège — Jeanne NOAMESHI

*Le guide pratique pour réduire vos risques de maladies chroniques grâce à une alimentation simple, locale et abordable.*

Ebook de prévention par l'alimentation. La présentation (couverture, charte graphique, métadonnées de vente) est neutre, sans symbole ni référence à un pays, pour une diffusion internationale ; les exemples du texte s'appuient sur les cuisines d'Afrique de l'Ouest et d'Europe. Le plan validé se trouve dans [`00-plan-editorial.md`](00-plan-editorial.md).

## Le livre terminé

| Fichier | Usage |
|---|---|
| [`livre/L-Assiette-qui-protege-A4.pdf`](livre/L-Assiette-qui-protege-A4.pdf) | Version imprimable (A4, 315 pages) : impression à domicile, fiches de l'annexe C sur une page chacune |
| [`livre/L-Assiette-qui-protege-A5.pdf`](livre/L-Assiette-qui-protege-A5.pdf) | Version pour lecture sur écran et smartphone (A5, 473 pages) |
| [`livre/L-Assiette-qui-protege.epub`](livre/L-Assiette-qui-protege.epub) | Liseuses et applications de lecture (EPUB 3, validé par epubcheck) |
| [`livre/L-Assiette-qui-protege-couverture.png`](livre/L-Assiette-qui-protege-couverture.png) | Couverture 1600 × 2560 pixels, pour les plateformes de vente |

Les PDF comportent une table des matières cliquable avec numéros de page, des signets de navigation (parties, chapitres, sections) et un balisage d'accessibilité. Le livre contient 15 infographies (corps humain, digestion, nutriments, assiette, portions avec la main, chiffres de santé, sel, sucre des boissons, habitudes, étiquettes, âges de la vie, programme de 30 jours…) et un pictogramme par partie.

**Contenu :** pages liminaires, introduction, 8 parties et 59 chapitres, 37 recettes, menus sur 7 jours, programme de 30 jours, conclusion, 4 annexes (repères nutritionnels de 40 aliments, guide des portions, 5 fiches imprimables, ressources), glossaire d'environ 65 termes, bibliographie de 127 références. Environ 117 000 mots.

## Organisation des fichiers

| Dossier | Contenu |
|---|---|
| `manuscrit/` | Un fichier Markdown par élément du livre, dans l'ordre de lecture : `00-xx` pages liminaires, `0P-00` ouverture de la partie P, `0P-CC` chapitre CC, `09-xx` conclusion et annexes |
| `livre/` | Fichiers finaux (PDF, EPUB, couverture) |
| `outils/` | Construction du livre : script, feuilles de style, couverture ; `outils/illustrations/` : infographies (`generer.py`, `dessins.py`) |
| `illustrations-a-realiser.md` | Charte graphique, liste des infographies, pistes pour une édition illustrée |

## Reconstruire le livre

```bash
python3 ebook/outils/construire-livre.py          # A4, A5 et EPUB
python3 ebook/outils/construire-livre.py a5       # un seul format
python3 ebook/outils/illustrations/generer.py     # après modification des infographies
```

Prérequis : pandoc 3, Node.js avec Playwright (Chromium), poppler (`pdftotext`), `pip install pikepdf`, et les polices Caladea, Inter et Noto Color Emoji. Le script vérifie que chaque titre de la table des matières se trouve bien à la page annoncée. Pour valider l'EPUB : `pip install epubcheck`, puis `python3 -c "from epubcheck import EpubCheck; print(EpubCheck('ebook/livre/L-Assiette-qui-protege.epub').valid)"`.

**Conventions du manuscrit :**
- les notes sont préfixées par chapitre (`[^c3-1]`) : chaque appel de note doit être unique dans tout le livre ;
- laisser une ligne vide avant une liste, un tableau, un titre ou un encadré ;
- les emplacements d'illustrations sont balisés `::: illustration` ;
- les niveaux de preuve sont notés ●●● (démontré), ●●○ (associé), ●○○ (à l'étude) et ✕ (idée reçue) ;
- les encadrés commencent par leur pictogramme en gras (🔬, ✕, 🍳, 💰, ⚠️, 🌍, 🔎), qui détermine leur couleur à la mise en page.

## Avancement

| Étape | Contenu | État | Mots |
|---|---|---|---|
| Pages liminaires | Titre, droits, avertissement, préface, mode d'emploi, table des matières, introduction | ✅ | ≈ 4 300 |
| Partie 1 — Comprendre | Chapitres 1 à 6 | ✅ | ≈ 13 500 |
| Partie 2 — Choisir | Chapitres 7 à 15 | ✅ | ≈ 16 600 |
| Partie 3 — Nourrir | Chapitres 16 à 23 | ✅ | ≈ 10 900 |
| Partie 4 — Prévenir | Chapitres 24 à 32 | ✅ | ≈ 15 800 |
| Partie 5 — Limiter | Chapitres 33 à 40 | ✅ | ≈ 12 000 |
| Partie 6 — Économiser | Chapitres 41 à 46 | ✅ | ≈ 9 200 |
| Partie 7 — Cuisiner | Chapitres 47 à 52 (37 recettes, menus) | ✅ | ≈ 13 500 |
| Partie 8 — Durer | Chapitres 53 à 59 (programme de 30 jours) | ✅ | ≈ 9 600 |
| Fin d'ouvrage | Conclusion, annexes A à D, glossaire, bibliographie, à propos | ✅ | ≈ 11 600 |
| Mise en page | PDF A4 et A5, EPUB, couverture, 15 infographies, 8 pictogrammes de partie | ✅ | |

## À compléter par l'auteure avant publication

- **Page de droits** (`manuscrit/00-01-...`) : ISBN, dépôt légal, crédits d'illustration et de mise en page, contact.
- **À propos de l'auteure** (`manuscrit/09-08-a-propos.md`) : biographie, remerciements, contact.
- **Préface** : la personnaliser si besoin avec une anecdote ou un parcours personnel.
- **Relecture professionnelle** : relecture médicale ou diététique (recommandée pour un ouvrage de santé) et correction orthotypographique.

## Points à revérifier lors de la relecture finale

- Titre exact en français de l'article Houinato et al. (2012) sur l'hypertension au Bénin.
- Chiffres OMS et IDF : les mettre à jour si de nouvelles éditions paraissent avant publication.
- Prix des parties 6 et 7 (indicatifs, fin 2026) : les vérifier sur les marchés au moment de la publication.
- Valeurs marquées « ≈ » dans l'annexe A (fonio, gari, egusi, amarante, petits poissons séchés) : les confronter à la table FAO/INFOODS d'Afrique de l'Ouest.
- Adresses des sites de l'annexe D : vérifier qu'elles sont toujours actives.
