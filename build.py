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
      ("Contacto", "/contacto/", [])]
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


# Resúmenes traducidos y fundamentados en las fichas originales.
# Los textos detallados y las imágenes originales se mantienen sin alteraciones.
PROYECTOS_EN = {
    "residencia-femenina-pnud-1000-2018-2019-2": ("Maintenance works (PNUD 7000)", "Photographic record of repair and maintenance work, including lighting and building improvements."),
    "residencia-femenina-pnud-1000-2018-2019": ("Female residential facility (PNUD 1000)", "Maintenance, improvements and rehabilitation at a residential facility in Panama Province."),
    "inadeh-tocumen-pnud-2000-2019": ("INADEH Tocumen (PNUD 2000)", "Upgrades to workshops and culinary training facilities at INADEH Tocumen."),
    "inadeh-chitre-pnud-4000-2019": ("INADEH Chitré (PNUD 4000)", "Electrical improvements to the INADEH technical workshops in Chitré, Herrera."),
    "edificio-707-acp-1000-2019": ("Building 707, Balboa (ACP 1000)", "Construction of an emergency exit structure for Building 707 in Balboa."),
    "inadeh-cocle-pnud-5000-2019-2020-2": ("Panama Province Government Building (PNUD 6000)", "First-phase restoration and rehabilitation works at the Government Building of Panama Province."),
    "inadeh-cocle-pnud-5000-2019-2020": ("INADEH Coclé (PNUD 5000)", "Roof replacements across four INADEH campus pavilions in Penonomé, Coclé."),
    "glaxo-smith-kline-gsk23000-2021": ("Glaxo Smith Kline (GSK23000)", "Rainwater drainage system and sump pump installation in a compressor room."),
    "glaxo-smith-kline-gsk3000-2020": ("Glaxo Smith Kline (GSK3000)", "Adaptations for a new automated production line at GSK Panama."),
    "mantenimiento-hard-services-london-and-regional-panama-2019-2021": ("Panamá Pacífico — Hard Services", "Facility maintenance services, including HVAC, mechanical and electrical work."),
    "unops-2019-2020": ("UNOPS — Humanitarian Logistics Center", "Repairs, adjustments and replacements at the Regional Logistics Center for Humanitarian Assistance."),
}


def portada_proyecto(p):
    """Portadas fotográficas de las galerías del mismo proyecto, sin stock ni imágenes externas."""
    destacada = MEDIA.get(str(p["fm"]))
    gal = re.search(r'\[gallery[^\]]*ids="([\d,\s]+)"', p["raw"])
    opciones = []
    if gal:
        for mid in gal.group(1).replace(" ", "").split(","):
            m = MEDIA.get(mid)
            if m and m.get("w") and m.get("h") and m["w"] >= m["h"]:
                opciones.append(m)
    # Preferir una imagen horizontal y evitar recortes verticales artificiales.
    if opciones:
        opciones.sort(key=lambda m: (m["w"] * m["h"], m["w"] / m["h"]), reverse=True)
        return opciones[0]
    return destacada


def info_proyecto(p, lang):
    if lang == "en":
        return PROYECTOS_EN.get(p["slug"], (texturize(p["title"]), "Documented engineering and maintenance project."))
    titulo = ("Trabajos de mantenimiento (PNUD 7000)" if p["title"] == "TRABAJOS (PNUD 7000)" else texturize(p["title"]))
    return (titulo, extracto(p["raw"]))


def tarjetas(lang):
    cards = []
    for p in POSTS:
        titulo, descripcion = info_proyecto(p, lang)
        ruta = f'/en/projects/{p["slug"]}/' if lang == "en" else f'/{p["slug"]}/'
        m = portada_proyecto(p)
        img = ""
        if m:
            imagenes.add(m["f"])
            img = f'<figure class="wp-block-post-featured-image"><a href="{ruta}"><img loading="lazy" decoding="async" src="{UP}{m["f"]}" alt="{html.escape(titulo)}" width="{m.get("w",800)}" height="{m.get("h",600)}"></a></figure>'
        cards.append(f'<li class="wp-block-post post-{p["id"]} post type-post status-publish category-proyectos-ejecutados">{img}<h3 class="wp-block-post-title"><a href="{ruta}">{html.escape(titulo)}</a></h3><div class="wp-block-post-excerpt"><p class="wp-block-post-excerpt__excerpt">{html.escape(descripcion)}</p></div></li>')
    return f'<div class="wp-block-query imsa-proyectos"><ul class="wp-block-post-template is-layout-grid columns-3">{"".join(cards)}</ul></div>'


def destacados(lang):
    seleccion = [
        "glaxo-smith-kline-gsk3000-2020",
        "edificio-707-acp-1000-2019",
        "mantenimiento-hard-services-london-and-regional-panama-2019-2021",
    ]
    cards = []
    for slug in seleccion:
        p = next((p for p in POSTS if p["slug"] == slug), None)
        if not p:
            continue
        titulo, _ = info_proyecto(p, lang)
        m = portada_proyecto(p)
        if not m:
            continue
        imagenes.add(m["f"])
        ruta = f'/en/projects/{p["slug"]}/' if lang == "en" else f'/{p["slug"]}/'
        etiqueta = "REAL PROJECT" if lang == "en" else "PROYECTO REAL"
        accion = "View case study" if lang == "en" else "Ver proyecto"
        cards.append(f'<a class="imsa-destacados__card" href="{ruta}"><img loading="lazy" src="{UP}{m["f"]}" alt="{html.escape(titulo)}"><span class="imsa-destacados__card-body"><small>{etiqueta}</small><strong>{html.escape(titulo)}</strong><span class="imsa-card-enlace">{accion} →</span></span></a>')
    etiqueta = "OUR WORK" if lang == "en" else "INGENIERÍA EN ACCIÓN"
    titulo = "Real projects. Proven experience." if lang == "en" else "Proyectos reales. Experiencia demostrable."
    p = ("Explore documented engineering, construction and maintenance work." if lang == "en" else
         "Conozca intervenciones documentadas de ingeniería, construcción y mantenimiento.")
    return f'<section class="imsa-destacados"><div class="imsa-destacados__interior"><p class="imsa-microetiqueta">{etiqueta}</p><div class="imsa-destacados__encabezado"><h2>{titulo}</h2><p>{p}</p></div><div class="imsa-destacados__grid">{"".join(cards)}</div></div></section>'


def enriquecer_inicio(contenido, lang):
    contacto = "/contacts/" if lang == "en" else "/contacto/"
    proyectos = "/projects/" if lang == "en" else "/proyectos/"
    txt1 = "Explore projects" if lang == "en" else "Explorar proyectos"
    txt2 = "Contact our team" if lang == "en" else "Contactar al equipo"
    acciones = f'<div class="imsa-hero__acciones"><a class="primario" href="{proyectos}">{txt1} →</a><a class="secundario" href="{contacto}">{txt2}</a></div>'
    if "</div></header>" in contenido:
        contenido = contenido.replace("</div></header>", acciones + "</div></header>", 1)
    return contenido + destacados(lang)


def detalle_ingles(p):
    titulo, descripcion = info_proyecto(p, "en")
    gal = re.search(r'\[gallery[^\]]*ids="([\d,\s]+)"', p["raw"])
    fotos = galeria(gal.group(1).replace(" ", "").split(","), p["id"]) if gal else ""
    original = f'/{p["slug"]}/'
    return f'''<header class="wp-block-group imsa-hero"><div class="wp-block-group imsa-hero__contenido"><p class="imsa-microetiqueta">ENGINEERING PROJECT</p><h1 class="wp-block-heading imsa-hero__titulo">{html.escape(titulo)}</h1><p class="imsa-hero__texto">{html.escape(descripcion)}</p></div></header>
<section class="wp-block-group imsa-section"><div class="imsa-case-study"><h2>Project photo gallery</h2><p>Original IMSA project photography and documented work in Panama.</p>{fotos}<p><a href="/projects/">← All projects</a> · <a href="{original}" hreflang="es">Original project description (Spanish)</a></p></div></section>'''

def pulir_texto(contenido, lang, pid):
    """Correcciones editoriales de la demo. La revisión Gutenberg fuente no se altera."""
    if lang == "en":
        correcciones = {
            "Excelence in service": "Service excellence",
            "Profesionalism and specialized knowledge": "Professional expertise and specialized knowledge",
            "Precision in costs and economies of scale": "Cost accuracy and resource efficiency",
            "We watch over the continuity of your business.": "We support the continuity of your operations.",
            "Surely you know how much an hour, a day, a month without operating costs...": "Every hour of downtime has a cost.",
            "We provide complete and comprehensive preventive, predictive and corrective maintenance services": "We provide preventive, predictive and corrective maintenance services",
            "We offer high quality services and efficiency for the maintenance of any installation": "We combine specialized expertise and reliable execution to maintain facilities.",
            "pluming, welding": "plumbing, welding",
            "We continuosly learn and improve": "We continuously learn and improve",
            "and a high levels of quality": "and a high level of quality",
            "installation and maintenance your company might require": "installation and maintenance that your company might require",
            "3 D modeling": "3D modeling",
            "to guarantee their all function properly": "to keep them working properly",
            "guarantee the operative continuity": "support operational continuity",
            "which will allow to focus your energy in your core business": "so you can focus on your core business",
        }
        for anterior, nueva in correcciones.items():
            contenido = contenido.replace(anterior, nueva)
        if pid == "15765":
            contenido = re.sub(r"<p>Brindamos servicios de gerencia de infraestructura e instalaciones tales como:[\s\S]*?</p>", "", contenido, count=1)
        if pid == "16179":
            contenido = re.sub(r"<p>En Ingeniería y Mantenimiento IM, S\.A\. somos especialistas[\s\S]*?</p>", "", contenido, count=1)
            contenido = contenido.replace(
                "Nuestra empresa se convierte en su único punto de contacto y respondemos a todas sus necesidades, requerimientos junto con el apoyo de nuestro equipo profesional conformado por técnicos calificados, administradores e ingenieros especializados en distintas disciplinas.",
                "Our team coordinates facility requirements through a single point of contact, supported by qualified technicians, administrators and engineers from different disciplines.")
            contenido = contenido.replace(
                "Garantizamos y gestionamos el adecuado funcionamiento de sus instalaciones 24 horas al día, 7 días a la semana.",
                "We coordinate and manage essential facility operations 24 hours a day, seven days a week.")
    return contenido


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
        h = enlaces_por_idioma(h, lang)
        h = pulir_texto(h, lang, pid)
        if pid in ("14468", "15897"):
            h = enriquecer_inicio(h, lang)
        if lang == "es":
            h = h.replace(">Ingenieria<", ">Ingeniería<").replace(">Precision en los costos<", ">Precisión en los costos<")
            h = h.replace("¿Quienes somos?", "¿Quiénes somos?")
        if pid == "15765":
            # Coherencia con la revisión corporativa ES; validar certificación vigente con IMSA antes de producción.
            h = re.sub(r"ISO\s*9001:\s*2008", "ISO 9001:2015", h)
        if pid == "15976":
            h = h.replace(">Contacts<", ">Contact<")
        h = uploads(h)
        ruta = "/" if pg["slug"] == "home" else f'/{pg["slug"]}/'
        cls = f"page page-id-{pid}" + (" home" if ruta == "/" else "")
        titulo_pagina = ("¿Quiénes somos?" if pid == "14093" else
                         "Contacto" if pid == "15157" else
                         "Contact" if pid == "15976" else pg["title"])
        pagina(ruta, titulo_pagina, h, ruta, lang, cls)
        rutas.append(ruta)
    for p in POSTS:
        cuerpo = f'''<article class="single-entry post-{p["id"]}"><div class="entry-content-wrap">
<header class="entry-header"><div class="entry-taxonomies"><a href="/proyectos/">Proyectos ejecutados</a></div><h1 class="entry-title">{html.escape(texturize(p["title"]))}</h1></header>
<div class="entry-content single-content">{uploads(autop(p["raw"], p["id"]))}</div>
</div></article>'''
        pagina(f'/{p["slug"]}/', texturize(p["title"]), cuerpo, "/proyectos/", "es", f"single single-post postid-{p['id']}")
        rutas.append(f'/{p["slug"]}/')
        pagina(f'/en/projects/{p["slug"]}/', info_proyecto(p, "en")[0], detalle_ingles(p), "/projects/", "en", "single single-project imsa-case-study-page")
        rutas.append(f'/en/projects/{p["slug"]}/')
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
    (SAL / "assets/css/imsa.css").write_text(hijo + "\n" + (RAIZ / "src/ajustes-4nov.css").read_text() + "\n" + (RAIZ / "src/imsa-ingenieria-2026.css").read_text())
    shutil.copy(RAIZ / "src/kadence-base.css", SAL / "assets/css/kadence-base.css")
    shutil.copy(RAIZ / "src/sitio.js", SAL / "assets/js/sitio.js")
    (SAL / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    (SAL / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    (SAL / "_redirects").write_text("/inicio/ / 301\n")
    (RAIZ / "imagenes.txt").write_text("\n".join(sorted(imagenes)) + "\n")
    print(len(rutas), "páginas,", len(imagenes), "imágenes")


main()
