# E-book na maila — instrukcja włączenia

Uczeń wpisuje e-mail w sekcji e-booka na indexlab.pl i dostaje maila w stylu IndexLab z przyciskiem „Pobierz e-book (PDF)”.

**Jak to działa:**
- Link prowadzi do pliku w prywatnym folderze Supabase Storage i działa 7 dni.
- Przy pobraniu plik nazywa się „IndexLab – Najlepsze olimpiady 2026-2027.pdf”.
- Adres trafia do tabeli `ebook_zapisy`. Osobne, niezaznaczone pole w formularzu zapisuje zgodę na wiadomości o nowych kursach.

| Element | Plik |
|---|---|
| Funkcja wysyłająca | `supabase/functions/ebook/index.ts` (kopia do wklejenia: `supabase/do-przegladarki/ebook.ts`) |
| Tabela na zapisy | `supabase/migrations/012_ebook.sql` |
| Ustawienie funkcji | `supabase/config.toml` → `[functions.ebook] verify_jwt = false` |
| Formularz | `strona/index.html` (sekcja `#ebook`), `strona/strona.js`, `strona/styl.css` |

**Zabezpieczenia:**
- Formularz przyjmuje zgłoszenia tylko z indexlab.pl.
- Ukryte pole odsiewa boty.
- Ten sam adres dostaje maila najwyżej raz na dobę.
- Z jednego adresu IP przechodzi najwyżej 5 zgłoszeń na godzinę.
- Adres IP zapisuje się tylko jako skrót, z którego nie da się go odczytać.

## Kroki (ok. 15 minut)

### 1. Plik e-booka ✅
Supabase → Storage → folder `ebook` (prywatny) → plik `ebook.pdf`. Wgrany 3.12.2026.
Aby podmienić e-book, wgraj nowy plik pod tą samą nazwą `ebook.pdf`, z opcją „replace”.

### 2. Tabela na zapisy
Supabase → **SQL Editor** → **New query** → wklej całą zawartość `supabase/migrations/012_ebook.sql` → **Run** → „Success”.

### 3. Klucz Resend (nie wklejaj go na czat)
1. resend.com → **API Keys** → **Create API Key** → nazwa `ebook`, uprawnienie **Sending access**, domena `indexlab.pl` → **Add**. Skopiuj klucz `re_…`.
2. Supabase → **Edge Functions** → **Secrets** → **Add new secret**:

   | Name | Value |
   |---|---|
   | `RESEND_API_KEY` | klucz `re_…` |

3. Sprawdź w Resend → **Domains**, która domena jest zweryfikowana:
   - jeśli `indexlab.pl`, nic więcej nie robisz;
   - jeśli np. `mail.indexlab.pl`, dodaj sekret `EBOOK_FROM` = `IndexLab <ebook@mail.indexlab.pl>`.

### 4. Wdrożenie funkcji
Supabase → **Edge Functions** → **Deploy a new function** → **Via Editor**:
1. Nazwa: `ebook`.
2. Usuń przykładowy kod i wklej całą zawartość `supabase/do-przegladarki/ebook.ts` → **Deploy function**.
3. Po wdrożeniu: funkcja `ebook` → **Details** (lub Settings) → **wyłącz „Verify JWT” / „Enforce JWT verification”** → Save.
   Bez tego formularz dostanie błąd 401, bo strona nie ma zalogowanego użytkownika.

(Z terminala to samo: `supabase functions deploy ebook --no-verify-jwt`.)

### 5. Test
Najprościej przez Claude: napisz „funkcja ebook wdrożona”, a sprawdzę ją testowym zgłoszeniem na Twój adres.
Sam możesz sprawdzić po wdrożeniu strony: otwórz indexlab.pl z kluczem, wpisz swój e-mail w sekcji e-booka i sprawdź skrzynkę (także Gmail na telefonie).
Podgląd strony w Claude nie wyśle formularza, bo nie ma tam połączenia z Supabase.

## Lista osób, które chcą wiadomości o nowościach
SQL Editor → `select * from public.ebook_newsletter;` → **Export → CSV**.
Pisać wolno tylko do tych adresów. Do pozostałych osób wysłaliśmy wyłącznie e-book.

## Polityka prywatności — dopisek do akceptacji (przed publikacją formularza)
Do `prawne/prywatnosc.html`:

- **§ 2 Jakie dane zbieramy**, nowy punkt: „Zapis na e-book: adres e-mail, data zapisu, informacja o zgodzie na wiadomości oraz skrót adresu IP (służy tylko do ochrony przed nadużyciami i nie pozwala odczytać adresu).”
- **§ 3 Po co i na jakiej podstawie**, nowe punkty:
  - „Wysłanie darmowego e-booka na Twoją prośbę — w celu wykonania usługi, o którą prosisz (art. 6 ust. 1 lit. b RODO).”
  - „Informacje o nowych kursach i materiałach — tylko na podstawie Twojej zgody (art. 6 ust. 1 lit. a RODO), którą możesz w każdej chwili wycofać, pisząc na kontakt.indexlab@gmail.com.”
- **§ 4 Komu przekazujemy dane**: zamiast „Dostawca usługi wysyłki e-maili” wpisz „Resend (Resend, Inc., USA) — wysyłka wiadomości e-mail”.
- **§ 5 Jak długo przechowujemy**, nowy punkt: „Adres zapisany na e-book — do 12 miesięcy od zapisu, a przy zgodzie na wiadomości — do jej wycofania.”
