-- IndexLab — zapisy na darmowy e-book „Najlepsze olimpiady 2026/2027” (formularz na indexlab.pl, funkcja Edge „ebook”).
-- Uruchom w Supabase: SQL Editor → wklej całość → Run. Można uruchomić ponownie.
create table if not exists public.ebook_zapisy (
  id bigint generated always as identity primary key,
  email text not null check (length(email) <= 254),
  zgoda_info boolean not null default false,   -- zgoda na wiadomości o nowych kursach i materiałach
  ip_hash text,                                 -- skrót adresu IP (tylko do limitu prób, nie da się z niego odczytać IP)
  wyslano boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists ebook_zapisy_email on public.ebook_zapisy (email, created_at desc);
create index if not exists ebook_zapisy_ip on public.ebook_zapisy (ip_hash, created_at desc);
alter table public.ebook_zapisy enable row level security; -- brak polityk = dostęp tylko dla funkcji serwerowych

-- Lista adresów, które zgodziły się na wiadomości (do eksportu: SQL Editor → select * from public.ebook_newsletter;)
create or replace view public.ebook_newsletter with (security_invoker = true) as
  select email, max(created_at) as ostatni_zapis
  from public.ebook_zapisy where zgoda_info
  group by email order by ostatni_zapis desc;
revoke all on public.ebook_newsletter from anon, authenticated;
