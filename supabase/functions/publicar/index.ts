// Función "publicar": solo para el usuario logueado del panel CON verificación en 2 pasos (aal2) y desde sgrepresentaciones.ar. Dispara la Action de GitHub y consulta su estado.
// Secreto (Supabase → Edge Functions → Secrets): GH_TOKEN = token fine-grained SOLO de este repo, permiso Actions: read/write.
const REPO = "mazsolucionesinteligentes/sgrepresentaciones";
const WF = "publicar.yml";
// Solo la web de SG puede llamar a esta función desde un navegador.
const PERMITIDOS = ["https://sgrepresentaciones.ar", "https://www.sgrepresentaciones.ar"];
const corsDe = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return {
    "Access-Control-Allow-Origin": PERMITIDOS.includes(o) ? o : PERMITIDOS[0],
    "Vary": "Origin",
    "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
  };
};
let cors: Record<string, string> = corsDe(new Request("https://x"));
const json = (d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors, "Content-Type": "application/json" } });

// Nivel de la sesión (aal2 = pasó el código de 6 números). El token ya fue validado contra /auth/v1/user.
const nivel = (auth: string) => {
  try {
    const b = auth.replace(/^Bearer\s+/i, "").split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    return JSON.parse(atob(b + "=".repeat((4 - (b.length % 4)) % 4))).aal ?? "";
  } catch { return ""; }
};

Deno.serve(async (req) => {
  cors = corsDe(req);
  const origen = req.headers.get("Origin");
  if (origen && !PERMITIDOS.includes(origen)) return json({ error: "Origen no permitido" }, 403);
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return json({ error: "Método no permitido" }, 405);

  // ¿Hay una sesión válida? Se lo preguntamos a Supabase Auth con el token que manda el panel.
  const apikey = req.headers.get("apikey") ?? Deno.env.get("SUPABASE_ANON_KEY") ?? "";
  const yo = await fetch(`${Deno.env.get("SUPABASE_URL")}/auth/v1/user`, {
    headers: { apikey, Authorization: req.headers.get("Authorization") ?? "" },
  });
  if (!yo.ok) return json({ error: "Sin sesión" }, 401);
  if (nivel(req.headers.get("Authorization") ?? "") !== "aal2") return json({ error: "Falta la verificación en 2 pasos" }, 401);

  const gh = (path: string, init: RequestInit = {}) =>
    fetch(`https://api.github.com/repos/${REPO}${path}`, {
      ...init,
      headers: {
        Authorization: `Bearer ${Deno.env.get("GH_TOKEN")}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "sg-panel",
        "Content-Type": "application/json",
      },
    });

  const { accion } = await req.json().catch(() => ({ accion: "publicar" }));
  if (accion === "estado") {
    const r = await gh(`/actions/workflows/${WF}/runs?per_page=1`);
    const run = (await r.json()).workflow_runs?.[0];
    return json(run ? { estado: run.status, resultado: run.conclusion, creado: run.created_at } : { estado: "ninguno" });
  }
  const r = await gh(`/actions/workflows/${WF}/dispatches`, { method: "POST", body: JSON.stringify({ ref: "main" }) });
  if (!r.ok) return json({ error: `GitHub respondió ${r.status}` }, 502);
  return json({ ok: true, pedido: new Date().toISOString() });
});
