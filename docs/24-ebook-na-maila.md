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
1. resend.com → **API Keys** → **Create API Key** → nazwa `ebook`, uprawnienie **Sending access**, domena `mail.indexlab.pl` → **Add**. Skopiuj klucz `re_…`.
2. Supabase → **Edge Functions** → **Secrets** → **Add new secret**:

   | Name | Value |
   |---|---|
   | `RESEND_API_KEY` | klucz `re_…` |

3. Nadawca to `IndexLab <ebook@mail.indexlab.pl>` (domena `mail.indexlab.pl` jest zweryfikowana w Resend), więc nie trzeba dodawać sekretu `EBOOK_FROM`.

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

## Newsletter — zasady „fair play” (migracja 013, funkcja `newsletter`)

Na listę wysyłkową trafia tylko ktoś, kto zrobił **dwie rzeczy**:
1. **Zaznaczył pole zgody** w formularzu e-booka. Pole jest niezaznaczone i nieobowiązkowe, a e-book dostaje każdy.
   Treść (wersja v1): „Chcę dostawać od IndexLab maile o nowych kursach, materiałach i olimpiadach (ok. 2 w miesiącu). Mam co najmniej 16 lat albo zgodę rodzica. Mogę wypisać się w każdej chwili.”
2. **Kliknął „Potwierdzam zapis”** w mailu z e-bookiem. To podwójne potwierdzenie i dowód, że adres należy do tej osoby.

**Co zapisujemy jako dowód zgody:**
- wersję treści zgody (pełne brzmienie jest w tabeli `newsletter_zgody`);
- datę zgody i datę potwierdzenia;
- skrót adresu IP, z którego nie da się odczytać samego adresu.

**Wypisanie:**
- link `…/functions/v1/newsletter?a=wypisz&t=TOKEN` w każdym newsletterze;
- działa od razu i kończy się stroną `indexlab.pl/newsletter.html`;
- obsługuje też wypisanie jednym kliknięciem z nagłówka `List-Unsubscribe` (Gmail, Apple Mail).

Zmiana treści zgody: dopisz nową wersję do `newsletter_zgody`, zmień `ZGODA_WERSJA` w funkcji `ebook` i tekst pola na stronie.

### Kroki włączenia
1. **SQL Editor:** wklej `supabase/migrations/013_newsletter.sql` → **Run**.
2. **Edge Functions → Deploy a new function → Via Editor:**
   - nazwa `newsletter`;
   - wklej `supabase/do-przegladarki/newsletter.ts` → **Deploy**;
   - wyłącz „Verify JWT”.
3. **Edge Functions → `ebook` → Code:** wklej na nowo `supabase/do-przegladarki/ebook.ts` → **Deploy** (ma już przycisk potwierdzenia).
4. **Test:**
   - formularz albo Test z body `{"email":"…","zgoda":true}`;
   - w mailu kliknij „Potwierdzam zapis”, powinna otworzyć się strona „Zapis potwierdzony”;
   - sprawdź tabelę `newsletter`: kolumna `potwierdzono_at` ma datę.

## Lista wysyłkowa
SQL Editor → `select email, token from public.newsletter_odbiorcy;`. Są tam tylko osoby potwierdzone i niewypisane.
Każdy newsletter **musi** mieć link wypisania z tokenem danej osoby (przygotuję to przy budowie wysyłki).

## Polityka prywatności — dopisek do akceptacji (przed publikacją formularza)
Do `prawne/prywatnosc.html`:

- **§ 2 Jakie dane zbieramy**, nowy punkt: „Zapis na e-book i newsletter: adres e-mail, data zapisu, informacja o zgodzie na newsletter z jej treścią i datą potwierdzenia oraz skrót adresu IP (służy tylko do ochrony przed nadużyciami i jako dowód zgody; nie pozwala odczytać adresu).”
- **§ 3 Po co i na jakiej podstawie**, nowe punkty:
  - „Wysłanie darmowego e-booka na Twoją prośbę — w celu wykonania usługi, o którą prosisz (art. 6 ust. 1 lit. b RODO).”
  - „Newsletter (informacje o nowych kursach, materiałach i olimpiadach) — wyłącznie na podstawie Twojej zgody (art. 6 ust. 1 lit. a RODO), potwierdzonej kliknięciem w mailu. Zgodę wycofasz w każdej chwili linkiem „Wypisz się” w każdym mailu albo pisząc na kontakt.indexlab@gmail.com. Wycofanie nie wpływa na zgodność z prawem wcześniejszych wysyłek.”
  - „Zgodę na newsletter może wyrazić osoba, która ukończyła 16 lat; młodsza — za zgodą rodzica lub opiekuna.”
- **§ 4 Komu przekazujemy dane**: zamiast „Dostawca usługi wysyłki e-maili” wpisz „Resend (Resend, Inc., USA) — wysyłka wiadomości e-mail; przekazanie na podstawie standardowych klauzul umownych.”
- **§ 5 Jak długo przechowujemy**, nowe punkty:
  - „Adres zapisany tylko po e-book — do 12 miesięcy od zapisu.”
  - „Adres na liście newslettera — do wypisania. Po wypisaniu przechowujemy informację o zgodzie i jej wycofaniu przez okres przedawnienia roszczeń (jako dowód), ale nie wysyłamy już żadnych wiadomości.”

## Kilka e-booków (od 9.12.2026)
Formularz ma listę wyboru, a funkcja `ebook` wysyła plik według pola `ebook` (lista `EBOOKI` w `supabase/functions/ebook/index.ts`).

| Id | Plik w Storage `ebook` | Stan |
|---|---|---|
| `olimpiady` | `ebook.pdf` | działa |
| `motywy` | `motywy.pdf` | plik do wgrania ręcznie (źródło: `ebooki/motywy-literackie/motywy-literackie-IndexLab.pdf`) |

- Migracja `015_ebooki.sql` (kolumna `ebook` w `ebook_zapisy`) — uruchomiona 9.12.2026.
- Funkcja `ebook` w wersji z katalogiem e-booków — wdrożona 9.12.2026 (wersja 11). Brak pola `ebook` = „olimpiady”, więc stary formularz działa bez zmian.
- Limit „1 mail na dobę” liczy się osobno dla każdego e-booka.
- Nowy e-book: dodaj wpis w `EBOOKI` (funkcja) i w `EBOOKI` w `strona/strona.js`, wgraj PDF do Storage, okładkę do `strona/img/`.
