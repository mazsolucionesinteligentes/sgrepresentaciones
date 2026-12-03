// SG Representaciones · comportamiento del sitio (sin inline, compatible con CSP script-src 'self').
(() => {
  const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // encuadre de fotos sin estilos inline: data-pos → object-position
  $$("img[data-pos]").forEach(i => i.style.setProperty("object-position", i.dataset.pos));

  // aparecer: un poco antes de que el bloque entre en pantalla
  const obs = "IntersectionObserver" in window && new IntersectionObserver(es => es.forEach(x => {
    if (x.isIntersecting) { x.target.classList.add("visto"); obs.unobserve(x.target) }
  }), { rootMargin: "0px 0px 12% 0px" });
  $$("[data-aparecer]").forEach((el, k) => {
    el.style.setProperty("transition-delay", `${(k % 3) * 60}ms`);
    if (quieto || !obs) el.classList.add("visto"); else obs.observe(el);
  });

  // escenario: --q de 0 a 1 en las primeras ~2/3 del recorrido; barra de celu al bajar
  const hero = $(".escena");
  const tick = () => {
    document.body.classList.toggle("bajo", scrollY > innerHeight * .6);
    if (!hero) return;
    const total = hero.offsetHeight - innerHeight;
    const q = quieto ? 1 : Math.min(1, Math.max(0, scrollY / (total * .8)));
    hero.style.setProperty("--q", q.toFixed(3));
    hero.classList.toggle("empezado", q > .04);
  };
  addEventListener("scroll", () => requestAnimationFrame(tick), { passive: true });
  addEventListener("resize", tick);
  tick();

  // filtros por género
  const filtros = $$("[data-filtro]");
  filtros.forEach(b => b.addEventListener("click", () => {
    const f = b.dataset.filtro;
    filtros.forEach(x => x.setAttribute("aria-pressed", String(x === b)));
    $$(".cartelera .artista").forEach(t => t.classList.toggle("oculta", f !== "todos" && !(t.dataset.generos || "").split(" ").includes(f)));
  }));

  // equipos: abrir/cerrar fotos
  $$("[data-abrir]").forEach(b => b.addEventListener("click", () => document.getElementById(b.dataset.abrir).showModal()));
  $$("dialog").forEach(d => {
    $("[data-cerrar]", d).addEventListener("click", () => d.close());
    d.addEventListener("click", e => { if (e.target === d) d.close() });
  });

  // ------- formulario de consulta → WhatsApp (no guarda nada)
  const form = $("#evento");
  if (form && form.tagName === "FORM") {
    const campo = n => form.elements[n];
    const elegirArtista = (valor, slug) => {
      const sel = campo("artista");
      const op = [...sel.options].find(o => (slug && o.dataset.slug === slug) || o.value === valor);
      if (op) { sel.value = op.value; campo("que").value = "Un artista" }
    };
    $$("[data-artista]").forEach(a => a.addEventListener("click", () => elegirArtista(a.dataset.artista)));
    $$("[data-que]").forEach(a => a.addEventListener("click", () => { campo("que").value = a.dataset.que }));
    const pedido = new URLSearchParams(location.search).get("artista");  // desde las páginas de artista
    if (pedido) elegirArtista(null, pedido);
    campo("fecha").min = new Date().toISOString().slice(0, 10);

    form.addEventListener("submit", ev => {
      ev.preventDefault();
      let ok = true;
      ["nombre", "que", "tipo", "lugar"].forEach(n => {
        const vacio = !campo(n).value.trim();
        campo(n).setAttribute("aria-invalid", String(vacio));
        if (vacio) ok = false;
      });
      $(".error", form).hidden = ok;
      if (!ok) { $('[aria-invalid="true"]', form).focus(); return }
      const v = n => campo(n).value.trim();
      const fecha = v("fecha") ? new Date(v("fecha") + "T12:00").toLocaleDateString("es-AR", { weekday: "long", day: "numeric", month: "long" }) : "a definir";
      const txt = [
        `Hola, soy ${v("nombre")}. Vi la web de SG Representaciones.`,
        `Necesito: ${v("que")}`,
        v("que") !== "Sonido, pantalla o DJ" ? `Artista: ${v("artista")}` : "",
        `Fecha: ${fecha}`,
        `Evento: ${v("tipo")} en ${v("lugar")}`,
        v("personas") ? `Invitados: ${v("personas")} aprox.` : "",
        v("mas") ? `\n${v("mas")}` : "",
      ].filter(Boolean).join("\n");
      window.open(`https://wa.me/${$('input[name="a"]:checked', form).value}?text=${encodeURIComponent(txt)}`, "_blank", "noopener");
    });
  }

  // ------- formulario "Trabajá con nosotros" → WhatsApp (no guarda nada)
  const ft = $("#form-trabajo");
  if (ft) ft.addEventListener("submit", ev => {
    ev.preventDefault();
    const v = n => (ft.elements[n].value || "").trim();
    const tareas = $$("[name=tarea]:checked", ft).map(x => x.value);
    const falta = [];
    if (!v("nombre")) falta.push("tu nombre");
    if (!v("edad")) falta.push("tu edad");
    if (!v("zona")) falta.push("tu zona");
    if (!tareas.length) falta.push("qué sabés hacer");
    const aviso = $(".error", ft);
    if (falta.length) { aviso.textContent = "Falta completar: " + falta.join(", ") + "."; aviso.hidden = false; aviso.scrollIntoView({ block: "center" }); return }
    aviso.hidden = true;
    const txt = ["Hola, vi la web de SG Representaciones y quiero trabajar con ustedes.", "",
      "Nombre: " + v("nombre"), "Edad: " + v("edad"), "Zona: " + v("zona") + (v("localidad") ? " (" + v("localidad") + ")" : ""),
      "Sé hacer: " + tareas.join(", ")].concat(v("experiencia") ? ["Experiencia: " + v("experiencia")] : []).join("\n");
    window.open(`https://wa.me/${$('input[name="a"]:checked', ft).value}?text=${encodeURIComponent(txt)}`, "_blank", "noopener");
  });
})();
