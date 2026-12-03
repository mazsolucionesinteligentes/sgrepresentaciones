"""Arma el sitio de SG Representaciones (diseño 2026-12 "escenario").
Los artistas viven en data/artistas.json (lo escribe el panel /admin vía Supabase). Correr: python3 generar.py
Nada de scripts ni estilos inline: todo el JS está en sitio.js y el CSS en estilo.css (CSP estricta)."""
from pathlib import Path
from urllib.parse import quote
import html, json, re

AQUI = Path(__file__).parent
CONTACTOS = [("Alejo", "5491150374720", "11 5037-4720"), ("Sergio", "5491155862649", "11 5586-2649")]
INSTAGRAM = "sg_representaciones_"
DOMINIO = "https://sgrepresentaciones.ar"
DOMINIO_ACTIVO = True
GENEROS = "la movida tropical, la cumbia y el cuarteto"
SUPABASE = "https://tochoakhvmjkeckdcujf.supabase.co"
V = "20261203"  # versión de estilo.css / sitio.js (cambiarla al tocarlos, para que no quede caché vieja)

ARTISTAS = [a for a in json.loads((AQUI / "data" / "artistas.json").read_text(encoding="utf-8")) if a.get("visible", True)]
ARTISTAS.sort(key=lambda a: a.get("orden", 0))

# Foto de tarjeta (en vivo, vertical) y encuadre. Si el archivo no existe se usa la foto del panel.
# TODO al ampliar el panel: que esto y GENERO sean campos editables del artista.
FOTO_TARJETA = {"los-palmeras": ("img/palmeras-vivo.jpg", "50% 30%"), "xochilt": ("img/xochilt-1.jpg", "50% 25%"),
                "sonora-tropicana": ("img/tropicana-vivo-2.jpg", "50% 30%"), "sonora-skandalo": ("img/skandalo-vivo-2.jpg", "50% 30%"),
                "aaron-y-su-grupo-ilusion": ("img/aaron-vivo.jpg", "62% 40%"), "mike-rodriguez-jr": ("img/mike-rodriguez-grupo.jpg", "50% 40%")}
GENERO = {"los-palmeras": ("Cumbia · Santa Fe, Argentina", "cumbia"), "xochilt": ("Cumbia sonidera · México", "sonidera"),
          "sonora-tropicana": ("Tropical · Medellín, Colombia", "tropical"), "sonora-skandalo": ("Cumbia · Buenos Aires", "cumbia"),
          "aaron-y-su-grupo-ilusion": ("Cumbia romántica · México", "cumbia sonidera"), "mike-rodriguez-jr": ("Cumbia sonidera · México", "sonidera")}
FILTROS = [("todos", "Todos"), ("cumbia", "Cumbia"), ("sonidera", "Sonidera"), ("tropical", "Tropical")]

# Íconos propios (SVG de trazo) para los equipos
ICONOS = {
    "sonido": '<path d="M8 4h16l-2 6H10zM10 12h12l-2 6h-8zM12 20h8l-1 5h-6z"/><path d="M27 9c2 2 2 6 0 8M29.5 6.5c3.5 3.5 3.5 9.5 0 13"/>',
    "monitor": '<path d="M4 24 10 9h12l6 15z"/><circle cx="16" cy="18" r="4"/><circle cx="16" cy="12" r="1.2"/>',
    "consola": '<rect x="3" y="7" width="26" height="18" rx="2"/><path d="M9 11v10M16 11v10M23 11v10"/><path d="M7 16h4M14 13h4M21 18h4"/>',
    "micro": '<rect x="12" y="3" width="8" height="13" rx="4"/><path d="M8 13a8 8 0 0 0 16 0M16 21v7M11 28h10"/><path d="M12 8h8M12 11h8"/>',
    "led": '<rect x="3" y="5" width="26" height="16" rx="1"/><path d="M3 10.3h26M3 15.6h26M9.5 5v16M16 5v16M22.5 5v16M11 27h10M16 21v6"/>',
    "dj": '<rect x="3" y="7" width="26" height="18" rx="2"/><circle cx="10" cy="16" r="5"/><circle cx="10" cy="16" r="1"/><circle cx="22" cy="16" r="5"/><circle cx="22" cy="16" r="1"/>',
}
# (icono, título, items, fotos [(archivo en equipos/, epígrafe)]) — si tiene fotos, la caja abre un cuadro con las fotos
EQUIPOS = [
    ("sonido", "Sistema de sonido principal", ["Line array dBTechnologies DVA T12 (hasta 10 módulos)",
                                              "4 subwoofers dBTechnologies DVA S30N (doble 18\")",
                                              "Refuerzos line array STS Suono 8 para otros sectores"],
     [("t12.jpg", "Line array dBTechnologies DVA T12"), ("s30n.jpg", "Subwoofer dBTechnologies DVA S30N (doble 18\")")]),
    ("monitor", "Monitoreo", ["8 monitores dBTechnologies DVX"], [("dvx.jpg", "Monitor de escenario dBTechnologies DVX")]),
    ("consola", "Consolas", ["Consola digital Allen & Heath SQ-6 (24 canales, expandible a 48)",
                             "Consola digital Allen & Heath Qu-32 (38 entradas)",
                             "Consola digital Allen & Heath Qu-24C (30 entradas)"],
     [("sq6.jpg", "Consola digital Allen & Heath SQ-6"), ("sq6-detalle.jpg", "Allen & Heath SQ-6: pantalla táctil"),
      ("qu32.jpg", "Consola digital Allen & Heath Qu-32"), ("qu24c.jpg", "Consola digital Allen & Heath Qu-24C")]),
    ("micro", "Micrófonos", ["Inalámbricos Shure Beta 58 QLXD4 y Sennheiser G4 EW100",
                             "Shure Beta 58, SM58, Beta 57, PG56 y condenser Shure 81",
                             "Sennheiser 904 para batería · pies y cableado Neutrik"],
     [("beta58.jpg", "Shure Beta 58 (también inalámbrico QLXD4)"), ("sm58.jpg", "Shure SM58"), ("beta57.jpg", "Shure Beta 57"),
      ("sm81.jpg", "Condenser Shure SM81"), ("e904.jpg", "Sennheiser e904 para batería")]),
    ("led", "Pantalla LED", ["Pantalla LED de 5 x 3 metros con estructura", "Armado, operación técnica y desarmado incluidos"], []),
    ("dj", "DJ", ["Controlador Pioneer XDJ-RX", "DJ profesional y musicalización para todo el evento"],
     [("xdjrx.jpg", "Controlador Pioneer DJ XDJ-RX")]),
]

TAREAS = ["Transporte de bandas (chofer)", "Carga y transporte de equipos", "Armado y conexión de sonido",
          "Operación de consola / sonidista", "Iluminación", "Pantallas LED", "DJ", "Escenarios y estructuras",
          "Producción y organización de eventos", "Seguridad / logística en eventos"]
ZONAS = ["CABA", "Zona norte", "Zona sur", "Zona oeste", "Otra provincia"]


# ---------------------------------------------------------------- utilidades
def esc(s):
    return html.escape(s or "", quote=True)


def md(s):
    """Texto del panel → HTML seguro: escapa todo y convierte **negrita** y saltos de línea."""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return "<br>".join(s.splitlines())


def src(u, p=""):
    """Rutas propias del repo llevan prefijo; las de internet (Supabase, etc.) van tal cual."""
    return esc(u if u.startswith(("http://", "https://")) else p + u)


def wa(num, texto=""):
    return f"https://wa.me/{num}" + (f"?text={quote(texto)}" if texto else "")


ICONO_WA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 13.9c-.2.6-1.3 '
            '1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 '
            '2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2'
            '.5.3.1.2.1.7-.1 1.3z"/></svg>')


def foto_tarjeta(a):
    f = FOTO_TARJETA.get(a["slug"])
    if f and (AQUI / f[0]).exists():
        return f
    if a.get("foto"):
        return a["foto"], "50% 30%"
    if a.get("galeria"):
        return a["galeria"][0], "50% 30%"
    return None


def video_html(v, p=""):
    u = v.get("url", "")
    tipo = v.get("tipo", "archivo")
    if tipo == "youtube" or "youtu" in u:
        m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/|live/)([\w-]{11})", u)
        if not m:
            return ""
        vertical = " vertical" if "shorts/" in u else ""
        return (f'<iframe class="emb{vertical}" src="https://www.youtube-nocookie.com/embed/{m.group(1)}" loading="lazy" '
                'title="Video" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>')
    if tipo == "instagram" or "instagram.com" in u:
        m = re.search(r"instagram\.com/(?:[\w.]+/)?(reel|reels|p|tv)/([\w-]+)", u)
        if not m:
            return ""
        kind = "reel" if m.group(1).startswith("reel") else m.group(1)
        return f'<iframe class="emb ig" src="https://www.instagram.com/{kind}/{m.group(2)}/embed" loading="lazy" title="Video de Instagram" allowfullscreen></iframe>'
    poster = f' poster="{src(v["poster"], p)}"' if v.get("poster") else ""
    pre = "none" if poster else "metadata"
    return f'<video controls preload="{pre}" playsinline{poster}><source src="{src(u, p)}" type="video/mp4"></video>'


# ---------------------------------------------------------------- bloques
def tarjeta(a, p=""):
    nom = esc(a["nombre"])
    etiqueta, generos = GENERO.get(a["slug"], ("", ""))
    f = foto_tarjeta(a)
    foto = (f'<img src="{src(f[0], p)}" alt="{nom} en vivo" loading="lazy" data-pos="{f[1]}">' if f
            else f'<img class="solo-logo" src="{src(a.get("logo", "logos/sg.png"), p)}" alt="{nom}" loading="lazy">')
    logo = f'<img class="artista-logo" src="{src(a["logo"], p)}" alt="" loading="lazy">' if a.get("logo") else ""
    href = f'{p}{esc(a["slug"])}/'
    contratar = (f'<a class="btn oro chico" href="#evento" data-artista="{nom}">Contratar</a>' if not p
                 else f'<a class="btn oro chico" href="{p}?artista={quote(a["slug"])}#evento">Contratar</a>')
    return f'''<article class="artista" data-aparecer data-generos="{generos}">
  <a class="artista-foto" href="{href}" aria-label="Ver a {nom}">{foto}</a>
  <div class="artista-txt">{logo}
    <p class="etiqueta">{esc(etiqueta)}</p>
    <h3><a href="{href}">{nom}</a></h3>
    <p class="sub">{md(a.get("sub", ""))}</p>
    <div class="artista-acc"><a class="ver" href="{href}">Videos y fotos</a>{contratar}</div>
  </div>
</article>'''


def cualquiera(p=""):
    destino = '#evento" data-artista="Otro artista' if not p else f'{p}?artista=otro#evento'
    return f'''<section class="otro" data-aparecer aria-label="Contratá cualquier artista">
  <p class="kicker">¿Buscás otro artista?</p>
  <h2>Te conseguimos casi cualquier artista de {GENEROS}</h2>
  <p>Además de nuestra cartelera, tenemos <b>contacto directo con los grupos más convocantes del país</b>. Decinos a quién querés para tu fiesta, boliche, club o evento, y nosotros nos encargamos de todo.</p>
  <div class="botones"><a class="btn oro" href="{destino}">Decinos a quién buscás</a></div>
</section>'''


def directo():
    return "".join(f'''<div class="persona"><h4>{nom}</h4><p class="tel">{vis}</p>
      <a class="btn wa" href="{wa(n, "Hola, vi la web de SG Representaciones y quiero consultar por un evento")}" target="_blank" rel="noopener">{ICONO_WA}WhatsApp {nom}</a></div>'''
                   for nom, n, vis in CONTACTOS)


def insta():
    return (f'<a class="insta" href="https://www.instagram.com/{INSTAGRAM}/" target="_blank" rel="noopener">'
            '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>'
            f'@{INSTAGRAM}</a>')


def formulario():
    opciones = "".join(f'<option value="{esc(a["nombre"])}" data-slug="{esc(a["slug"])}">{esc(a["nombre"])}</option>' for a in ARTISTAS)
    radios = "".join(f'<label class="radio"><input type="radio" name="a" value="{n}"{" checked" if k == 0 else ""}> {nom}</label>'
                     for k, (nom, n, _) in enumerate(CONTACTOS))
    return f'''<form class="evento" id="evento" novalidate data-aparecer>
  <h3>Armá tu consulta</h3>
  <p class="ayuda">Contanos lo básico y te dejamos el mensaje listo para mandar por WhatsApp. Los datos no se guardan en ningún lado.</p>
  <label>Tu nombre *<input name="nombre" required maxlength="60" autocomplete="name"></label>
  <div class="dos"><label>Necesito *<select name="que" required>
    <option>Un artista</option><option>Sonido, pantalla o DJ</option><option>Artista + sonido</option></select></label>
  <label>Artista<select name="artista"><option value="A definir">Todavía no sé</option>{opciones}<option value="Otro artista" data-slug="otro">Otro (lo cuento abajo)</option></select></label></div>
  <div class="dos"><label>Fecha<input name="fecha" type="date"></label>
  <label>Tipo de evento *<select name="tipo" required><option value="">Elegí</option><option>Fiesta / cumpleaños</option><option>Casamiento</option>
    <option>Boliche o club</option><option>Festival o evento público</option><option>Empresa</option><option>Otro</option></select></label></div>
  <div class="dos"><label>Localidad *<input name="lugar" required maxlength="60" placeholder="Ej: Morón"></label>
  <label>Invitados aprox.<input name="personas" inputmode="numeric" maxlength="6"></label></div>
  <label>Comentarios<textarea name="mas" rows="3" maxlength="500" placeholder="Horario, salón, si ya tienen sonido…"></textarea></label>
  <fieldset><legend>Mandárselo a</legend>{radios}</fieldset>
  <p class="error" role="alert" hidden>Falta completar los campos con *.</p>
  <button class="btn oro grande" type="submit">{ICONO_WA}Abrir WhatsApp con el mensaje</button>
</form>'''


def equipos():
    out = []
    for k, (i, t, xs, fs) in enumerate(EQUIPOS):
        ico = f'<svg class="ico" viewBox="0 0 32 32" aria-hidden="true">{ICONOS[i]}</svg>'
        lista = "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"
        if not fs:
            out.append(f'<li data-aparecer><div class="equipo">{ico}<h3>{esc(t)}</h3>{lista}</div></li>')
            continue
        fotos = "".join(f'<figure><img src="equipos/{f}" alt="{esc(c)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for f, c in fs)
        out.append(f'''<li data-aparecer><button type="button" class="equipo" data-abrir="eq{k}">{ico}<h3>{esc(t)}</h3>{lista}
  <span class="ver-fotos">Ver fotos de los equipos</span></button>
  <dialog id="eq{k}" class="eqdlg" aria-label="{esc(t)}"><div class="dlg-cab"><h3>{esc(t)}</h3><button type="button" class="cerrar" data-cerrar>Cerrar</button></div>
  <div class="eqfotos">{fotos}</div></dialog></li>''')
    return "\n".join(out)


def escena():
    focos = [(a, foto_tarjeta(a)) for a in ARTISTAS if foto_tarjeta(a)][:3]
    figuras = "".join(f'<figure class="foco f{k}"><img src="{src(f[0])}" alt="" data-pos="{f[1]}"><figcaption>{esc(a["nombre"])}</figcaption></figure>'
                      for k, (a, f) in enumerate(focos))
    return f'''<section class="escena" aria-label="SG Representaciones">
  <div class="escena-fija">
    <div class="escena-txt">
      <p class="kicker">Más de 20 años en el rubro artístico</p>
      <h1>Contratá a los artistas que <span>hacen bailar a todos.</span></h1>
      <p class="lead">Cumbia, tropical y cuarteto de Argentina, México e internacionales. Shows en todo Buenos Aires y en el resto del país.</p>
      <div class="botones"><a class="btn oro" href="#artistas">Ver artistas</a><a class="btn borde" href="#evento">Armar mi consulta</a></div>
      <ul class="confianza"><li>Zona norte, sur y oeste</li><li>Viajamos a otras provincias</li><li>Sonido, pantalla y DJ</li></ul>
    </div>
    <div class="escenario" aria-hidden="true">
      <div class="truss">{"".join(f'<i class="tacho t{k}"></i>' for k in range(6))}</div>
      {"".join(f'<div class="haz h{k}"></div>' for k in range(6))}
      <div class="figuras">{figuras}</div>
      <div class="humo"></div><div class="piso"></div>
    </div>
  </div>
  <p class="pista">↓ Bajá y se prende el escenario</p>
</section>'''


def contacto(p=""):
    if p:  # en las páginas internas: botón al formulario de la portada + hablar directo
        cuerpo = f'''<div class="consulta-corta" data-aparecer><h3>¿Querés pedir fecha?</h3>
      <p>Armá tu consulta en un minuto y te queda el mensaje listo para WhatsApp.</p>
      <a class="btn oro grande" href="{p}#evento">Armar mi consulta</a></div>'''
    else:
        cuerpo = formulario()
    return f'''<section class="bloque contacto" id="contacto">
  <div class="bloque-tit" data-aparecer><p class="kicker">Contacto</p><h2>Contanos de tu evento</h2></div>
  <div class="contacto-grid">
    {cuerpo}
    <aside class="directo" data-aparecer><h3>¿Preferís hablar directo?</h3>{directo()}{insta()}</aside>
  </div>
</section>'''


# ---------------------------------------------------------------- documento
def csp():
    return ("default-src 'self'; "
            f"img-src 'self' data: {SUPABASE}; media-src 'self' {SUPABASE}; "
            "frame-src https://www.youtube-nocookie.com https://www.instagram.com; "
            "script-src 'self'; style-src 'self'; font-src 'self'; connect-src 'self'; "
            "object-src 'none'; base-uri 'self'; form-action 'none'")


def esquema(extra=None):
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "SG Representaciones",
           "url": DOMINIO + "/", "logo": DOMINIO + "/logos/sg.png",
           "description": f"Representación y contratación de artistas de {GENEROS}. Alquiler de sonido, pantallas LED y DJ.",
           "areaServed": "Argentina", "sameAs": [f"https://www.instagram.com/{INSTAGRAM}/"],
           "contactPoint": [{"@type": "ContactPoint", "telephone": "+" + n, "contactType": "sales", "name": nom,
                             "availableLanguage": "es"} for nom, n, _ in CONTACTOS]}
    seguro = lambda d: (json.dumps(d, ensure_ascii=False)  # ningún <, > ni & literal: un nombre no puede cerrar el <script>
                        .replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026"))
    return "".join('<script type="application/ld+json">' + seguro(d) + "</script>" for d in [org] + ([extra] if extra else []))


def documento(titulo, desc, ruta, p, cuerpo, clase="", extra_ld=None, noindex=False):
    canon = f'<link rel="canonical" href="{DOMINIO}/{ruta}">' if DOMINIO_ACTIVO and not noindex else ""
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    nav = f'<a href="{p}#artistas">Artistas</a><a href="{p}#sonido">Sonido</a><a href="{p}#nosotros">Nosotros</a><a href="{p}#contacto">Contacto</a>'
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp()}">
<meta name="referrer" content="strict-origin-when-cross-origin">
{robots}<title>{titulo}</title>
<meta name="description" content="{desc}">
{canon}
<meta property="og:type" content="website">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMINIO}/logos/sg.png">
<meta property="og:locale" content="es_AR">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="{p}logos/favicon-192.png">
<link rel="icon" type="image/png" sizes="96x96" href="{p}logos/favicon-96.png">
<link rel="apple-touch-icon" href="{p}logos/apple-touch-icon.png">
<link rel="preload" href="{p}fuentes/figtree.woff2?v={V}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}fuentes/bigshoulders.woff2?v={V}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}estilo.css?v={V}">
<script src="{p}sitio.js?v={V}" defer></script>
{esquema(extra_ld)}
</head>
<body class="{clase}">
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="top">
  <a class="marca" href="{p or './'}"><img src="{p}logos/sg.png" alt="SG Representaciones" width="52" height="52"><span>SG<small>Representaciones</small></span></a>
  <nav aria-label="Secciones">{nav}</nav>
  <a class="btn oro top-cta" href="{p}#evento">Contratar</a>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><img src="{p}logos/sg.png" alt="" width="56" height="56" loading="lazy">
<p>SG Representaciones · Contratación de artistas de {GENEROS} · Buenos Aires, Argentina</p>
<p><a href="{p}trabajo/">Trabajá con nosotros</a></p></footer>
<nav class="barra-celu" aria-label="Contratar"><a class="btn oro" href="{p}#evento">Contratar un artista</a></nav>
</body>
</html>
"""


# ---------------------------------------------------------------- páginas
def portada():
    filtros = "".join(f'<button type="button" data-filtro="{k}" aria-pressed="{"true" if k == "todos" else "false"}">{t}</button>' for k, t in FILTROS)
    nombres = esc(", ".join(a["nombre"] for a in ARTISTAS))
    cuerpo = f"""{escena()}
<section class="bloque" id="artistas">
  <div class="bloque-tit" data-aparecer><p class="kicker">Cartelera</p><h2>Nuestros artistas</h2>
  <p class="bajada">Tocá un artista para ver sus videos y fotos.</p></div>
  <div class="filtros" role="group" aria-label="Filtrar por género">{filtros}</div>
  <div class="cartelera">
{chr(10).join(tarjeta(a) for a in ARTISTAS)}
  </div>
</section>
{cualquiera()}
<section class="bloque sonido" id="sonido">
  <div class="bloque-tit" data-aparecer><p class="kicker">Alquiler</p><h2>Sonido, pantallas y DJ</h2>
  <p class="bajada">Equipamos boliches, fiestas, salones, escenarios y eventos de todo tamaño, con equipos profesionales de primeras marcas. Tocá cada equipo para ver las fotos.</p></div>
  <ul class="equipos">
{equipos()}
  </ul>
  <div class="botones centro" data-aparecer><a class="btn borde" href="#evento" data-que="Sonido, pantalla o DJ">Pedir presupuesto de sonido</a></div>
</section>
<section class="bloque nosotros" id="nosotros">
  <div class="nos-foto" data-aparecer><img src="img/obelisco.jpg" alt="El equipo de SG Representaciones" loading="lazy"></div>
  <div class="nos-txt" data-aparecer><p class="kicker">Quiénes somos</p><h2>Una empresa seria, con más de 20 años en el rubro</h2>
  <p>Trabajamos con muchos grupos, no solamente los de esta cartelera: acá están los más importantes.</p>
  <p>Representamos artistas de <b>Argentina, México y de todo el ámbito internacional</b>.</p>
  <p><b>¿Dónde trabajamos?</b> En todo Buenos Aires —zona norte, zona sur y zona oeste— y también viajamos a otras provincias.</p></div>
</section>
{contacto()}"""
    return documento("SG Representaciones · Contratación de artistas de cumbia, tropical y cuarteto",
                     f"Contratá artistas de {GENEROS} para tu evento: {nombres} y muchos más. Más de 20 años en el rubro. Alquiler de sonido, pantallas LED y DJ en Buenos Aires.",
                     "", "", cuerpo, "inicio")


def pagina_artista(a):
    p = "../"
    n = esc(a["nombre"])
    etiqueta, _ = GENERO.get(a["slug"], ("", ""))
    f = (a["foto"], "50% 35%") if a.get("foto") else foto_tarjeta(a)  # la foto principal del panel; si no hay, la de la tarjeta
    foto = f'<img src="{src(f[0], p)}" alt="{n}" data-pos="{f[1]}">' if f else ""
    logo = f'<img class="ficha-logo" src="{src(a["logo"], p)}" alt="Logo de {n}">' if a.get("logo") else ""
    integ = ""
    if a.get("integrantes"):
        integ = '<h2 class="sub-tit">Integrantes</h2><ul class="integrantes">' + "".join(
            f"<li><b>{esc(i['nombre'])}</b>" + (f" — {esc(i['rol'])}" if i.get("rol") else "") + "</li>"
            for i in a["integrantes"] if i.get("nombre")) + "</ul>"
    vids = [x for x in (video_html(v, p) for v in a.get("videos", [])) if x]
    videos = f'<section class="bloque media" data-aparecer><h2 class="sub-tit">Videos</h2><div class="videos">{"".join(vids)}</div></section>' if vids else ""
    gal = a.get("galeria") or []
    fotos = (f'<section class="bloque media" data-aparecer><h2 class="sub-tit">Fotos</h2><div class="galeria">'
             + "".join(f'<img src="{src(g, p)}" alt="{n} en vivo" loading="lazy">' for g in gal) + "</div></section>") if gal else ""
    otros = "".join(tarjeta(o, p) for o in ARTISTAS if o is not a)
    cuerpo = f"""<p class="volver"><a href="{p}#artistas">‹ Todos los artistas</a></p>
<section class="ficha">
  <div class="ficha-foto" data-aparecer>{foto}</div>
  <div class="ficha-txt" data-aparecer>{logo}
    <p class="etiqueta">{esc(etiqueta)}</p>
    <h1><small>Contratar a</small>{n}</h1>
    <p class="sub">{md(a.get("sub", ""))}</p>
    <p class="texto">{md(a.get("texto", ""))}</p>
    {integ}
    <div class="botones"><a class="btn oro" href="{p}?artista={quote(a["slug"])}#evento">Consultar fecha</a></div>
  </div>
</section>
{videos}{fotos}
{cualquiera(p)}
<section class="bloque"><div class="bloque-tit" data-aparecer><p class="kicker">Cartelera</p><h2>Otros artistas</h2></div>
<div class="cartelera">{otros}</div></section>
{contacto(p)}"""
    ld = {"@context": "https://schema.org", "@type": "MusicGroup", "name": a["nombre"], "genre": ["Cumbia", "Tropical"],
          "url": f"{DOMINIO}/{a['slug']}/",
          "image": a["foto"] if a.get("foto", "").startswith("http") else f"{DOMINIO}/{a.get('foto', '')}"}
    return documento(f"Contratar a {n} para tu evento · SG Representaciones",
                     f"Contratá a {n} para fiestas, boliches, clubes y eventos en Buenos Aires y todo el país. Videos, fotos e info del show. Escribinos por WhatsApp a SG Representaciones.",
                     f"{a['slug']}/", p, cuerpo, "interna", ld)


def pagina_trabajo():
    tareas = "".join(f'<label class="chk"><input type="checkbox" name="tarea" value="{x}"> {x}</label>' for x in TAREAS)
    zonas = "".join(f"<option>{z}</option>" for z in ZONAS)
    radios = "".join(f'<label class="radio"><input type="radio" name="a" value="{n}"{" checked" if k == 0 else ""}> {nom}</label>'
                     for k, (nom, n, _) in enumerate(CONTACTOS))
    cuerpo = f"""<p class="volver"><a href="../">‹ Volver al inicio</a></p>
<section class="bloque trabajo">
  <div class="bloque-tit"><p class="kicker">Trabajo eventual</p><h1>Trabajá con nosotros</h1>
  <p class="bajada">¿Sabés de <b>transporte de bandas o de equipos</b>, <b>armado y conexión de sonido</b> o cualquier cosa de
  <b>bandas, sonido, equipamiento y eventos</b>? Dejanos tus datos y te contactamos.</p></div>
  <form id="form-trabajo" class="evento" novalidate>
    <div class="dos"><label>Nombre y apellido *<input name="nombre" required autocomplete="name" maxlength="60"></label>
    <label>Edad *<input name="edad" type="number" min="16" max="90" inputmode="numeric" required></label></div>
    <div class="dos"><label>Zona donde vivís *<select name="zona" required><option value="">Elegí una opción</option>{zonas}</select></label>
    <label>Localidad / barrio<input name="localidad" placeholder="Ej: Quilmes" maxlength="60"></label></div>
    <fieldset class="tareas"><legend>¿Qué sabés hacer? * <small>(podés marcar varias)</small></legend><div class="chks">{tareas}</div></fieldset>
    <label>Contanos tu experiencia<textarea name="experiencia" rows="4" maxlength="800" placeholder="Dónde trabajaste, con qué bandas o equipos, hace cuánto…"></textarea></label>
    <fieldset><legend>Mandárselo a</legend>{radios}</fieldset>
    <p class="error" role="alert" hidden></p>
    <button class="btn oro grande" type="submit">{ICONO_WA}Abrir WhatsApp con mis datos</button>
    <p class="ayuda">Se abre WhatsApp con tus datos ya escritos: solo tenés que tocar enviar.</p>
  </form>
</section>"""
    return documento("Trabajá con nosotros · SG Representaciones",
                     "Buscamos gente para trabajos eventuales en eventos: transporte de bandas y equipos, armado y conexión de sonido, iluminación y más.",
                     "trabajo/", "../", cuerpo, "interna")


def pagina_404():
    cuerpo = """<section class="bloque no-existe"><p class="kicker">Error 404</p><h1>Esta página no existe</h1>
  <p class="bajada">Puede que el link esté mal escrito. Mirá todos nuestros artistas desde el inicio.</p>
  <div class="botones"><a class="btn oro" href="/">Ir al inicio</a></div></section>"""
    return documento("Página no encontrada · SG Representaciones", "La página que buscás no existe.", "", "/", cuerpo, "interna", noindex=True)


if __name__ == "__main__":
    (AQUI / "index.html").write_text(portada(), encoding="utf-8")
    for a in ARTISTAS:
        d = AQUI / a["slug"]; d.mkdir(exist_ok=True)
        (d / "index.html").write_text(pagina_artista(a), encoding="utf-8")
    (AQUI / "trabajo").mkdir(exist_ok=True)
    (AQUI / "trabajo" / "index.html").write_text(pagina_trabajo(), encoding="utf-8")
    (AQUI / "404.html").write_text(pagina_404(), encoding="utf-8")
    rutas = [""] + [a["slug"] + "/" for a in ARTISTAS]
    (AQUI / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(f"  <url><loc>{DOMINIO}/{r}</loc></url>\n" for r in rutas) + "</urlset>\n", encoding="utf-8")
    (AQUI / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    print("OK:", ", ".join(["index.html", "trabajo/index.html", "404.html"] + [r + "index.html" for r in rutas[1:]]), "+ sitemap.xml + robots.txt")
