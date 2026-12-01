#!/usr/bin/env python3
"""Genera la demostración estática de la versión Kadence de IMSA (4 nov 2026).

Fuente: fuente/datos-4nov.json (28 revisiones Gutenberg del 4 nov + proyectos + Portfolio).
Salida: carpeta indicada (por defecto ./site). Imágenes servidas desde /wp-content/uploads/.
"""
import html, json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SAL = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "site"
D = json.load(open(RAIZ / "fuente/datos-4nov.json", encoding="utf-8"))
UP = "/wp-content/uploads/"
CSS_HIJO = RAIZ / "src/imsa-hijo.css"
imagenes = set()

# --------------------------------------------------------------------------- menús
ES = [("Inicio", "/", []), ("Quiénes somos", "/nosotros/", []),
      ("Servicios", "/servicios/", [
          ("Ingeniería", "/ingenieria/", []), ("Construcción", "/construccion-3/", []),
          ("Mantenimiento", "#", [("Mantenimiento preventivo", "/mantenimiento-preventivo/", []),
                                  ("Mantenimiento predictivo", "/mantenimiento-predictivo/", []),
                                  ("Mantenimiento correctivo", "/mantenimiento-correctivo/", [])]),
          ("Tecnología", "#", [("IMcontrol", "/imcontrol/", []), ("IMtrack", "/imtrack/", [])]),
          ("Facility Management", "/facility-management/", []), ("Outsourcing", "/outsourcing/", [])]),
      ("Proyectos", "/proyectos/", []),
      ("Contacto", "/contacto/", [("Contáctenos", "/contacto/", []),
                                  ("Trabaja con nosotros", "https://imsapanama.com/formulario-reclutamiento", [])])]
EN = [("Home", "/home-2/", []), ("About us", "/about-us/", []),
      ("Services", "/services/", [
          ("Engineering", "/engineering/", []), ("Construction", "/construction/", []),
          ("Preventive Maintenance", "/preventive-maintenance/", []),
          ("Predictive Maintenance", "/predictive-maintenance/", []),
          ("Corrective Maintenance", "/corrective-maintenance/", []),
          ("Facility Management", "/facility-management-services/", []),
          ("Outsourcing", "/outsourcing-services/", []),
          ("IMcontrol", "/imcontrol-software/", []), ("IMtrack", "/imtrack-app/", [])]),
      ("Projects", "/projects/", []), ("Contact", "/contacts/", [])]


# Correspondencia real de las 14 páginas ES/EN conservadas en las revisiones.
ES_EN = {
    "/": "/home-2/",
    "/nosotros/": "/about-us/",
    "/servicios/": "/services/",
    "/ingenieria/": "/engineering/",
    "/construccion-3/": "/construction/",
    "/mantenimiento-preventivo/": "/preventive-maintenance/",
    "/mantenimiento-predictivo/": "/predictive-maintenance/",
    "/mantenimiento-correctivo/": "/corrective-maintenance/",
    "/facility-management/": "/facility-management-services/",
    "/outsourcing/": "/outsourcing-services/",
    "/imcontrol/": "/imcontrol-software/",
    "/imtrack/": "/imtrack-app/",
    "/proyectos/": "/projects/",
    "/contacto/": "/contacts/",
}
EN_ES = {en: es for es, en in ES_EN.items()}

def enlaces_por_idioma(contenido, lang):
    """Evita rutas españolas dentro del cuerpo inglés (y viceversa)."""
    correspondencias = ES_EN if lang == "en" else EN_ES
    for origen, destino in sorted(correspondencias.items(), key=lambda item: len(item[0]), reverse=True):
        if origen == "/":
            continue
        contenido = contenido.replace('href="' + origen + '"', 'href="' + destino + '"')
    return contenido


def menu_html(items, actual, nivel=0):
    out = []
    for t, u, hijos in items:
        cls = ["menu-item"]
        if hijos: cls.append("menu-item-has-children")
        if u == actual: cls.append("current-menu-item")
        ext = ' rel="noopener"' if u.startswith("http") else ""
        flecha = '<span class="dropdown-nav-toggle" aria-hidden="true"></span>' if hijos else ""
        sub = f'<ul class="sub-menu">{menu_html(hijos, actual, nivel + 1)}</ul>' if hijos else ""
        out.append(f'<li class="{" ".join(cls)}"><a href="{u}"{ext}><span class="nav-drop-title-wrap">{html.escape(t)}{flecha}</span></a>{sub}</li>')
    return "".join(out)


def cabecera(actual, lang="es"):
    en = lang == "en"
    nav = EN if en else ES
    inicio = "/home-2/" if en else "/"
    contacto = "/contacts/" if en else "/contacto/"
    idioma_destino = EN_ES.get(actual, "/") if en else ES_EN.get(actual, "/home-2/")
    idioma_codigo = "ES" if en else "EN"
    idioma_texto = "Español" if en else "English"
    aviso = ("PREVIEW · IMSA website · Contact forms are disabled" if en else
             "DEMOSTRACIÓN · Sitio IMSA · Formularios desactivados")
    abrir = "Open navigation" if en else "Abrir navegación"
    cerrar = "Close navigation" if en else "Cerrar navegación"
    cotizar = "Request a quote" if en else "Cotizar"
    saltar = "Skip to content" if en else "Saltar al contenido"
    return f'''<a class="skip-link" href="#main">{saltar}</a>
<div class="imsa-demo-aviso">{aviso}</div>
<header id="masthead" class="site-header">
 <div class="site-top-header-wrap"><div class="site-container top-row">
  <nav class="header-navigation secondary-navigation" aria-label="Language / Idioma"><a class="imsa-language-switch" href="{idioma_destino}" lang="{"es" if en else "en"}" hreflang="{"es" if en else "en"}"><span>{idioma_codigo}</span>{idioma_texto}</a></nav>
 </div></div>
 <div class="site-main-header-wrap"><div class="site-container main-row">
  <div class="site-branding"><a class="brand" href="{inicio}" rel="home"><img class="custom-logo" src="{UP}2022/04/logo_imsa_iso_05.png" width="420" height="75" alt="IMSA"></a></div>
  <nav class="header-navigation main-navigation" aria-label="{"Main navigation" if en else "Menú principal"}"><ul class="menu primary-menu-container">{menu_html(nav, actual)}</ul></nav>
  <div class="header-button-wrap"><a class="button" href="{contacto}">{cotizar}</a></div>
  <button class="menu-toggle-open" aria-label="{abrir}" aria-expanded="false" aria-controls="mobile-drawer"><span></span><span></span><span></span></button>
 </div></div>
</header>
<div id="mobile-drawer" class="popup-drawer" hidden>
 <div class="drawer-inner">
  <button class="menu-toggle-close" aria-label="{cerrar}">×</button>
  <nav class="mobile-navigation" aria-label="{"Mobile navigation" if en else "Menú móvil"}"><ul class="menu">{menu_html(nav, actual)}</ul></nav>
  <a class="mobile-english" href="{idioma_destino}" lang="{"es" if en else "en"}">{idioma_texto} →</a>
 </div>
</div>'''


def pie(lang="es"):
    en = lang == "en"
    nav = EN if en else ES
    tops = "".join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for t, u, _ in nav)
    marca = "IMSA · Engineering & Maintenance" if en else "IMSA · Ingeniería y Mantenimiento IM, S.A."
    idioma = "Español" if en else "English"
    cambiar = "/" if en else "/home-2/"
    return f'''<footer id="colophon" class="site-footer">
 <div class="site-container footer-row">
  <nav class="footer-navigation" aria-label="{"Footer navigation" if en else "Menú del pie"}"><ul class="menu">{tops}</ul></nav>
  <div class="footer-html">
   <p class="imsa-pie__marca">{marca}</p>
   <p>Avenida Justo Arosemena y Calle 39, Bella Vista, Panama · +507 201-9810 / 201-9811 / 201-9812 / 207-8194 · <a href="mailto:info@imsapanama.com">info@imsapanama.com</a></p>
   <p>© 2026 IMSA · <a href="{cambiar}">{idioma}</a></p>
  </div>
 </div>
</footer>'''

def pagina(ruta, titulo, cuerpo, actual, lang="es", clase="page", extra_head=""):
    doc = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(titulo)} | IMSA</title>
<link rel="icon" href="{UP}2022/04/logo_imsa_iso_05.png">
<link rel="stylesheet" href="/assets/css/block-library.css">
<link rel="stylesheet" href="/assets/css/kadence-base.css">
<link rel="stylesheet" href="/assets/css/imsa.css">
{extra_head}</head>
<body class="{clase}">
{cabecera(actual, lang)}
<main id="main" class="site-main"><div class="entry-content">
{cuerpo}
</div></main>
{pie(lang)}
<script src="/assets/js/sitio.js" defer></script>
</body>
</html>
'''
    dest = SAL / ruta.strip("/") / "index.html" if ruta != "/" else SAL / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding="utf-8")


def uploads(s):
    for m in re.findall(r'(?:src|href|iconUrl)="?\'?U/([^"\'\s>]+)', s):
        imagenes.add(m)
    return re.sub(r'(["\'])U/', r'\1' + UP, s)


# --------------------------------------------------------------------------- formularios
def formulario(fid):
    en = fid == "16635"
    L = (["Your name", "Your email", "Phone", "Subject", "Your message", "Send"] if en else
         ["Nombre", "Correo electrónico", "Teléfono", "Asunto", "Mensaje", "Enviar"])
    aviso = ("Demo: form submission is disabled. Write to info@imsapanama.com." if en else
             "Demostración: el envío está desactivado. Escríbanos a info@imsapanama.com.")
    campos = "".join(
        f'<p><label>{l}<br><span class="wpcf7-form-control-wrap"><input type="{t}" name="campo-{i}" size="40" class="wpcf7-form-control" autocomplete="off" disabled></span></label></p>'
        for i, (l, t) in enumerate(zip(L[:4], ["text", "email", "tel", "text"])))
    return f'''<div class="wpcf7 imsa-form-demo" lang="{"en" if en else "es"}"><form class="wpcf7-form" action="#" method="get" onsubmit="return false" novalidate>
{campos}<p><label>{L[4]}<br><span class="wpcf7-form-control-wrap"><textarea name="mensaje" cols="40" rows="8" class="wpcf7-form-control" disabled></textarea></span></label></p>
<p><input type="submit" value="{L[5]}" class="wpcf7-form-control wpcf7-submit" disabled></p>
<p class="imsa-form-aviso" role="note">{aviso}</p></form></div>'''


MAPA = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css">
<script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js"></script>
<style>#MyMapa{width:100%;height:450px}</style>
<div id="MyMapa"></div>
<script>
document.addEventListener('DOMContentLoaded', function () {
  var center = [8.973167, -79.533556];
  var map = L.map('MyMapa', { center: center, zoom: 17, zoomControl: false, scrollWheelZoom: true });
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 19, attribution: '&copy; OpenStreetMap contributors' }).addTo(map);
  var imgmap = L.icon({ iconUrl: 'U/2017/11/pin-1.png', iconSize: [79, 64], iconAnchor: [39, 64], popupAnchor: [0, -64] });
  L.marker(center, { icon: imgmap, zIndexOffset: 999 }).addTo(map).bindPopup(
    "<h3>Ingenieria y Mantenimiento IMSA</h3><p>Avenida Justo Arosemena y calle 39 Bella Vista</p><p>Ciudad de Panamá</p><p>Teléfonos: (+507) 201-9810/11/12</p>");
});
</script>'''

# --------------------------------------------------------------------------- proyectos
MEDIA = D["PJ"]["media"]
POSTS = sorted(D["PJ"]["posts"], key=lambda p: p["title"].lower())


def texturize(t):
    return t.replace(" - ", " – ")


def extracto(raw, n=20):
    s = re.sub(r"\[[^\]]+\]", " ", raw)
    s = re.sub(r"<(iframe|script|style)[\s\S]*?</\1>", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\xa0", " ")
    w = s.split()
    return " ".join(w[:n]) + (" […]" if len(w) > n else "")


def galeria(ids, pid):
    items = []
    for i in ids:
        m = MEDIA.get(str(i))
        if not m: continue
        imagenes.add(m["f"])
        o = "portrait" if (m["h"] or 0) > (m["w"] or 0) else "landscape"
        items.append(f'<figure class="gallery-item"><div class="gallery-icon {o}"><a href="{UP}{m["f"]}"><img loading="lazy" width="300" height="300" src="{UP}{m["f"]}" class="attachment-medium size-medium" alt=""></a></div></figure>')
    return f'<div id="gallery-{pid}" class="gallery galleryid-{pid} gallery-columns-3 gallery-size-medium">{"".join(items)}</div>'


BLOQUE = re.compile(r"^\s*<(/?)(div|p|table|tbody|tr|td|h\d|ul|ol|li|figure|iframe)\b", re.I)


def autop(raw, pid):
    raw = re.sub(r'\[gallery[^\]]*ids="([\d,\s]+)"[^\]]*\]', lambda m: "\n\n@@G" + m.group(1).replace(" ", "") + "@@\n\n", raw)
    out = []
    for chunk in re.split(r"\n\s*\n", raw.replace("\r", "")):
        c = chunk.strip()
        if not c or c == "&nbsp;": continue
        g = re.fullmatch(r"@@G([\d,]+)@@", c)
        if g:
            out.append(galeria(g.group(1).split(","), pid)); continue
        if BLOQUE.match(c):
            out.append(re.sub(r"(?<!>)\n(?!<)", "<br>\n", c))
        else:
            out.append("<p>" + c.replace("\n", "<br>\n") + "</p>")
    return "\n".join(out)


def tarjetas(lang):
    cards = []
    for p in POSTS:
        m = MEDIA.get(str(p["fm"]))
        img = ""
        if m:
            imagenes.add(m["f"])
            img = f'<figure style="aspect-ratio:4/3" class="wp-block-post-featured-image"><a href="/{p["slug"]}/" target="_self"><img loading="lazy" src="{UP}{m["f"]}" alt="{html.escape(texturize(p["title"]))}" style="width:100%;height:100%;object-fit:cover"></a></figure>'
        cards.append(f'<li class="wp-block-post post-{p["id"]} post type-post status-publish category-proyectos-ejecutados">{img}<h3 class="wp-block-post-title"><a href="/{p["slug"]}/" target="_self">{html.escape(texturize(p["title"]))}</a></h3><div class="wp-block-post-excerpt"><p class="wp-block-post-excerpt__excerpt">{html.escape(extracto(p["raw"]))}</p></div></li>')
    return f'<div class="wp-block-query imsa-proyectos"><ul class="wp-block-post-template is-layout-grid columns-3">{"".join(cards)}</ul></div>'


def block_library():
    """Estilos de los bloques de WordPress usados (paquete @wordpress/block-library 12.0.0)."""
    local = RAIZ / "src/block-library.css"
    if local.exists():
        return local.read_text()
    import urllib.request
    css = "/* @wordpress/block-library 12.0.0 (GPL-2.0-or-later) */\n"
    for b in ["paragraph", "heading", "list", "image", "group", "columns", "buttons", "button", "gallery", "table"]:
        u = f"https://cdn.jsdelivr.net/npm/@wordpress/block-library@12.0.0/build-style/{b}/style.css"
        css += re.sub(r"/\*[\s\S]*?\*/", "", urllib.request.urlopen(u, timeout=60).read().decode())
    return re.sub(r"\n\s*\n+", "\n", css)


# --------------------------------------------------------------------------- construcción
def main():
    if SAL.exists(): shutil.rmtree(SAL)
    (SAL / "assets/css").mkdir(parents=True)
    (SAL / "assets/js").mkdir(parents=True)
    rutas = []
    EN_IDS = {"15897", "15765", "15940", "15950", "15955", "15963", "15966", "15970", "15973", "15976", "16179", "16181", "16171", "16126"}
    for pid, pg in D["MIN"].items():
        h = pg["html"]
        lang = "en" if pid in EN_IDS else "es"
        if pid == "15157":
            h = re.sub(r"<!-- Leaflet CSS -->[\s\S]*?</script>(?=</div>)", lambda m: MAPA, h)
        h = h.replace("@@QUERY@@", tarjetas(lang))
        h = re.sub(r"@@FORM(\d+)@@", lambda m: formulario(m.group(1)), h)
        h = uploads(h)
        ruta = "/" if pg["slug"] == "home" else f'/{pg["slug"]}/'
        cls = f"page page-id-{pid}" + (" home" if ruta == "/" else "")
        pagina(ruta, pg["title"], h, ruta, lang, cls)
        rutas.append(ruta)
    for p in POSTS:
        cuerpo = f'''<article class="single-entry post-{p["id"]}"><div class="entry-content-wrap">
<header class="entry-header"><div class="entry-taxonomies"><a href="/proyectos/">Proyectos ejecutados</a></div><h1 class="entry-title">{html.escape(texturize(p["title"]))}</h1></header>
<div class="entry-content single-content">{uploads(autop(p["raw"], p["id"]))}</div>
</div></article>'''
        pagina(f'/{p["slug"]}/', texturize(p["title"]), cuerpo, "/proyectos/", "es", f"single single-post postid-{p['id']}")
        rutas.append(f'/{p["slug"]}/')
    for pf in D["PF"]:
        for i in pf["imgs"]: imagenes.add(i)
        figs = "".join(f'<figure class="wp-block-image size-large"><img loading="lazy" src="{UP}{i}" alt=""></figure>' for i in pf["imgs"])
        cuerpo = f'''<header class="wp-block-group imsa-hero"><div class="wp-block-group imsa-hero__contenido"><p class="imsa-microetiqueta">PORTFOLIO</p><h1 class="wp-block-heading imsa-hero__titulo">{html.escape(pf["title"])}</h1></div></header>
<div class="wp-block-group imsa-section"><figure class="wp-block-gallery has-nested-images columns-3 is-cropped imsa-portfolio-galeria">{figs}</figure></div>'''
        pagina(f'/portfolio_page/{pf["s"]}/', pf["title"], cuerpo, "", "es", "portfolio_page-template-default single")
        rutas.append(f'/portfolio_page/{pf["s"]}/')
    imagenes.add("2022/04/logo_imsa_iso_05.png")
    imagenes.add("2017/11/pin-1.png")
    # 404
    pagina("/404-tmp/", "Página no incluida", '<header class="wp-block-group imsa-hero"><div class="wp-block-group imsa-hero__contenido"><p class="imsa-microetiqueta">DEMOSTRACIÓN</p><h1 class="wp-block-heading imsa-hero__titulo">Página no incluida en la demostración</h1><p class="imsa-hero__texto">Esta dirección no forma parte de la copia de demostración. <a href="/">Volver al inicio</a> · <a href="/home-2/">English</a></p></div></header>', "", "es", "error404")
    (SAL / "404-tmp/index.html").rename(SAL / "404.html"); (SAL / "404-tmp").rmdir()
    # CSS
    (SAL / "assets/css/block-library.css").write_text(block_library())
    hijo = re.sub(r"^/\*[\s\S]*?\*/", "", CSS_HIJO.read_text(), count=1)
    (SAL / "assets/css/imsa.css").write_text(hijo + "\n" + (RAIZ / "src/ajustes-4nov.css").read_text())
    shutil.copy(RAIZ / "src/kadence-base.css", SAL / "assets/css/kadence-base.css")
    shutil.copy(RAIZ / "src/sitio.js", SAL / "assets/js/sitio.js")
    (SAL / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    (SAL / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    (SAL / "_redirects").write_text("/inicio/ / 301\n")
    (RAIZ / "imagenes.txt").write_text("\n".join(sorted(imagenes)) + "\n")
    print(len(rutas), "páginas,", len(imagenes), "imágenes")


main()
