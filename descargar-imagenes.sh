#!/usr/bin/env bash
# Descarga en paralelo imágenes públicas y originales sin modificar WordPress.
set -euo pipefail
SAL="${1:-site}"
export SAL
export CDN="https://imsa-demo-kadence.pages.dev/wp-content/uploads"
export WP="https://imsapanama.com/wp-content/uploads"
mkdir -p "$SAL/wp-content/uploads"
while IFS= read -r ruta; do
  [ -n "$ruta" ] && printf "%s\0" "$ruta"
done < imagenes.txt | xargs -0 -r -P 12 -I "{}" bash -c '
  ruta="$1"
  dest="$SAL/wp-content/uploads/$ruta"
  mkdir -p "$(dirname "$dest")"
  if curl -fsSL --retry 1 --connect-timeout 6 --max-time 18 -A "IMSA-Preview-Build/2.1" -o "$dest" "$CDN/$ruta"; then
    exit 0
  fi
  if curl -fsSL --retry 1 --connect-timeout 6 --max-time 18 -A "IMSA-Preview-Build/2.1" -o "$dest" "$WP/$ruta"; then
    exit 0
  fi
  echo "FALTA IMAGEN: $ruta"
  rm -f "$dest"
  exit 0
' _ "{}"
files=$(find "$SAL/wp-content/uploads" -type f | wc -l)
echo "Archivos de imagen descargados: $files"
