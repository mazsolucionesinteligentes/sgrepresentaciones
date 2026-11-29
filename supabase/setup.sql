-- SG Representaciones · panel de artistas. Correr UNA vez en Supabase → SQL Editor.
create table if not exists public.artistas (
  id          uuid primary key default gen_random_uuid(),
  slug        text unique not null,              -- dirección de la página: sgrepresentaciones.ar/<slug>/
  nombre      text not null,
  sub         text not null default '',          -- frase corta debajo del nombre
  texto       text not null default '',          -- descripción (**negrita** permitida)
  logo        text not null default '',          -- ruta del repo (logos/x.png) o URL de Supabase Storage
  foto        text not null default '',
  integrantes jsonb not null default '[]',       -- [{"nombre": "...", "rol": "..."}]
  videos      jsonb not null default '[]',       -- [{"tipo": "archivo|youtube|instagram", "url": "...", "poster": "..."}]
  galeria     jsonb not null default '[]',       -- ["url", ...]
  orden       int  not null default 100,
  visible     boolean not null default true,
  actualizado timestamptz not null default now()
);

-- el proyecto no da acceso automático a tablas nuevas: lo damos explícito (RLS decide qué filas)
grant usage on schema public to anon, authenticated;
grant select on public.artistas to anon;
grant select, insert, update, delete on public.artistas to authenticated;

alter table public.artistas enable row level security;
drop policy if exists "publico lee visibles" on public.artistas;
create policy "publico lee visibles" on public.artistas for select using (visible or auth.role() = 'authenticated');
drop policy if exists "panel edita" on public.artistas;
create policy "panel edita" on public.artistas for all to authenticated using (true) with check (true);

-- Fotos y videos subidos desde el panel (lectura pública, escritura solo logueado). 50 MB por archivo.
insert into storage.buckets (id, name, public, file_size_limit)
values ('media', 'media', true, 52428800)
on conflict (id) do update set public = true, file_size_limit = 52428800;

drop policy if exists "media lee" on storage.objects;
create policy "media lee" on storage.objects for select using (bucket_id = 'media');
drop policy if exists "media sube" on storage.objects;
create policy "media sube" on storage.objects for insert to authenticated with check (bucket_id = 'media');
drop policy if exists "media cambia" on storage.objects;
create policy "media cambia" on storage.objects for update to authenticated using (bucket_id = 'media');
drop policy if exists "media borra" on storage.objects;
create policy "media borra" on storage.objects for delete to authenticated using (bucket_id = 'media');
