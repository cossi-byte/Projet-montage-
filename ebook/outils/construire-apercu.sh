#!/usr/bin/env bash
# Assemble les chapitres rédigés et produit un PDF d'aperçu (notes en fin de chapitre).
# Usage : ebook/outils/construire-apercu.sh [nom-de-sortie]
set -euo pipefail
export LC_ALL=C.UTF-8
ICI="$(cd "$(dirname "$0")" && pwd)"
EBOOK="$(dirname "$ICI")"
NOM="${1:-apercu}"
mkdir -p "$EBOOK/build/fragments" "$EBOOK/apercu"
rm -f "$EBOOK"/build/fragments/*.html
# 1. Chaque fichier est converti séparément : ses notes restent à la fin du chapitre.
for f in "$EBOOK"/manuscrit/*.md; do
  base="$(basename "$f" .md)"
  pandoc "$f" --from markdown --to html5 --reference-location=document \
    --id-prefix="${base}-" -o "$EBOOK/build/fragments/$base.html"
done
# 2. Assemblage dans une page unique avec la feuille de style.
{
  printf '<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8">\n'
  printf '<title>L’Assiette qui protège — aperçu</title>\n<style>\n'
  cat "$ICI/apercu.css"
  printf '</style></head><body>\n'
  cat "$EBOOK"/build/fragments/*.html
  printf '</body></html>\n'
} > "$EBOOK/build/$NOM.html"
node "$ICI/imprimer-pdf.cjs" "$EBOOK/build/$NOM.html" "$EBOOK/apercu/$NOM.pdf"
echo "PDF : $EBOOK/apercu/$NOM.pdf"
