# L'Assiette qui protège — Jeanne NOAMESHI

Ebook de prévention par l'alimentation. Le plan validé se trouve dans [`00-plan-editorial.md`](00-plan-editorial.md).

## Organisation des fichiers

| Dossier | Contenu |
|---|---|
| `manuscrit/` | Un fichier Markdown par élément du livre, numéroté dans l'ordre de lecture : `00-xx` pour les pages liminaires, `01-xx` pour la partie 1, etc. |
| `apercu/` | PDF d'aperçu (format A5, lisible sur smartphone) produit à chaque livraison |
| `outils/` | Script d'assemblage (`construire-apercu.sh`), feuille de style et impression PDF |

Pour générer un aperçu : `ebook/outils/construire-apercu.sh nom-du-fichier` (nécessite pandoc et Playwright).

Conventions du manuscrit :
- les notes de bas de page sont préfixées par chapitre (`[^c3-1]`) pour éviter les doublons lors de l'assemblage ;
- les emplacements d'illustrations sont balisés `::: illustration` ;
- les niveaux de preuve sont notés ●●● (démontré), ●●○ (associé), ●○○ (à l'étude) et ✕ (idée reçue).

## Avancement

| Livraison | Contenu | État | Mots |
|---|---|---|---|
| 1 | Pages liminaires, introduction, partie 1 (chapitres 1 à 6) | ✅ Rédigée | ≈ 17 700 |
| 2 | Partie 2 (chapitres 7 à 15) | À venir | |
| 3 | Partie 3 (chapitres 16 à 23) | À venir | |
| 4 | Partie 4 (chapitres 24 à 32) | À venir | |
| 5 | Partie 5 (chapitres 33 à 40) | À venir | |
| 6 | Partie 6 (chapitres 41 à 46) | À venir | |
| 7 | Partie 7 (chapitres 47 à 52, recettes et menus) | À venir | |
| 8 | Partie 8 (chapitres 53 à 59), conclusion, annexes | À venir | |
| 9 | Glossaire, bibliographie, relecture, mise en page PDF et EPUB | À venir | |

## À compléter par l'auteure

- ISBN, dépôt légal, crédits d'illustration et contact (page de droits)
- Biographie pour la page « À propos de l'auteure »
- Préface : la personnaliser si besoin avec une anecdote ou un parcours personnel

## Points à revérifier lors de la relecture finale

- Titre exact en français de l'article Houinato et al. (2012) sur l'hypertension au Bénin
- Mettre à jour les chiffres OMS et IDF si de nouvelles éditions paraissent avant publication
