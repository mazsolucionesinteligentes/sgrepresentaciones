// Panel SG: login con un usuario, ABM de artistas en Supabase, subida de fotos/videos y botón Publicar.
import { dosPasos, vigilarInactividad } from "./seguridad.js";
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const DOMINIO_USUARIO = "sgrepresentaciones.ar"; // "sg" → sg@sgrepresentaciones.ar
const MAX_VIDEO = 50 * 1024 * 1024;
const RESERVADOS = ["vendor", "admin", "trabajo", "img", "video", "logos", "equipos", "data", "herramientas", "supabase"];

let sb, artistas = [], actual = null;

const ver = (id) => { $$(".vista").forEach(v => v.hidden = v.id !== id); scrollTo(0, 0); };
const ocupado = (txt) => { $("#ocupado-txt").textContent = txt || ""; $("#ocupado").hidden = !txt; };
const estado = (el, txt, tipo) => { el.textContent = txt; el.className = "estado " + (tipo || ""); el.hidden = !txt; };
// rutas del repo ("img/x.jpg") se ven desde /admin con "../"
const url = (u) => !u ? "" : /^https?:/.test(u) ? u : "../" + u;
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function slugDe(nombre) {
  let s = nombre.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "artista";
  if (RESERVADOS.includes(s)) s += "-artista";
  let final = s, n = 2;
  while (artistas.some(a => a.slug === final && a.id !== actual?.id)) final = `${s}-${n++}`;
  return final;
}

// ---------- arranque ----------
async function iniciar() {
  let cfg;
  try { cfg = await (await fetch("../supabase.json", { cache: "no-store" })).json(); } catch { return ver("v-sinconfig"); }
  if (!cfg?.url || !cfg?.anon) return ver("v-sinconfig");
  const { createClient } = await import("../vendor/supabase.mjs");
  sb = createClient(cfg.url, cfg.anon);
  const { data: { session } } = await sb.auth.getSession();
  session ? entrar() : ver("v-login");
}

// Solo se entra con el código de 6 números del celular (la base rechaza cambios sin él).
async function entrar() {
  if (!(await dosPasos(sb))) return ver("v-login");
  vigilarInactividad(sb, 30, () => ver("v-login"));
  cargarLista();
}

$("#f-login").onsubmit = async (e) => {
  e.preventDefault();
  const f = e.target, err = $(".error", f);
  const usuario = f.usuario.value.trim().toLowerCase();
  const email = usuario.includes("@") ? usuario : `${usuario}@${DOMINIO_USUARIO}`;
  $("button", f).disabled = true;
  const { error } = await sb.auth.signInWithPassword({ email, password: f.clave.value });
  $("button", f).disabled = false;
  if (error) { err.textContent = "Usuario o contraseña incorrectos."; err.hidden = false; return; }
  err.hidden = true; f.clave.value = "";
  entrar();
};

$("#b-salir").onclick = async () => { await sb.auth.signOut(); ver("v-login"); };

// ---------- lista ----------
async function cargarLista() {
  ocupado("Cargando…");
  const { data, error } = await sb.from("artistas").select("*").order("orden").order("nombre");
  ocupado();
  if (error) { if (error.code === "PGRST301" || /JWT/i.test(error.message)) return ver("v-login"); return alert("Error: " + error.message); }
  artistas = data;
  const ul = $("#lista");
  ul.innerHTML = artistas.map((a, i) => `
    <li>
      <div class="flechas">
        <button data-mover="${i}" data-dir="-1" ${i === 0 ? "disabled" : ""} aria-label="Subir">▲</button>
        <button data-mover="${i}" data-dir="1" ${i === artistas.length - 1 ? "disabled" : ""} aria-label="Bajar">▼</button>
      </div>
      ${a.logo ? `<img class="logo" src="${esc(url(a.logo))}" alt="">` : `<span class="logo"></span>`}
      <span class="nom">${esc(a.nombre)}${a.visible ? "" : '<span class="oculto">Oculto (no se muestra en la web)</span>'}</span>
      <button class="btn gris" data-editar="${esc(a.id)}">Editar</button>
    </li>`).join("") || "<li>No hay artistas todavía.</li>";
  $$("[data-editar]").forEach(b => b.onclick = () => abrir(artistas.find(a => a.id === b.dataset.editar)));
  $$("[data-mover]").forEach(b => b.onclick = () => mover(+b.dataset.mover, +b.dataset.dir));
  ver("v-lista");
}

async function mover(i, dir) {
  const j = i + dir, lista = [...artistas];
  [lista[i], lista[j]] = [lista[j], lista[i]];
  ocupado("Guardando orden…");
  // renumera todo de 10 en 10 para que el orden quede prolijo
  const cambios = lista.map((a, k) => ({ id: a.id, orden: (k + 1) * 10 })).filter((c, k) => lista[k].orden !== c.orden);
  for (const c of cambios) {
    const { error } = await sb.from("artistas").update({ orden: c.orden }).eq("id", c.id);
    if (error) { ocupado(); return alert("No se pudo mover: " + error.message); }
  }
  ocupado(); cargarLista();
}

$("#b-nuevo").onclick = () => abrir(null);
$("#b-volver").onclick = () => cargarLista();

// ---------- editor ----------
function abrir(a) {
  actual = a ? structuredClone(a) : { id: null, nombre: "", sub: "", texto: "", logo: "", foto: "", integrantes: [], videos: [], galeria: [], visible: true, orden: (artistas.length + 1) * 10 };
  const f = $("#f-artista");
  f.nombre.value = actual.nombre; f.sub.value = actual.sub; f.texto.value = actual.texto; f.visible.checked = actual.visible;
  $("#ed-titulo").textContent = a ? a.nombre : "Nuevo artista";
  $("#b-borrar").hidden = !a;
  estado($("#ed-estado"), "");
  pintarImg("logo"); pintarImg("foto"); pintarIntegrantes(); pintarGaleria(); pintarVideos();
  ver("v-editor");
}

function pintarImg(campo) {
  const u = actual[campo];
  $("#prev-" + campo).innerHTML = u ? `<img src="${esc(url(u))}" alt="">` : "Sin imagen";
}
$$("[data-quitar-img]").forEach(b => b.onclick = () => { actual[b.dataset.quitarImg] = ""; pintarImg(b.dataset.quitarImg); });

function leerIntegrantes() {
  actual.integrantes = $$(".fila-int").map(f => ({ nombre: $("[name=int-nombre]", f).value.trim(), rol: $("[name=rol]", f).value.trim() }));
}
function pintarIntegrantes() {
  $("#integrantes").innerHTML = actual.integrantes.map((p, i) => `
    <div class="fila-int">
      <input name="int-nombre" placeholder="Nombre" value="${esc(p.nombre)}">
      <input name="rol" placeholder="Qué hace (voz, acordeón…)" value="${esc(p.rol)}">
      <button type="button" class="link rojo" data-quitar-int="${i}">Quitar</button>
    </div>`).join("");
  $$("[data-quitar-int]").forEach(b => b.onclick = () => { leerIntegrantes(); actual.integrantes.splice(+b.dataset.quitarInt, 1); pintarIntegrantes(); });
}
$("#b-integrante").onclick = () => { leerIntegrantes(); actual.integrantes.push({ nombre: "", rol: "" }); pintarIntegrantes(); $$("[name=int-nombre]").at(-1).focus(); };

function pintarGaleria() {
  $("#galeria").innerHTML = actual.galeria.map((g, i) => `
    <div class="mini"><img src="${esc(url(g))}" alt=""><button type="button" class="x" data-quitar-gal="${i}" aria-label="Quitar">✕</button></div>`).join("")
    || '<p class="ayuda">Todavía no hay fotos.</p>';
  $$("[data-quitar-gal]").forEach(b => b.onclick = () => { actual.galeria.splice(+b.dataset.quitarGal, 1); pintarGaleria(); });
}

function pintarVideos() {
  $("#videos").innerHTML = actual.videos.map((v, i) => `
    <div class="vid">
      ${v.poster ? `<img src="${esc(url(v.poster))}" alt="">` : `<img alt="">`}
      <span>${v.tipo === "archivo" ? "🎬 Video subido" : v.tipo === "youtube" ? "▶️ YouTube" : "📷 Instagram"}<br><small>${esc(v.url)}</small></span>
      <button type="button" class="link rojo" data-quitar-vid="${i}">Quitar</button>
    </div>`).join("") || '<p class="ayuda">Todavía no hay videos.</p>';
  $$("[data-quitar-vid]").forEach(b => b.onclick = () => { actual.videos.splice(+b.dataset.quitarVid, 1); pintarVideos(); });
}

$("#b-link").onclick = () => {
  const u = $("#in-link").value.trim();
  let tipo = null;
  if (/(youtube\.com\/(watch\?v=|shorts\/|live\/|embed\/)|youtu\.be\/)/.test(u)) tipo = "youtube";
  else if (/instagram\.com\/(?:[\w.]+\/)?(reel|reels|p|tv)\//.test(u)) tipo = "instagram";
  if (!tipo) return alert("Ese link no parece de un video de YouTube o de Instagram. Copiá el link del video y pegalo de nuevo.");
  actual.videos.push({ tipo, url: u, poster: "" });
  $("#in-link").value = ""; pintarVideos();
};

// ---------- subidas ----------
async function achicar(file, max = 1600, png = false) {
  const img = await createImageBitmap(file);
  const k = Math.min(1, max / Math.max(img.width, img.height));
  const c = document.createElement("canvas");
  c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
  c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
  return new Promise(r => c.toBlob(r, png ? "image/png" : "image/jpeg", 0.85));
}

async function subir(blob, ext, tipo) {
  const carpeta = slugDe($("#f-artista").nombre.value || actual.nombre || "artista");
  const ruta = `${carpeta}/${Date.now()}-${Math.random().toString(36).slice(2, 7)}.${ext}`;
  const { error } = await sb.storage.from("media").upload(ruta, blob, { contentType: tipo, upsert: false });
  if (error) throw error;
  return sb.storage.from("media").getPublicUrl(ruta).data.publicUrl;
}

$$("[data-img]").forEach(inp => inp.onchange = async () => {
  const file = inp.files[0]; inp.value = "";
  if (!file) return;
  const campo = inp.dataset.img, png = campo === "logo" && /png|webp|gif/.test(file.type);
  try {
    ocupado("Subiendo imagen…");
    actual[campo] = await subir(await achicar(file, campo === "logo" ? 800 : 1600, png), png ? "png" : "jpg", png ? "image/png" : "image/jpeg");
    pintarImg(campo);
  } catch (e) { alert("No se pudo subir la imagen: " + (e.message || e)); }
  ocupado();
});

$("#in-galeria").onchange = async (e) => {
  const files = [...e.target.files]; e.target.value = "";
  try {
    for (const [i, file] of files.entries()) {
      ocupado(`Subiendo foto ${i + 1} de ${files.length}…`);
      actual.galeria.push(await subir(await achicar(file), "jpg", "image/jpeg"));
    }
  } catch (err) { alert("No se pudo subir una foto: " + (err.message || err)); }
  ocupado(); pintarGaleria();
};

function cuadroDeVideo(file) {
  return new Promise((res) => {
    const v = document.createElement("video");
    v.muted = true; v.playsInline = true; v.preload = "auto"; v.src = URL.createObjectURL(file);
    v.onloadeddata = () => { v.currentTime = Math.min(1, (v.duration || 2) / 2); };
    v.onseeked = () => {
      const k = Math.min(1, 640 / Math.max(v.videoWidth, v.videoHeight));
      const c = document.createElement("canvas");
      c.width = Math.round(v.videoWidth * k); c.height = Math.round(v.videoHeight * k);
      c.getContext("2d").drawImage(v, 0, 0, c.width, c.height);
      c.toBlob(b => { URL.revokeObjectURL(v.src); res(b); }, "image/jpeg", 0.8);
    };
    v.onerror = () => res(null);
    setTimeout(() => res(null), 15000);
  });
}

$("#in-video").onchange = async (e) => {
  const file = e.target.files[0]; e.target.value = "";
  if (!file) return;
  if (file.size > MAX_VIDEO) {
    return alert(`Ese video pesa ${(file.size / 1048576).toFixed(0)} MB y el máximo es 50 MB.\n\nSubilo a YouTube o a Instagram y pegá el link en "Pegar link".`);
  }
  try {
    ocupado("Subiendo video… (puede tardar un par de minutos)");
    const cuadro = await cuadroDeVideo(file);
    const ext = (file.name.split(".").pop() || "mp4").toLowerCase();
    const u = await subir(file, ext, file.type || "video/mp4");
    const poster = cuadro ? await subir(cuadro, "jpg", "image/jpeg") : "";
    actual.videos.push({ tipo: "archivo", url: u, poster });
    pintarVideos();
  } catch (err) { alert("No se pudo subir el video: " + (err.message || err)); }
  ocupado();
};

// ---------- guardar / borrar ----------
$("#f-artista").onsubmit = async (e) => {
  e.preventDefault();
  const f = e.target;
  leerIntegrantes();
  const nombre = f.nombre.value.trim();
  if (!nombre) return alert("Falta el nombre del artista.");
  const fila = {
    nombre, sub: f.sub.value.trim(), texto: f.texto.value.trim(), visible: f.visible.checked,
    logo: actual.logo, foto: actual.foto, orden: actual.orden,
    integrantes: actual.integrantes.filter(p => p.nombre),
    videos: actual.videos, galeria: actual.galeria, actualizado: new Date().toISOString(),
  };
  ocupado("Guardando…");
  let res;
  if (actual.id) res = await sb.from("artistas").update(fila).eq("id", actual.id).select().single();
  else res = await sb.from("artistas").insert({ ...fila, slug: slugDe(nombre) }).select().single();
  ocupado();
  if (res.error) return estado($("#ed-estado"), "No se pudo guardar: " + res.error.message, "mal");
  actual = res.data;
  $("#b-borrar").hidden = false; $("#ed-titulo").textContent = actual.nombre;
  estado($("#ed-estado"), "✔ Guardado. Cuando termines, volvé a la lista y tocá “Publicar cambios en la web”.", "ok");
  const i = artistas.findIndex(a => a.id === actual.id); i >= 0 ? artistas[i] = actual : artistas.push(actual);
};

$("#b-borrar").onclick = async () => {
  if (!actual?.id) return;
  if (!confirm(`¿Seguro que querés borrar a ${actual.nombre}? Esto no se puede deshacer.\n\nSi solo querés sacarlo un tiempo, destildá “Mostrar este artista en la web”.`)) return;
  ocupado("Borrando…");
  const { error } = await sb.from("artistas").delete().eq("id", actual.id);
  ocupado();
  if (error) return alert("No se pudo borrar: " + error.message);
  cargarLista();
};

// ---------- publicar ----------
$("#b-publicar").onclick = async () => {
  const b = $("#b-publicar"), st = $("#estado-pub");
  b.disabled = true;
  estado(st, "Publicando… esto tarda 1 o 2 minutos. Podés dejar esta pantalla abierta.");
  const { data, error } = await sb.functions.invoke("publicar", { body: { accion: "publicar" } });
  if (error || !data?.ok) { b.disabled = false; return estado(st, "No se pudo publicar. Probá de nuevo en un rato.", "mal"); }
  const desde = new Date(data.pedido).getTime() - 10000;
  for (let i = 0; i < 60; i++) {
    await new Promise(r => setTimeout(r, 6000));
    const { data: e } = await sb.functions.invoke("publicar", { body: { accion: "estado" } });
    if (!e?.creado || new Date(e.creado).getTime() < desde || e.estado !== "completed") continue;
    b.disabled = false;
    if (e.resultado === "success") return estado(st, "✔ ¡Listo! En un minuto ya se ve en la página (si no, recargala).", "ok");
    return estado(st, "Algo falló al publicar. Avisale a MAZ.", "mal");
  }
  b.disabled = false;
  estado(st, "Está tardando más de lo normal. Fijate en la página en unos minutos.", "mal");
};

iniciar();
