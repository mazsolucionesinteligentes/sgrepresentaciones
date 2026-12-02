-- SG · la base solo acepta cambios de sesiones que pasaron el código de 6 números (aal2).
-- Correr en Supabase → SQL Editor DESPUÉS de publicar el panel con la pantalla de 2 pasos.
drop policy if exists "publico lee visibles" on public.artistas;
create policy "publico lee visibles" on public.artistas for select
  using (visible or (select auth.jwt() ->> 'aal') = 'aal2');
drop policy if exists "panel edita" on public.artistas;
create policy "panel edita" on public.artistas for all to authenticated
  using ((select auth.jwt() ->> 'aal') = 'aal2') with check ((select auth.jwt() ->> 'aal') = 'aal2');

drop policy if exists "media sube" on storage.objects;
create policy "media sube" on storage.objects for insert to authenticated
  with check (bucket_id = 'media' and (select auth.jwt() ->> 'aal') = 'aal2');
drop policy if exists "media cambia" on storage.objects;
create policy "media cambia" on storage.objects for update to authenticated
  using (bucket_id = 'media' and (select auth.jwt() ->> 'aal') = 'aal2');
drop policy if exists "media borra" on storage.objects;
create policy "media borra" on storage.objects for delete to authenticated
  using (bucket_id = 'media' and (select auth.jwt() ->> 'aal') = 'aal2');

select tablename, policyname, cmd, qual from pg_policies
 where policyname in ('publico lee visibles','panel edita','media sube','media cambia','media borra') order by 1, 2;
