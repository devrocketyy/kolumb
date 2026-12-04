-- IndexLab — newsletter z podwójnym potwierdzeniem (zapis przez formularz e-booka na indexlab.pl).
-- Uruchom w Supabase: SQL Editor → wklej całość → Run (po migracji 012). Można uruchomić ponownie.
-- Na liście wysyłkowej jest tylko ktoś, kto: zaznaczył niezaznaczone pole zgody, kliknął „Potwierdzam” w mailu i się nie wypisał.
create extension if not exists pgcrypto;
create table if not exists public.newsletter (
  email text primary key check (length(email) <= 254),
  token uuid not null default gen_random_uuid() unique,  -- do linków „potwierdzam” i „wypisz się”
  zrodlo text not null default 'ebook',                   -- skąd zapis (formularz e-booka, później np. aplikacja)
  zgoda_wersja text not null,                             -- wersja treści zgody (treść: tabela niżej)
  zgoda_at timestamptz not null default now(),            -- kiedy zaznaczono pole zgody
  zgoda_ip_hash text,                                     -- skrót IP z chwili zgody (bez możliwości odczytu IP)
  potwierdzono_at timestamptz,                            -- kliknięcie „Potwierdzam” w mailu
  wypisano_at timestamptz                                 -- wypisanie (link w każdym mailu)
);
alter table public.newsletter enable row level security; -- brak polityk = dostęp tylko dla funkcji serwerowych

-- Dokładne brzmienie każdej wersji zgody (dowód, na co ktoś się zgodził).
create table if not exists public.newsletter_zgody (
  wersja text primary key,
  tresc text not null,
  od timestamptz not null default now()
);
alter table public.newsletter_zgody enable row level security;
insert into public.newsletter_zgody (wersja, tresc) values ('v1',
  'Chcę dostawać od IndexLab maile o nowych kursach, materiałach i olimpiadach (ok. 2 w miesiącu). Mam co najmniej 16 lat albo zgodę rodzica. Mogę wypisać się w każdej chwili.')
on conflict (wersja) do nothing;

-- Lista wysyłkowa: tylko potwierdzeni i niewypisani. Eksport: SQL Editor → select * from public.newsletter_odbiorcy;
drop view if exists public.ebook_newsletter;
create or replace view public.newsletter_odbiorcy with (security_invoker = true) as
  select email, token, zrodlo, zgoda_wersja, zgoda_at, potwierdzono_at
  from public.newsletter
  where potwierdzono_at is not null and wypisano_at is null
  order by potwierdzono_at desc;
revoke all on public.newsletter_odbiorcy from anon, authenticated;
