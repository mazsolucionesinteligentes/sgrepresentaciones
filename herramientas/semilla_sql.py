"""Genera supabase/semilla.sql con los artistas actuales de data/artistas.json (para cargarlos UNA vez)."""
import json
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
q = lambda s: "'" + str(s).replace("'", "''") + "'"
filas = []
for a in json.loads((raiz / "data" / "artistas.json").read_text(encoding="utf-8")):
    j = lambda k: q(json.dumps(a.get(k, []), ensure_ascii=False)) + "::jsonb"
    filas.append(f"({q(a['slug'])}, {q(a['nombre'])}, {q(a.get('sub',''))}, {q(a.get('texto',''))}, {q(a.get('logo',''))}, "
                 f"{q(a.get('foto',''))}, {j('integrantes')}, {j('videos')}, {j('galeria')}, {a.get('orden',100)}, true)")
sql = ("-- Carga los artistas actuales. Correr UNA vez después de setup.sql.\n"
       "insert into public.artistas (slug, nombre, sub, texto, logo, foto, integrantes, videos, galeria, orden, visible) values\n"
       + ",\n".join(filas) + "\non conflict (slug) do nothing;\n")
(raiz / "supabase" / "semilla.sql").write_text(sql, encoding="utf-8")
print("supabase/semilla.sql OK")
