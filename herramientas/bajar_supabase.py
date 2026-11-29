"""Baja los artistas visibles de Supabase a data/artistas.json (lo corre la Action "Publicar")."""
import json
import sys
import urllib.request
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
cfg = json.loads((raiz / "supabase.json").read_text(encoding="utf-8"))
campos = "slug,nombre,sub,texto,logo,foto,integrantes,videos,galeria,orden,visible"
url = f"{cfg['url']}/rest/v1/artistas?select={campos}&visible=eq.true&order=orden.asc,nombre.asc"
req = urllib.request.Request(url, headers={"apikey": cfg["anon"], "Authorization": f"Bearer {cfg['anon']}"})
with urllib.request.urlopen(req, timeout=30) as r:
    artistas = json.load(r)
if not artistas:  # nunca dejar la web sin artistas por un error
    sys.exit("Supabase devolvió 0 artistas: no se toca nada.")
for a in artistas:
    if not a.get("slug") or not a.get("nombre"):
        sys.exit(f"Artista sin nombre/slug: {a}")
(raiz / "data" / "artistas.json").write_text(json.dumps(artistas, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(artistas)} artistas:", ", ".join(a["nombre"] for a in artistas))
