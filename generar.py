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


def artista(a):
    logo = f'<img src="{a["logo"]}" alt="{a["nombre"]}" class="logo-art">' if a["logo"] else ""
    integ = ""
    if a["integrantes"]:
        integ = "<h4>Integrantes</h4><ul class=\"integrantes\">" + "".join(
            f"<li><b>{n}</b> — {r}</li>" for n, r in a["integrantes"]) + "</ul>"
    vids = ""
    if a["videos"]:
        vids = "<h4>Videos</h4><div class=\"videos\">" + "".join(
            f'<video controls preload="none" playsinline poster="video/{v}.jpg"><source src="video/{v}.mp4" type="video/mp4"></video>'
            for v in a["videos"]) + "</div>"
    gal = ""
    if a["galeria"]:
        gal = "<h4>Fotos</h4><div class=\"galeria\">" + "".join(
            f'<img src="img/{g}.jpg" alt="{a["nombre"]}" loading="lazy">' for g in a["galeria"]) + "</div>"
    return f"""
  <article class="artista" id="{a['id']}">
    <div class="cab">{logo}<h3>{a['nombre']}</h3><p class="sub">{a['sub']}</p></div>
    <div class="foto"><img src="{a['foto']}" alt="{a['nombre']}" loading="lazy"></div>
    <div class="cuerpo">
      <p>{a['texto']}</p>
      {integ}{vids}{gal}
      <div class="contratar"><p>Contratá a {a['nombre']}</p>{botones_wa(f"Hola, quiero contratar a {a['nombre']}")}</div>
    </div>
  </article>"""


def pagina():
    atajos = "".join(f'<a href="#{a["id"]}"><img src="{a["logo"]}" alt=""><span>{a["nombre"]}</span></a>' for a in ARTISTAS)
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
    tarjetas = "".join(f'<div class="tarjeta"><h3>{nom}</h3><p class="numero">{vis}</p>'
                       f'<a class="btn wa" href="{wa(n)}" target="_blank" rel="noopener">WhatsApp</a></div>'
                       for nom, n, vis in CONTACTOS)
    barra = "".join(f'<a href="{wa(n)}" target="_blank" rel="noopener">WhatsApp {nom}</a>' for nom, n, _ in CONTACTOS)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SG Representaciones · Contratación de artistas y alquiler de sonido</title>
<meta name="description" content="SG Representaciones: más de 20 años en el rubro artístico. Contratación de {', '.join(a['nombre'] for a in ARTISTAS)}. Alquiler de sonido, pantallas LED y DJ.">
<meta property="og:title" content="SG Representaciones">
<meta property="og:description" content="Contratación de artistas y alquiler de sonido. WhatsApp: {' / '.join(v for _, _, v in CONTACTOS)}">
<meta property="og:image" content="logos/sg.png">
<link rel="icon" href="logos/favicon.png">
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<header class="top">
  <a href="#inicio" class="marca"><img src="logos/sg.png" alt="SG Representaciones"><span>SG<br><small>Representaciones</small></span></a>
  <nav><a href="#artistas">Artistas</a><a href="#sonido">Sonido</a><a href="#nosotros">Nosotros</a><a href="#contacto">Contacto</a></nav>
</header>
<main>
  <section class="hero" id="inicio">
    <div class="hero-txt">
      <p class="kicker">Más de 20 años en el rubro artístico</p>
      <h1>Contratá a los mejores artistas para tu evento</h1>
      <p class="lead">Representamos grupos de Argentina, México e internacionales. Shows en todo Buenos Aires y en el resto del país.</p>
      <div class="botones">{botones_wa("Hola, quiero consultar por un show")}</div>
    </div>
    <img class="hero-logo" src="logos/sg.png" alt="">
  </section>
  <section class="atajos" aria-label="Nuestros artistas">{atajos}</section>
  <h2 class="titulo" id="artistas">Nuestros artistas</h2>
  {''.join(artista(a) for a in ARTISTAS)}
  <p class="mas">¿Buscás otro grupo? Representamos muchos artistas más. <a href="#contacto">Consultanos</a>.</p>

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
      <img src="img/oficina.jpg" alt="Nuestra oficina" loading="lazy">
    </div>
  </section>

  <section class="bloque contacto" id="contacto">
    <h2 class="titulo">Contacto</h2>
    <div class="tarjetas">{tarjetas}</div>
    <a class="insta" href="https://www.instagram.com/{INSTAGRAM}/" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>
      Seguinos en Instagram: <b>@{INSTAGRAM}</b></a>
  </section>
</main>
<footer><img src="logos/sg.png" alt=""><p>SG Representaciones · Buenos Aires, Argentina</p></footer>
<div class="barra">{barra}</div>
<script>
document.querySelectorAll("[data-abrir]").forEach(b => b.onclick = () => document.getElementById(b.dataset.abrir).showModal());
document.querySelectorAll("dialog").forEach(d => {{
  d.querySelector("[data-cerrar]").onclick = () => d.close();
  d.onclick = e => {{ if (e.target === d) d.close(); }};
}});
</script>
</body>
</html>
"""


Path(__file__).with_name("index.html").write_text(pagina(), encoding="utf-8")
print("index.html OK")
