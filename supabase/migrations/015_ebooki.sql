-- IndexLab — kilka darmowych e-booków w jednym formularzu (funkcja Edge „ebook”).
-- Dodaje do zapisów informację, który e-book wysłano. Uruchom przed wdrożeniem nowej wersji funkcji „ebook”.
-- Supabase: SQL Editor → wklej całość → Run. Można uruchomić ponownie.
alter table public.ebook_zapisy add column if not exists ebook text not null default 'olimpiady'
  check (ebook ~ '^[a-z0-9-]{1,40}$');
create index if not exists ebook_zapisy_email_ebook on public.ebook_zapisy (email, ebook, created_at desc);
