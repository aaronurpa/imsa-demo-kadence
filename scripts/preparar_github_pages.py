#!/usr/bin/env python3
"""Adaptar la demo estática de IMSA para GitHub Pages bajo /imsa-demo-kadence/.
No modifica los datos originales ni toca el WordPress del cliente.
"""
import re
import sys
from pathlib import Path

site = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
prefix = "/imsa-demo-kadence"
pages = list(site.rglob("*.html"))
for page in pages:
    data = page.read_text(encoding="utf-8")
    # Todos los enlaces y recursos locales están expresados desde la raíz
    # para Cloudflare. Añadir prefijo solo en la versión GitHub Pages.
    data = re.sub(r'(\b(?:href|src|poster|action)="/)(?!/)', lambda m: m.group(1) + prefix.lstrip("/") + "/", data)
    # El prefijo es /imsa-demo-kadence/ (el replacement anterior parte de "/").
    page.write_text(data, encoding="utf-8")
for css in site.rglob("*.css"):
    data = css.read_text(encoding="utf-8")
    data = data.replace("url(/wp-content/", f"url({prefix}/wp-content/")
    data = data.replace("url('/wp-content/", f"url('{prefix}/wp-content/")
    data = data.replace('url("/wp-content/', f'url("{prefix}/wp-content/')
    css.write_text(data, encoding="utf-8")
(site / ".nojekyll").write_text("", encoding="utf-8")
print(f"Preparadas {len(pages)} páginas HTML para GitHub Pages")
