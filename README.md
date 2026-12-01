# IMSA — demostración de la versión Kadence (4 nov 2026)

Copia estática e independiente de la versión Kadence/Gutenberg de imsapanama.com publicada el
4 de noviembre de 2026, para presentarla al cliente. No modifica ni se conecta con WordPress.

- **Contenido:** las 28 revisiones Gutenberg del 4 nov (páginas ES/EN), las 11 fichas de proyecto
  y las 4 fichas de Portfolio, en `fuente/datos-4nov.json`.
- **Estilos:** CSS del tema hijo IMSA (`src/imsa-hijo.css`), ajustes del Personalizador del 4 nov
  (`src/ajustes-4nov.css`), base equivalente a Kadence (`src/kadence-base.css`) y estilos de bloques
  de WordPress (@wordpress/block-library 12.0.0, descargados en la compilación).
- **Formularios:** desactivados (sin envío, sin `action`). La página no recoge datos.
- **Indexación:** `noindex` en todas las páginas, `X-Robots-Tag` y `robots.txt` para no competir
  con el sitio real en buscadores.

## Construcción (Cloudflare Pages)

| Ajuste | Valor |
|---|---|
| Comando de compilación | `python3 build.py site && bash descargar-imagenes.sh site` |
| Directorio de salida | `site` |

`descargar-imagenes.sh` copia en la compilación las imágenes públicas listadas en `imagenes.txt`
(generado por `build.py`) desde `/wp-content/uploads/` del sitio de IMSA, así el sitio publicado
no depende de ese hosting.

## Local

```bash
python3 build.py site && bash descargar-imagenes.sh site
python3 -m http.server -d site 8000
```
