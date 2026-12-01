#!/usr/bin/env python3
"""Verificación de la demo IMSA después de compilar, sin tocar WordPress."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
SITE = (Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site").resolve()
DATA = json.loads((ROOT / "fuente/datos-4nov.json").read_text(encoding="utf-8"))
EN_SLUGS = {
    "home-2", "about-us", "services", "engineering", "construction",
    "preventive-maintenance", "predictive-maintenance", "corrective-maintenance",
    "projects", "contacts", "facility-management-services", "outsourcing-services",
    "imcontrol-software", "imtrack-app",
}


class Analyze(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.images = []
        self.lang = None
        self.headers = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img" and a.get("src"):
            self.images.append(a["src"])
        if tag == "nav":
            self.headers.append(a.get("aria-label", ""))


failures = []
pages = list(SITE.rglob("index.html"))
expected_min = len(DATA["MIN"]) + len(DATA["PJ"]["posts"]) * 2 + len(DATA["PF"])
if len(pages) < expected_min:
    failures.append(f"Se esperaban al menos {expected_min} páginas; se generaron {len(pages)}")

routes = {"/" if p.parent == SITE else "/" + p.parent.relative_to(SITE).as_posix() + "/" for p in pages}
for k, pg in DATA["MIN"].items():
    route = "/" if pg["slug"] == "home" else f"/{pg['slug']}/"
    if route not in routes:
        failures.append(f"Falta ruta de revisión {k}: {route}")

for page in pages:
    route = "/" if page.parent == SITE else "/" + page.parent.relative_to(SITE).as_posix() + "/"
    content = page.read_text(encoding="utf-8")
    scanner = Analyze()
    scanner.feed(content)
    is_en = route.strip("/") in EN_SLUGS or route.startswith("/en/projects/")
    lang = "en" if is_en else "es"
    if scanner.lang != lang:
        failures.append(f"{route}: atributo lang={scanner.lang!r}, esperado {lang!r}")
    nav_label = "Main navigation" if is_en else "Menú principal"
    if nav_label not in scanner.headers:
        failures.append(f"{route}: falta menú {lang}")
    for link in scanner.links:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path.startswith("/"):
            continue
        path = unquote(parsed.path)
        if path.startswith(("/wp-content/", "/assets/")):
            continue
        normalized = path if path.endswith("/") else path + "/"
        if normalized not in routes and not (SITE / path.lstrip("/")).is_file():
            failures.append(f"{route}: enlace interno inexistente {link}")
    if not scanner.images:
        failures.append(f"{route}: no se encontraron imágenes (marca o proyecto)")

for slug in ["about-us","services","engineering","construction","projects","contacts"]:
    target = SITE / slug / "index.html"
    if target.exists():
        body = target.read_text(encoding="utf-8")
        for key in ('href="/home-2/"', 'href="/contacts/"'):
            if key not in body:
                failures.append(f"/{slug}/: falta enlace EN {key}")

print(f"Páginas: {len(pages)} | Rutas únicas: {len(routes)} | Páginas de origen: {len(DATA['MIN'])} | Proyectos: {len(DATA['PJ']['posts'])}")
if failures:
    print(f"Errores detectados ({len(failures)}):")
    for f in failures[:80]:
        print(" -", f)
    sys.exit(1)
print("OK: todos los menús, idiomas, rutas y enlaces locales esenciales")
