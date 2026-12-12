# Aplikacja kursowa `kursy.indexlab.pl` — jak działa i co trzeba włączyć (stan 5.12.2026)

## Jak to jest zbudowane

| Element | Gdzie | Uwagi |
|---|---|---|
| Wspólny kod | `index.html`, `js/`, `css/` | ten sam silnik co aplikacja maturalna |
| Ustawienia aplikacji | `js/aplikacja.js` (matura, domyślnie) i `narzedzia/aplikacje/kursy.js` (kursy) | nazwa, teksty, tabela treści, lista kursów i cena do wyświetlenia |
| Budowa kursów | `node narzedzia/zbuduj-aplikacje.mjs kursy` → `_kursy/` | podmienia ustawienia, ikony (granat), manifest, zakładki: Dziś · Nauka · **Moduły** · Profil. **Nie kopiuje `przedmioty/`** |
| Hosting kursów | GitHub Pages, repo `devrocketyy/indexlab-kursy` (od 10.12.2026) | workflow `.github/workflows/kursy.yml` buduje `_kursy/` po każdym pushu na `main` i wysyła do tego repo (sekret `KURSY_DEPLOY_TOKEN`, token ważny do 10.12.2027 — odnowić). DNS: CNAME `kursy` → `devrocketyy.github.io`. Aplikację maturalną dalej publikuje `pages.yml` |
| Treści kursu | Supabase: tabela `kurs_tresci` (RLS: demo albo wykupiony kurs) | **nie ma ich w repozytorium** (repo jest publiczne) |
| Prezentacje i arkusze PDF | Supabase Storage, prywatny kubeł `kursy` (`owopc/moduly/00.pdf`…) | link ważny 10 min, tylko z dostępem; darmowe: Moduł 0 i arkusz szkolny 1 |
| Dostęp | tabela `dostep_kurs` (migracja `014_kursy.sql`) | dostęp maturalny NIE otwiera kursu i odwrotnie |
| Zakup | `checkout` z `{ produkt: 'kurs', kurs: 'owopc' }` → Stripe → `stripe-webhook` zapisuje `dostep_kurs` do 31.05.2028 | ścieżki matury bez zmian; kurs nie uruchamia nagród programu poleceń |
| Kody | `node narzedzia/kody.mjs --kursy owopc --do 2028-05-31 --ile 20` | np. prezent od rodzica, sprzedaż przelewem |

## Treści OWoPC
- Źródło: Dysk → `fiszki-netlify/fiszki/prawa-czlowieka/index.html` (2 553 fiszki, 1 131 z ★, 19 tematów, 149 bloków).
- Konwersja: `python3 -I narzedzia/kursy/owopc.py <index.html> <folder POZA repo>` → `kurs_tresci.json`.
  Każdy temat to dział, a każdy blok (A, B, C…) to poddział. ID fiszek są stałe (`owopc-01-001`), więc postęp się nie gubi. ★ to pole `rdzen`.
- Wgranie: `SUPABASE_URL=… SUPABASE_SERVICE_ROLE_KEY=… node narzedzia/kursy/wgraj-kurs.mjs <folder> [folder z PDF-ami]`.
- Darmowa próbka: temat 1 (101 fiszek), Moduł 0 i arkusz szkolny 1. Reszta jest za kłódką z przyciskiem „Kup kurs”.
- Data etapu szkolnego XV edycji jest orientacyjna (`2027-11-04` w `owopc.py`). Popraw ją, gdy organizator poda harmonogram.

## Sekrety w Supabase (Edge Functions → Secrets)
| Nazwa | Wartość |
|---|---|
| `STRIPE_PRICE_KURS_OWOPC` | ID ceny kursu (`price_…`), przy zmianie ceny 249 → 299 → 329 zł wystarczy podmienić |
| `APP_URLS` | `https://app.indexlab.pl,https://kursy.indexlab.pl` |
| `APP_URL_KURSY` | `https://kursy.indexlab.pl` |
| `DOSTEP_KURS_OWOPC_DO` | `2028-05-31` |

Bez `APP_URLS` funkcje działają dokładnie jak dotąd (tylko `APP_URL`).

## Stan wdrożenia (5.12.2026)
- Migracja 014, treści OWoPC (21 plików, 2 553 fiszki), funkcje checkout / portal / stripe-webhook i sekrety: wgrane.
- Storage `kursy/owopc`: Moduł 0, moduły 01–19 (oryginały 11–26 MB), 8 arkuszy i 2 pliki odpowiedzi.
- Stripe: cena kursu tylko w trybie testowym. Przed premierą trzeba dodać cenę live i podmienić `STRIPE_PRICE_KURS_OWOPC`.
- Hosting: GitHub Pages (`indexlab-kursy`). Netlify `indexlab-kursy` jest już nieużywany — można go usunąć. Przed premierą: `KURSY_UKRYTE = false` w `narzedzia/zbuduj-aplikacje.mjs` (zdejmuje klucz, noindex i blokadę w robots.txt).

## Do zrobienia później
- ~~PDF-y modułów: kompresja~~ — **zrobione 12.12.2026.** Moduły `owopc/moduly/00–19.pdf` w Storage skompresowane `kompresuj-pdf.py --szer 1200 --jakosc 60` (przy domyślnych 1600/72 wychodziło 5–7,4 MB): razem 182,4 → 66,5 MB, każdy moduł 2,1–4,9 MB (00: 0,3 MB bez zmian). Sprawdzono: ta sama liczba stron, tekst i obrazy na każdej stronie; slajdy czytelne. Arkusze (`owopc/arkusze/`, ok. 0,2 MB) bez zmian. Przy nowych modułach używać tych samych ustawień.
- Mail powitalny po zakupie (Resend) i maile opieki z docs/26.
- Filtr „tylko rdzeń ★”, bank pytań ABCD, arkusze interaktywne, arkusze centralne (docs/26).
- Strona `indexlab.pl`: przycisk „Kup kurs” → `https://kursy.indexlab.pl/#/plany`.
- Regulamin: dopisać kurs (cena, dostęp do 31.05.2028, natychmiastowy dostęp).
- Stare `fiszki.indexlab.pl/prawa-czlowieka`: po uruchomieniu kursów przekierowanie na `kursy.indexlab.pl`.

## Bank pytań ABCD (od 5.12.2026)
- **Zasada praw autorskich:** pytania piszemy od zera na podstawie własnych fiszek i modułów IndexLab. Nie przepisujemy ani nie parafrazujemy pytań z testów olimpiady (organizator, archiwa CEO/COPTiOSH) ani z innych zbiorów. Fakty mogą się pokrywać, bo wiedza jest wspólna, ale treść polecenia, dobór odpowiedzi i wyjaśnienia są nasze.
- Format: jedna poprawna odpowiedź, trzy wiarygodne błędne i wyjaśnienie ze źródłem (artykuł Konstytucji albo „Kurs OWoPC, moduł N”).
- Gdzie są: w `kurs_tresci` (pole `pytania` w poddziałach). Kopia źródłowa i dokument do przeglądu leżą na Dysku w folderze „StrukturaKursu - Prawa Człowieka” (`owopc-abcd-NN.json` + „bank ABCD – Moduł N (do przeglądu)”).
- Stan: wszystkie 19 modułów, razem 915 pytań (1–16: 794; 17: 51, 18: 29, 19: 41). Moduł 18 (aktualności) przepisano wprost z fiszek — wymaga weryfikacji właściciela i comiesięcznej aktualizacji. Ok. 60 pytań w modułach 14–19 ma tylko odsyłacz „Zob. moduł N” zamiast wyjaśnienia — do uzupełnienia. Cel to ok. 75 pytań na moduł. Każda porcja przechodzi przegląd właściciela.
- Później: typ pytania olimpijskiego „1–4 poprawne, komplet albo zero” (wymaga rozbudowy silnika testów).
