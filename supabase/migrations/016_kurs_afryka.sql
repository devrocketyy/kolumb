-- IndexLab Kursy: drugi kurs — Olimpiada Znajomości Afryki (kurs 'afryka').
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Wymaga migracji 014. Można uruchomić ponownie.

alter table public.dostep_kurs drop constraint if exists dostep_kurs_kurs_check;
alter table public.dostep_kurs add constraint dostep_kurs_kurs_check check (kurs in ('owopc', 'afryka'));

-- Darmowe próbki PDF obu kursów.
drop policy if exists "kursy: pdf z dostępem" on storage.objects;
create policy "kursy: pdf z dostępem" on storage.objects for select using (
  bucket_id = 'kursy' and (
    name in ('owopc/moduly/00.pdf', 'owopc/arkusze/szkolny-1.pdf', 'afryka/moduly/00.pdf')
    or public.ma_kurs(split_part(name, '/', 1))
  )
);
