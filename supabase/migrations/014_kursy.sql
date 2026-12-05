-- IndexLab Kursy (kursy.indexlab.pl) — dostęp do kursów olimpijskich, treści kursów i prezentacje PDF.
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Wymaga migracji 001–013. Można uruchomić ponownie.
--
-- Zasady:
--  • kurs to osobny produkt: dostęp maturalny (dostep / dostep_przedmiot) NIE odblokowuje kursu i odwrotnie;
--  • treści kursów są tylko w bazie (kurs_tresci) i w prywatnym kuble Storage „kursy” — nigdy w publicznym repozytorium;
--  • zapisują wyłącznie: webhook Stripe (klucz serwisowy) i funkcja wykorzystaj_kod.

create table if not exists public.dostep_kurs (
  user_id uuid not null references auth.users on delete cascade,
  kurs text not null check (kurs in ('owopc')),
  plan text,                 -- 'kurs' | 'kod' | 'recznie'
  zrodlo text,               -- 'stripe' | 'kod' | 'recznie'
  status text,
  wazne_do timestamptz,
  stripe_payment text,
  updated_at timestamptz not null default now(),
  primary key (user_id, kurs)
);
alter table public.dostep_kurs enable row level security;
drop policy if exists "własny dostęp do kursu" on public.dostep_kurs;
create policy "własny dostęp do kursu" on public.dostep_kurs for select using (auth.uid() = user_id);

create or replace function public.ma_kurs(k text) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.dostep_kurs where user_id = auth.uid() and kurs = k and wazne_do > now());
$$;

-- Treści kursów: jeden wiersz = jeden plik JSON (wgrywa narzedzia/kursy/wgraj-kurs.mjs).
create table if not exists public.kurs_tresci (
  plik text primary key,
  kurs text not null,
  dane jsonb not null,
  demo boolean not null default false,
  updated_at timestamptz not null default now()
);
alter table public.kurs_tresci enable row level security;
drop policy if exists "demo albo kurs" on public.kurs_tresci;
create policy "demo albo kurs" on public.kurs_tresci for select using (demo or public.ma_kurs(kurs));

-- Prezentacje i arkusze PDF: prywatny kubeł „kursy”, ścieżka <kurs>/…; darmowe próbki wymienione niżej.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
  values ('kursy', 'kursy', false, 52428800, array['application/pdf'])
  on conflict (id) do update set public = false;
drop policy if exists "kursy: pdf z dostępem" on storage.objects;
create policy "kursy: pdf z dostępem" on storage.objects for select using (
  bucket_id = 'kursy' and (
    name in ('owopc/moduly/00.pdf', 'owopc/arkusze/szkolny-1.pdf')
    or public.ma_kurs(split_part(name, '/', 1))
  )
);

-- Kody dostępu mogą odblokowywać kursy (null = kod maturalny, działa jak dotąd).
alter table public.kody add column if not exists kursy text[];

create or replace function public.wykorzystaj_kod(kod text) returns timestamptz
language plpgsql security definer set search_path = public, extensions as $$
declare
  uid uuid := auth.uid();
  k public.kody%rowtype;
  stare timestamptz;
  nowe timestamptz;
  p text;
begin
  if uid is null then raise exception 'Zaloguj się, aby wykorzystać kod.'; end if;
  if (select count(*) from public.kody_proby where user_id = uid and at > now() - interval '1 hour') >= 10 then
    raise exception 'Za dużo prób — spróbuj za godzinę.';
  end if;
  select * into k from public.kody
    where kod_hash = encode(digest(upper(regexp_replace(kod, '[^A-Za-z0-9]', '', 'g')), 'sha256'), 'hex')
    for update;
  if not found then
    insert into public.kody_proby (user_id) values (uid);
    raise exception 'Nieprawidłowy kod.';
  end if;
  if k.uzyty_przez is not null and k.uzyty_przez <> uid then raise exception 'Ten kod został już wykorzystany.'; end if;
  if k.uzyty_przez = uid then return now(); end if;

  if k.kursy is not null then
    -- kod na kurs olimpijski
    foreach p in array k.kursy loop
      select wazne_do into stare from public.dostep_kurs where user_id = uid and kurs = p;
      nowe := coalesce(k.do_dnia, greatest(coalesce(stare, now()), now()) + make_interval(days => k.dni));
      if stare is not null and stare > nowe then nowe := stare; end if;
      insert into public.dostep_kurs (user_id, kurs, plan, zrodlo, status, wazne_do, updated_at)
        values (uid, p, k.plan, 'kod', 'active', nowe, now())
        on conflict (user_id, kurs) do update set wazne_do = excluded.wazne_do, status = 'active', updated_at = now();
    end loop;
  elsif k.przedmioty is null then
    -- kod na wszystkie przedmioty maturalne — jak dotąd, w tabeli „dostep”
    select wazne_do into stare from public.dostep where user_id = uid;
    nowe := coalesce(k.do_dnia, greatest(coalesce(stare, now()), now()) + make_interval(days => k.dni));
    if stare is not null and stare > nowe then nowe := stare; end if;
    insert into public.dostep (user_id, plan, zrodlo, status, wazne_do, updated_at)
      values (uid, k.plan, 'kod', 'active', nowe, now())
      on conflict (user_id) do update set
        wazne_do = excluded.wazne_do,
        plan = case when public.dostep.zrodlo = 'stripe' and public.dostep.status = 'active' then public.dostep.plan else excluded.plan end,
        zrodlo = case when public.dostep.zrodlo = 'stripe' and public.dostep.status = 'active' then public.dostep.zrodlo else 'kod' end,
        status = 'active',
        updated_at = now();
  else
    foreach p in array k.przedmioty loop
      select wazne_do into stare from public.dostep_przedmiot where user_id = uid and przedmiot = p;
      nowe := coalesce(k.do_dnia, greatest(coalesce(stare, now()), now()) + make_interval(days => k.dni));
      if stare is not null and stare > nowe then nowe := stare; end if;
      insert into public.dostep_przedmiot (user_id, przedmiot, plan, zrodlo, status, wazne_do, updated_at)
        values (uid, p, k.plan, 'kod', 'active', nowe, now())
        on conflict (user_id, przedmiot) do update set wazne_do = excluded.wazne_do, status = 'active', updated_at = now();
    end loop;
  end if;
  update public.kody set uzyty_przez = uid, uzyty_at = now() where kod_hash = k.kod_hash;
  return nowe;
end;
$$;
revoke all on function public.wykorzystaj_kod(text) from public, anon;
grant execute on function public.wykorzystaj_kod(text) to authenticated;
