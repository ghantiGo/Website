#!/bin/sh
# Print PDFs with all text as outlines. Going straight from SVG to PDF keeps live fonts, which scrambles Devanagari
# and drops the bold weight of the variable fonts; cairo's SVG output turns every glyph into a path first.
# Usage: scripts/booth/export_pdf.sh [panel ...]   (default: every booth/panel-*.svg except guides)
cd "$(dirname "$0")/../../booth" || exit 1
[ $# -eq 0 ] && set -- $(ls panel-*.svg | grep -v guides | sed 's/^panel-//; s/\.svg$//')
tmp=$(mktemp -d)
for p in "$@"; do
    rsvg-convert -f svg "panel-$p.svg" -o "$tmp/$p.svg" && rsvg-convert -u -f pdf "$tmp/$p.svg" -o "panel-$p.pdf" || exit 1
    echo "panel-$p.pdf: fonts=$(pdffonts "panel-$p.pdf" | tail -n +3 | wc -l | tr -d ' ') $(pdfinfo "panel-$p.pdf" | grep 'Page size' | sed 's/  */ /g')"
done
rm -rf "$tmp"
