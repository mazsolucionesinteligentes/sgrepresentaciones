"""Arma index.html de SG Representaciones. Editar los datos de ARTISTAS / EQUIPOS y correr: python3 generar.py"""
from pathlib import Path
from urllib.parse import quote

CONTACTOS = [("Alejo", "5491150374720", "11 5037-4720"), ("Sergio", "5491155862649", "11 5586-2649")]
INSTAGRAM = "sg_representaciones_"

ARTISTAS = [
    dict(id="palmeras", nombre="Los Palmeras", logo="logos/palmeras.png", sub="La leyenda de la cumbia santafesina",
         foto="img/palmeras-estudio-1.jpg",
         texto="Más de 50 años haciendo bailar a la Argentina. Fundados en Santa Fe en 1972 por Marcos Camino y Rubén “Cacho” Deicas, "
               "son autores de clásicos como <b>“El Bombón Asesino”</b>, <b>“La Suavecita”</b> y <b>“Soy Sabalero”</b>. "
               "Hoy recorren el país con <b>“La Historia Tour”</b>.",
         integrantes=[("Marcos Camino (h)", "acordeón y dirección musical"), ("Pablo López", "voz"), ("Lucas Delfratte", "voz"),
                      ("Exequiel Enrique, Gustavo Martínez, Darien Jorge Grenon y Silvio Medina", "músicos")],
         videos=["palmeras-1", "palmeras-2", "palmeras-3", "palmeras-publico"],
         galeria=["palmeras-vivo", "palmeras-bandera", "palmeras-estudio-2", "palmeras-micro"]),
    dict(id="xochilt", nombre="Xochilt", logo="logos/xochilt.png", sub="“La Reina Sonidera” — ¡Seguro que sí!",
         foto="img/xochilt-1.jpg",
         texto="<b>Xóchilt Mejía</b>, “La Reina Sonidera”, es una de las voces más queridas de la cumbia sonidera mexicana. "
               "Nacida en Sonora, México, conquistó al público con éxitos como <b>“Al borde del amor”</b>, <b>“Vuelve”</b>, "
               "<b>“Quiero saber de ti”</b> y <b>“El cholito”</b>. Un show para cantar y bailar de principio a fin.",
         integrantes=[("Xóchilt Mejía", "voz, junto a su banda en vivo")],
         videos=["xochilt-1"],
         galeria=["xochilt-2", "xochilt-3", "xochilt-4"]),
    dict(id="tropicana", nombre="Sonora Tropicana", logo="logos/tropicana.png", sub="Con la voz de Benetia · 20 años de gira en Argentina",
         foto="img/tropicana-portada.jpg",
         texto="Orquesta de música tropical nacida en <b>Medellín, Colombia</b>, liderada por la voz inconfundible de <b>Benetia</b>. "
               "Cumbia, merengue y ritmos del Caribe con una poderosa sección de vientos. <b>Celebrando 20 años de gira en Argentina</b>, "
               "hacen bailar a todos en las fiestas más grandes, como <b>La Paranoli</b>.",
         integrantes=[("Benetia", "voz principal")],
         videos=["tropicana-1", "tropicana-2", "tropicana-3"],
         galeria=["tropicana-vivo-1", "tropicana-vivo-2", "tropicana-vivo-3"]),
    dict(id="skandalo", nombre="La Internacional Sonora Skandalo", logo="logos/skandalo.png", sub="Cumbia para bailar toda la noche",
         foto="img/skandalo-vivo-2.jpg",
         texto="Cumbia con mucha energía y un show pensado para que nadie se quede quieto. Habitués de las noches más convocantes "
               "de Buenos Aires, como <b>La Paranoli</b>.",
         integrantes=[],
         videos=["skandalo-1", "skandalo-2"],
         galeria=["skandalo-vivo-1", "skandalo-vivo-3"]),
]

# (icono, título, items, fotos [(archivo en equipos/, epígrafe)]) — al tocar la caja se abren las fotos
EQUIPOS = [
    ("🔊", "Sistema de sonido principal", ["Line array dBTechnologies DVA T12 (hasta 10 módulos)",
                                          "4 subwoofers dBTechnologies DVA S30N (doble 18\")",
                                          "Refuerzos line array STS Suono 8 para otros sectores"],
     [("t12.jpg", "Line array dBTechnologies DVA T12"), ("s30n.jpg", "Subwoofer dBTechnologies DVA S30N (doble 18\")")]),
    ("🎧", "Monitoreo", ["8 monitores dBTechnologies DVX"],
     [("dvx.jpg", "Monitor de escenario dBTechnologies DVX")]),
    ("🎛️", "Consola", ["Consola digital Allen & Heath SQ-6 (24 canales, expandible a 48)"],
     [("sq6.jpg", "Consola digital Allen & Heath SQ-6"), ("sq6-detalle.jpg", "Allen & Heath SQ-6: pantalla táctil")]),
    ("🎤", "Micrófonos", ["Inalámbricos Shure Beta 58 QLXD4 y Sennheiser G4 EW100",
                          "Shure Beta 58, SM58, Beta 57, PG56 y condenser Shure 81",
                          "Sennheiser 904 para batería · pies y cableado Neutrik"],
     [("beta58.jpg", "Shure Beta 58 (también inalámbrico QLXD4)"), ("sm58.jpg", "Shure SM58"), ("beta57.jpg", "Shure Beta 57"),
      ("sm81.jpg", "Condenser Shure SM81"), ("e904.jpg", "Sennheiser e904 para batería")]),
    ("📺", "Pantalla LED", ["Pantalla LED de 5 x 3 metros con estructura",
                            "Armado, operación técnica y desarmado incluidos"],
     []),  # sin fotos: se arregla con Alejo al pedir
    ("💿", "DJ", ["Controlador Pioneer XDJ-RX",
                  "DJ profesional y musicalización para todo el evento"],
     [("xdjrx.jpg", "Controlador Pioneer DJ XDJ-RX")]),
]


def wa(num, texto=""):
    return f"https://wa.me/{num}" + (f"?text={quote(texto)}" if texto else "")


def botones_wa(texto):
    return "".join(f'<a class="btn wa" href="{wa(n, texto)}" target="_blank" rel="noopener">WhatsApp {nom}</a>'
                   for nom, n, _ in CONTACTOS)


# Dominio definitivo. Con DOMINIO_ACTIVO=False no se pone canonical (la web todavía vive en mazsoluciones.com.ar/sgrepresentaciones/)
DOMINIO = "https://sgrepresentaciones.ar"
DOMINIO_ACTIVO = False
SLUG = {"palmeras": "los-palmeras", "xochilt": "xochilt", "tropicana": "sonora-tropicana", "skandalo": "sonora-skandalo"}
GENEROS = "la movida tropical, la cumbia y el cuarteto"


def artista(a, p="", h="h3"):
    """Tarjeta de un artista. p = prefijo de rutas ("" en la portada, "../" en la página del artista)."""
    logo = f'<img src="{p}{a["logo"]}" alt="Logo de {a["nombre"]}" class="logo-art">' if a["logo"] else ""
    integ = ""
    if a["integrantes"]:
        integ = "<h4>Integrantes</h4><ul class=\"integrantes\">" + "".join(
            f"<li><b>{n}</b> — {r}</li>" for n, r in a["integrantes"]) + "</ul>"
    vids = ""
    if a["videos"]:
        vids = "<h4>Videos</h4><div class=\"videos\">" + "".join(
            f'<video controls preload="none" playsinline poster="{p}video/{v}.jpg"><source src="{p}video/{v}.mp4" type="video/mp4"></video>'
            for v in a["videos"]) + "</div>"
    gal = ""
    if a["galeria"]:
        gal = "<h4>Fotos</h4><div class=\"galeria\">" + "".join(
            f'<img src="{p}img/{g}.jpg" alt="{a["nombre"]} en vivo" loading="lazy">' for g in a["galeria"]) + "</div>"
    ver = "" if p else f'<a class="verpag" href="{SLUG[a["id"]]}/">Ver la página de {a["nombre"]} ›</a>'
    return f"""
  <article class="artista" id="{a['id']}">
    <div class="cab">{logo}<{h}>{'Contratar a ' if h == 'h1' else ''}{a['nombre']}</{h}><p class="sub">{a['sub']}</p></div>
    <div class="foto"><img src="{p}{a['foto']}" alt="{a['nombre']}" loading="lazy"></div>
    <div class="cuerpo">
      <p>{a['texto']}</p>
      {integ}{vids}{gal}
      <div class="contratar"><p>Contratá a {a['nombre']}</p>{botones_wa(f"Hola, quiero contratar a {a['nombre']}")}</div>
      {ver}
    </div>
  </article>"""


def cualquiera():
    """Aviso de arriba de todo: conseguimos casi cualquier artista (sin nombrar a nadie)."""
    return f"""
  <section class="todos" aria-label="Contratá cualquier artista">
    <p class="kicker">¿Buscás otro artista?</p>
    <h2>Te conseguimos casi cualquier artista de {GENEROS}</h2>
    <p>Además de nuestra cartelera, tenemos <b>contacto directo con los grupos más convocantes del país</b>. Decinos a quién querés para tu fiesta, boliche, club o evento, y nosotros nos encargamos de todo.</p>
    <div class="botones">{botones_wa("Hola, quiero contratar a este artista: ")}</div>
  </section>"""


TAREAS = ["Transporte de bandas (chofer)", "Carga y transporte de equipos", "Armado y conexión de sonido",
          "Operación de consola / sonidista", "Iluminación", "Pantallas LED", "DJ", "Escenarios y estructuras",
          "Producción y organización de eventos", "Seguridad / logística en eventos"]
ZONAS = ["CABA", "Zona norte", "Zona sur", "Zona oeste", "Otra provincia"]


def trabajo():
    """Formulario 'Trabajá con nosotros': no guarda nada, arma un mensaje y lo abre en WhatsApp."""
    tareas = "".join(f'<label class="chk"><input type="checkbox" name="tarea" value="{x}"> {x}</label>' for x in TAREAS)
    zonas = "".join(f'<option>{z}</option>' for z in ZONAS)
    envios = "".join(f'<button type="submit" class="btn wa" data-num="{n}">Enviar a {nom} por WhatsApp</button>'
                     for nom, n, _ in CONTACTOS)
    return f"""
  <section class="bloque trabajo" id="trabajo">
    <h2 class="titulo">Trabajá con nosotros</h2>
    <p class="lead">¿Buscás trabajo eventual? Si sabés de <b>transporte de bandas o de equipos</b>, <b>armado y conexión de sonido</b>
      o cualquier cosa relacionada con <b>bandas, sonido, equipamiento y eventos</b>, dejanos tus datos y te contactamos.</p>
    <form id="form-trabajo" class="form" novalidate>
      <div class="campos">
        <label>Nombre y apellido<input name="nombre" required autocomplete="name"></label>
        <label>Edad<input name="edad" type="number" min="16" max="90" inputmode="numeric" required></label>
        <label>Zona donde vivís<select name="zona" required><option value="">Elegí una opción</option>{zonas}</select></label>
        <label>Localidad / barrio<input name="localidad" placeholder="Ej: Quilmes"></label>
      </div>
      <fieldset><legend>¿Qué sabés hacer? <small>(podés marcar varias)</small></legend><div class="chks">{tareas}</div></fieldset>
      <label>Contanos tu experiencia<textarea name="experiencia" rows="4" placeholder="Dónde trabajaste, con qué bandas o equipos, hace cuánto…"></textarea></label>
      <p class="aviso-form" role="alert" hidden></p>
      <div class="botones">{envios}</div>
      <p class="nota">Al tocar el botón se abre WhatsApp con tus datos ya escritos: solo tenés que tocar enviar.</p>
    </form>
  </section>"""


def tarjetas_contacto():
    return "".join(f'<div class="tarjeta"><h3>{nom}</h3><p class="numero">{vis}</p>'
                   f'<a class="btn wa" href="{wa(n)}" target="_blank" rel="noopener">WhatsApp</a></div>'
                   for nom, n, vis in CONTACTOS)


def contacto():
    return f"""
  <section class="bloque contacto" id="contacto">
    <h2 class="titulo">Contacto</h2>
    <div class="tarjetas">{tarjetas_contacto()}</div>
    <a class="insta" href="https://www.instagram.com/{INSTAGRAM}/" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>
      Seguinos en Instagram: <b>@{INSTAGRAM}</b></a>
  </section>"""


def atajos(p=""):
    return "".join(f'<a href="{p}{SLUG[a["id"]]}/"><img src="{p}{a["logo"]}" alt=""><span>{a["nombre"]}</span></a>' for a in ARTISTAS)


def esquema(ruta, extra=None):
    import json
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "SG Representaciones",
           "url": DOMINIO + "/", "logo": DOMINIO + "/logos/sg.png",
           "description": f"Representación y contratación de artistas de {GENEROS}. Alquiler de sonido, pantallas LED y DJ.",
           "areaServed": "Argentina", "sameAs": [f"https://www.instagram.com/{INSTAGRAM}/"],
           "contactPoint": [{"@type": "ContactPoint", "telephone": "+" + n, "contactType": "sales", "name": nom,
                             "availableLanguage": "es"} for nom, n, _ in CONTACTOS]}
    datos = [org] + ([extra] if extra else [])
    return "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in datos)


def documento(titulo, desc, ruta, p, cuerpo, script="", extra_ld=None):
    canon = f'<link rel="canonical" href="{DOMINIO}/{ruta}">' if DOMINIO_ACTIVO else ""
    barra = "".join(f'<a href="{wa(n)}" target="_blank" rel="noopener">WhatsApp {nom}</a>' for nom, n, _ in CONTACTOS)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
{canon}
<meta property="og:type" content="website">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMINIO}/logos/sg.png">
<meta property="og:locale" content="es_AR">
<link rel="icon" href="{p}logos/favicon.png">
<link rel="stylesheet" href="{p}estilo.css">
{esquema(ruta, extra_ld)}
</head>
<body>
<header class="top">
  <a href="{p or './'}" class="marca"><img src="{p}logos/sg.png" alt="SG Representaciones"><span>SG<br><small>Representaciones</small></span></a>
  <nav><a href="{p}#artistas">Artistas</a><a href="{p}#sonido">Sonido</a><a href="{p}#nosotros">Nosotros</a><a href="{p}#contacto">Contacto</a></nav>
</header>
<main>
{cuerpo}
</main>
<footer><img src="{p}logos/sg.png" alt=""><p>SG Representaciones · Contratación de artistas de {GENEROS} · Buenos Aires, Argentina</p>
<p class="pie-link"><a href="{p}trabajo/">Trabajá con nosotros</a></p></footer>
<div class="barra">{barra}</div>
{script}
</body>
</html>
"""


def portada():
    equipos = "".join(
        (f'<div class="equipo"><span class="ico">{i}</span><h3>{t}</h3><ul>' + "".join(f"<li>{x}</li>" for x in xs) + "</ul></div>")
        if not fs else
        f'<button type="button" class="equipo" data-abrir="eq{k}"><span class="ico">{i}</span><h3>{t}</h3><ul>'
        + "".join(f"<li>{x}</li>" for x in xs) + '</ul><span class="ver">📷 Tocá para ver las fotos</span></button>'
        f'<dialog id="eq{k}" class="eqdlg"><div class="dlg-cab"><h3>{i} {t}</h3>'
        '<button type="button" class="cerrar" data-cerrar>✕ Cerrar</button></div><div class="eqfotos">'
        + "".join(f'<figure><img src="equipos/{f}" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for f, c in fs)
        + '</div><ul class="eqlista">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul></dialog>"
        for k, (i, t, xs, fs) in enumerate(EQUIPOS))
    nombres = ", ".join(a["nombre"] for a in ARTISTAS)
    cuerpo = f"""
  <section class="hero" id="inicio">
    <div class="hero-txt">
      <p class="kicker">Más de 20 años en el rubro artístico</p>
      <h1>Contratá a los mejores artistas para tu evento</h1>
      <p class="lead">Representamos grupos de cumbia, tropical y cuarteto de Argentina, México e internacionales. Shows en todo Buenos Aires y en el resto del país.</p>
      <div class="botones">{botones_wa("Hola, quiero consultar por un show")}</div>
    </div>
    <img class="hero-logo" src="logos/sg.png" alt="">
  </section>
  <section class="atajos" aria-label="Nuestros artistas">{atajos()}</section>
  {cualquiera()}
  <h2 class="titulo" id="artistas">Nuestros artistas</h2>
  {''.join(artista(a) for a in ARTISTAS)}

  <section class="bloque" id="sonido">
    <h2 class="titulo">Alquiler de sonido, pantallas y DJ</h2>
    <p class="lead">Equipamos boliches, fiestas, salones, escenarios y eventos de todo tamaño, con equipos profesionales de primeras marcas.</p>
    <div class="equipos">{equipos}</div>
    <div class="contratar"><p>Pedí tu presupuesto</p>{botones_wa("Hola, quiero un presupuesto de sonido / pantalla / DJ")}</div>
  </section>

  <section class="bloque nosotros" id="nosotros">
    <h2 class="titulo">Quiénes somos</h2>
    <div class="dos">
      <div>
        <p>Somos una empresa seria con <b>más de 20 años</b> en el rubro artístico. Trabajamos con muchos grupos, no solamente los de este catálogo: acá están los más importantes.</p>
        <p>Representamos artistas de <b>Argentina, México y de todo el ámbito internacional</b>.</p>
        <p><b>¿Dónde trabajamos?</b> En todo Buenos Aires: zona norte, zona sur y zona oeste. Y también viajamos a otras provincias.</p>
      </div>
      <img src="img/oficina.jpg" alt="Oficina de SG Representaciones" loading="lazy">
    </div>
  </section>
{contacto()}"""
    script = """<script>
document.querySelectorAll("[data-abrir]").forEach(b => b.onclick = () => document.getElementById(b.dataset.abrir).showModal());
document.querySelectorAll("dialog").forEach(d => {
  d.querySelector("[data-cerrar]").onclick = () => d.close();
  d.onclick = e => { if (e.target === d) d.close(); };
});
</script>"""
    return documento(
        "SG Representaciones · Contratación de artistas de cumbia, tropical y cuarteto",
        f"Contratá artistas de {GENEROS} para tu evento: {nombres} y muchos más. Más de 20 años en el rubro. Alquiler de sonido, pantallas LED y DJ en Buenos Aires.",
        "", "", cuerpo, script)


def pagina_artista(a):
    n = a["nombre"]
    otros = "".join(f'<a href="../{SLUG[o["id"]]}/"><img src="../{o["logo"]}" alt=""><span>{o["nombre"]}</span></a>'
                    for o in ARTISTAS if o is not a)
    cuerpo = f"""
  <p class="volver"><a href="../#artistas">‹ Ver todos los artistas</a></p>
  {artista(a, "../", "h1")}
  {cualquiera()}
  <h2 class="titulo">Otros artistas que representamos</h2>
  <section class="atajos tres" aria-label="Otros artistas">{otros}</section>
{contacto()}"""
    ld = {"@context": "https://schema.org", "@type": "MusicGroup", "name": n, "genre": ["Cumbia", "Tropical"],
          "url": f"{DOMINIO}/{SLUG[a['id']]}/", "image": f"{DOMINIO}/{a['foto']}"}
    return documento(
        f"Contratar a {n} para tu evento · SG Representaciones",
        f"Contratá a {n} para fiestas, boliches, clubes y eventos en Buenos Aires y todo el país. Videos, fotos e info del show. Escribinos por WhatsApp a SG Representaciones.",
        f"{SLUG[a['id']]}/", "../", cuerpo, extra_ld=ld)


FORM_JS = """<script>
const f = document.getElementById("form-trabajo");
let num = "";
f.querySelectorAll("[data-num]").forEach(b => b.onclick = () => num = b.dataset.num);
f.onsubmit = e => {
  e.preventDefault();
  const v = n => (f.elements[n].value || "").trim();
  const tareas = [...f.querySelectorAll("[name=tarea]:checked")].map(x => x.value);
  const falta = [];
  if (!v("nombre")) falta.push("tu nombre");
  if (!v("edad")) falta.push("tu edad");
  if (!v("zona")) falta.push("tu zona");
  if (!tareas.length) falta.push("qué sabés hacer");
  const aviso = f.querySelector(".aviso-form");
  if (falta.length) { aviso.textContent = "Falta completar: " + falta.join(", ") + "."; aviso.hidden = false; aviso.scrollIntoView({block: "center"}); return; }
  aviso.hidden = true;
  const txt = ["Hola, vi la web de SG Representaciones y quiero trabajar con ustedes.", "",
    "Nombre: " + v("nombre"), "Edad: " + v("edad"), "Zona: " + v("zona") + (v("localidad") ? " (" + v("localidad") + ")" : ""),
    "Sé hacer: " + tareas.join(", ")]
    .concat(v("experiencia") ? ["Experiencia: " + v("experiencia")] : []).join("\\n");
  window.open("https://wa.me/" + num + "?text=" + encodeURIComponent(txt), "_blank");
};
</script>"""


def pagina_trabajo():
    cuerpo = f"""
  <p class="volver"><a href="../">‹ Volver al inicio</a></p>
{trabajo()}"""
    return documento("Trabajá con nosotros · SG Representaciones",
                     "Buscamos gente para trabajos eventuales en eventos: transporte de bandas y equipos, armado y conexión de sonido, iluminación y más.",
                     "trabajo/", "../", cuerpo, FORM_JS)


aqui = Path(__file__).parent
(aqui / "index.html").write_text(portada(), encoding="utf-8")
for a in ARTISTAS:
    d = aqui / SLUG[a["id"]]; d.mkdir(exist_ok=True)
    (d / "index.html").write_text(pagina_artista(a), encoding="utf-8")
(aqui / "trabajo").mkdir(exist_ok=True)
(aqui / "trabajo" / "index.html").write_text(pagina_trabajo(), encoding="utf-8")
rutas = [""] + [SLUG[a["id"]] + "/" for a in ARTISTAS]
(aqui / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{DOMINIO}/{r}</loc></url>\n" for r in rutas) + "</urlset>\n", encoding="utf-8")
(aqui / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
print("OK:", ", ".join(["index.html", "trabajo/index.html"] + [r + "index.html" for r in rutas[1:]]), "+ sitemap.xml + robots.txt")
