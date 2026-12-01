#!/usr/bin/env bash
# Descargar fotos públicas, sin escribir ni modificar WordPress.
set -u
SAL="${1:-site}"
CDN="https://imsa-demo-kadence.pages.dev/wp-content/uploads"
WP="https://imsapanama.com/wp-content/uploads"
ok=0; fallos=0
while IFS= read -r ruta; do
  [ -z "$ruta" ] && continue
  dest="$SAL/wp-content/uploads/$ruta"
  mkdir -p "$(dirname "$dest")"
  if curl -fsSL --retry 1 --connect-timeout 8 --max-time 30 -A "IMSA-Preview-Build/2.0" -o "$dest" "$CDN/$ruta"; then
    ok=$((ok+1))
  elif curl -fsSL --retry 1 --connect-timeout 8 --max-time 30 -A "IMSA-Preview-Build/2.0" -o "$dest" "$WP/$ruta"; then
    ok=$((ok+1))
  else
    fallos=$((fallos+1))
    rm -f "$dest"
    echo "FALTA IMAGEN: $ruta"
  fi
done < imagenes.txt
echo "Imágenes copiadas: $ok · fallidas: $fallos"
if [ "$fallos" -gt 0 ]; then
  echo "ADVERTENCIA: faltan fotografías; revisar antes de presentar."
fi
