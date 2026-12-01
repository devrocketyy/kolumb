-- IndexLab — koszty i routing oceny AI: tokeny, koszt, eskalacja Haiku→Sonnet, budżet i podgląd zużycia w panelu właściciela.
-- Uruchom w Supabase: SQL Editor → wklej całość → Run (po migracjach 005, 008–010). Można uruchomić ponownie.
alter table public.ocena_ai add column if not exists tokeny_wej integer;
alter table public.ocena_ai add column if not exists tokeny_wyj integer;
alter table public.ocena_ai add column if not exists koszt_usd numeric(10, 6);   -- koszt wszystkich wywołań API tej oceny
alter table public.ocena_ai add column if not exists eskalacja boolean not null default false; -- true: tańszy model był niepewny, oceniał Sonnet
alter table public.ocena_ai add column if not exists niepewne boolean;
create index if not exists ocena_ai_czas on public.ocena_ai (created_at desc);

-- Jeden wiersz: miesięczny budżet na AI (USD) ustawiany z panelu właściciela.
create table if not exists public.ocena_ai_budzet (
  id smallint primary key default 1 check (id = 1),
  budzet_usd numeric(10, 2) not null default 0,
  ostrzez_proc smallint not null default 70,
  updated_at timestamptz not null default now()
);
insert into public.ocena_ai_budzet (id) values (1) on conflict do nothing;
alter table public.ocena_ai_budzet enable row level security; -- brak polityk = dostęp tylko przez funkcje poniżej

-- Zużycie AI: koszt liczony z tokenów zapisanych przy każdej ocenie (tylko wywołania aplikacji, bez testów z klucza testowego).
create or replace function public.admin_ai_zuzycie() returns json
language plpgsql stable security definer set search_path = public, auth as $$
declare wynik json; pocz date := date_trunc('month', now())::date;
begin
  perform public._tylko_admin();
  select json_build_object(
    'dzis_usd',      (select coalesce(sum(koszt_usd), 0) from public.ocena_ai where created_at >= date_trunc('day', now())),
    'tydzien_usd',   (select coalesce(sum(koszt_usd), 0) from public.ocena_ai where created_at >= now() - interval '7 days'),
    'miesiac_usd',   (select coalesce(sum(koszt_usd), 0) from public.ocena_ai where created_at >= pocz),
    'oceny_dzis',    (select count(*) from public.ocena_ai where created_at >= date_trunc('day', now())),
    'oceny_miesiac', (select count(*) from public.ocena_ai where created_at >= pocz),
    'eskalacje_miesiac', (select count(*) from public.ocena_ai where created_at >= pocz and eskalacja),
    'niepewne_miesiac',  (select count(*) from public.ocena_ai where created_at >= pocz and niepewne),
    'bez_kosztu_miesiac', (select count(*) from public.ocena_ai where created_at >= pocz and koszt_usd is null),
    'wg_modelu', (select coalesce(json_agg(x), '[]'::json) from (
        select coalesce(model, '?') as model, count(*) as n, coalesce(sum(koszt_usd), 0) as usd
        from public.ocena_ai where created_at >= pocz group by 1 order by 3 desc) x),
    'dni', (select coalesce(json_agg(x order by x.dzien), '[]'::json) from (
        select d::date as dzien, count(o.id) as n, coalesce(sum(o.koszt_usd), 0) as usd
        from generate_series(current_date - 13, current_date, interval '1 day') d
        left join public.ocena_ai o on o.created_at >= d and o.created_at < d + interval '1 day' group by 1) x),
    'top', (select coalesce(json_agg(x), '[]'::json) from (
        select u.email, count(*) as n, coalesce(sum(o.koszt_usd), 0) as usd
        from public.ocena_ai o join auth.users u on u.id = o.user_id
        where o.created_at >= pocz group by u.email order by 3 desc, 2 desc limit 5) x),
    'budzet_usd', (select budzet_usd from public.ocena_ai_budzet where id = 1),
    'ostrzez_proc', (select ostrzez_proc from public.ocena_ai_budzet where id = 1)
  ) into wynik;
  return wynik;
end;
$$;

create or replace function public.admin_ai_budzet_ustaw(p_budzet_usd numeric, p_ostrzez_proc smallint default 70) returns void
language plpgsql security definer set search_path = public as $$
begin
  perform public._tylko_admin();
  if p_budzet_usd < 0 or p_ostrzez_proc not between 1 and 100 then raise exception 'Niepoprawne wartości.'; end if;
  update public.ocena_ai_budzet set budzet_usd = p_budzet_usd, ostrzez_proc = p_ostrzez_proc, updated_at = now() where id = 1;
end;
$$;

revoke all on function public.admin_ai_zuzycie() from public, anon;
revoke all on function public.admin_ai_budzet_ustaw(numeric, smallint) from public, anon;
grant execute on function public.admin_ai_zuzycie() to authenticated;
grant execute on function public.admin_ai_budzet_ustaw(numeric, smallint) to authenticated;
