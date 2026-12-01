#!/usr/bin/env bash
# Copia en la demostración las imágenes públicas originales de IMSA (logotipo, fotos de
# servicios y proyectos) para que el sitio publicado no dependa del hosting de IMSA.
# Solo hace peticiones GET a archivos públicos de /wp-content/uploads/.
SAL="$1"; [ -z "$SAL" ] && SAL=site
ORIGEN="https://imsapanama.com/wp-content/uploads"
ok=0; fallos=0
while IFS= read -r ruta; do
  [ -z "$ruta" ] && continue
  dest="$SAL/wp-content/uploads/$ruta"
  mkdir -p "$(dirname "$dest")"
  if curl -fsSL --retry 2 --max-time 60 -A "IMSA-Demo-Build/1.0" -o "$dest" "$ORIGEN/$ruta"; then
    ok=$((ok+1))
  else
    fallos=$((fallos+1)); rm -f "$dest"; echo "No se pudo copiar: $ruta"
  fi
done < imagenes.txt
echo "Imágenes copiadas: $ok · fallidas: $fallos"
