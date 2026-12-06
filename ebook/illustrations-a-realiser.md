# Illustrations : réalisées et pistes pour la suite

Le manuscrit balise les emplacements d'illustration par un bloc `::: illustration`. Lors de la construction du livre (`outils/construire-livre.py`), chaque bloc est remplacé par l'infographie déclarée dans le dictionnaire `INFOGRAPHIES`, ou retiré s'il n'en a pas.

## Charte graphique

Palette neutre, sans référence à un drapeau ni à un pays, pour une diffusion internationale :

| Rôle | Couleur |
|---|---|
| Couleur principale (titres, texte des infographies) | vert profond `#2D6250` |
| Accent (filets, numéros, mises en valeur) | corail `#E07A5F`, corail foncé `#B24E39` pour le texte |
| Couleur secondaire (science, repères) | bleu ardoise `#3D6A8C` |
| Fonds | crème `#F7F2EA` (pages de couverture et de partie), `#FAF6F0` (infographies) |

Les aliments gardent leurs couleurs naturelles. Polices : Caladea (texte), Inter (titres, tableaux, infographies). Les mains des repères de portions sont dessinées en vert clair, sans couleur de peau.

## Infographies réalisées (intégrées aux PDF et à l'EPUB)

Elles sont produites par `outils/illustrations/generer.py`, à partir des dessins de `outils/illustrations/dessins.py` (format SVG ; l'EPUB utilise des PNG rendus automatiquement). Les chiffres reprennent ceux du texte : si le texte change, il faut mettre à jour le script.

| Emplacement | Fichier | Contenu |
|---|---|---|
| Chapitre 2 | `corps-chiffres.svg` | Silhouette humaine et huit ordres de grandeur (cellules, globules rouges, cœur, reins, cerveau, intestin, eau) |
| Chapitre 3 | `digestion.svg` | Le voyage d'un repas en sept étapes, de la bouche à l'élimination |
| Chapitre 4 | `nutriments.svg` | Les familles de nutriments : rôle et principales sources |
| Chapitre 6 | `assiette.svg` | L'Assiette qui protège : ½ légumes, ¼ féculents, ¼ protéines, eau, fruit, huile mesurée |
| Chapitre 6 | `plat-unique.svg` | La version « plat unique » : sauce aux feuilles, pâte, poisson, eau, mangue |
| Chapitre 6 et annexe B | `portions-main.svg` | Les cinq repères de la main |
| Chapitre 10 | `grain.svg` | Coupe d'un grain de céréale et ce que retire le raffinage |
| Chapitre 12 | `graisses.svg` | Composition des matières grasses (saturés, mono- et polyinsaturés) |
| Chapitre 24 | `chiffres-sante.svg` | Jauges : tension, glycémie à jeun, tour de taille (femmes, hommes), IMC |
| Chapitre 33 | `sel.svg` | Le repère de 5 g de sel par jour et quelques sources courantes |
| Chapitre 35 | `sucre-boissons.svg` | Les morceaux de sucre des boissons courantes |
| Chapitre 53 | `habitude.svg` | La boucle de l'habitude, avant et avec la stratégie « si… alors… » |
| Chapitre 55 | `etiquette.svg` | Une étiquette de céréales commentée (exemple fictif) |
| Chapitre 57 | `ages-vie.svg` | Les repères essentiels à chaque âge de la vie |
| Chapitre 59 | `programme-30-jours.svg` | La feuille de route des quatre semaines |
| Ouvertures de partie | `partie-1.svg` à `partie-8.svg` | Pictogrammes : loupe, panier, cœur, bouclier, salière, porte-monnaie, marmite, calendrier |
| Couverture | `couverture-assiette.svg` | Assiette vue du dessus avec ingrédients (verre d'eau, citron, pois chiches, avocat, tomates, herbes) |

## Pistes pour une édition illustrée

- Photos des plats des recettes (partie 7).
- Pictogrammes pour les encadrés (science, idée reçue, en cuisine, petit budget, précautions, ici et ailleurs).
- Portraits dessinés de la famille Amoussou pour les ouvertures de partie.
