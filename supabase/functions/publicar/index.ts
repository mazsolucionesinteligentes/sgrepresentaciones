// Función "publicar": solo para usuarios logueados del panel. Dispara la Action de GitHub y consulta su estado.
// Secretos (Supabase → Edge Functions → Secrets): GH_TOKEN (token fine-grained SOLO de este repo, permiso Actions: read/write).
import { createClient } from "jsr:@supabase/supabase-js@2";

const REPO = "mazsolucionesinteligentes/sgrepresentaciones";
const WF = "publicar.yml";
const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors, "Content-Type": "application/json" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, {
    global: { headers: { Authorization: req.headers.get("Authorization") ?? "" } },
  });
  const { data: { user } } = await sb.auth.getUser();
  if (!user) return json({ error: "Sin sesión" }, 401);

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
