# IndexLab — matura z WOS

> **Kolumb jest teraz częścią IndexLab.** To ta sama aplikacja pod nową marką: postępy użytkowników są zachowane (zapisy w przeglądarce nadal używają kluczy `kolumb.*`, żeby nic nie przepadło).
>
> Marka: czerń `#111111` i jasnoszary `#F1F2F1`, fonty Inter i Inter Tight (lokalnie w `fonty/`), logo w `ikony/logo/` (znak „i” z gwiazdką w okręgu i napis „indexlab”). Materiały są niezależne — nie są publikowane przez CKE ani organizatorów olimpiad.

IndexLab to aplikacja webowa do nauki do matury: **fiszki z powtórkami rozłożonymi w czasie**, **testy ABCD** i **prawdziwe zadania maturalne CKE z kluczem odpowiedzi**.
Działa w przeglądarce na telefonie, tablecie i komputerze, można ją dodać do ekranu głównego i uczyć się **bez internetu**.

- czysty HTML, CSS i JavaScript — bez backendu, bez kosztów utrzymania,
- hosting na GitHub Pages,
- postępy zapisywane w przeglądarce (`localStorage`),
- treści w plikach JSON: przedmiot → dział → poddział → fiszki i pytania.

## Treści — Wiedza o społeczeństwie (matura rozszerzona)

| Dział | Poddziały | Fiszki | Pytania ABCD |
|---|---|---|---|
| Człowiek i społeczeństwo | 8 | 1075 | 74 |
| Społeczeństwo obywatelskie i partycypacja | 4 | 418 | 32 |
| Państwo, ideologie i rywalizacja o władzę | 5 | 497 | 43 |
| Ustrój Rzeczypospolitej Polskiej | 10 | 998 | 101 |
| Systemy polityczne państw | 6 | 510 | 60 |
| Prawo w Rzeczypospolitej Polskiej | 8 | 1017 | 72 |
| Prawa człowieka i ich ochrona | 3 | 331 | 33 |
| Stosunki międzynarodowe | 6 | 605 | 56 |
| Integracja europejska | 3 | 389 | 44 |
| **Razem** | **53** | **5840** | **515** |

**Zadania maturalne:** 9 arkuszy CKE: maj i czerwiec 2023, maj i czerwiec 2024, maj i czerwiec 2025, próbna matura CKE ze stycznia 2026 oraz maj i czerwiec 2026 (formuła 2023; od 2026 r. arkusz ma 50 pkt i jedno zadanie rozszerzonej odpowiedzi za 7 pkt) — 381 zadań (509 pkt) z materiałami źródłowymi, poleceniami, przykładowymi odpowiedziami i zasadami oceniania. Każde zadanie jest przypisane do działów na podstawie wymagań egzaminacyjnych podanych przez CKE.

**Bank zadań autorskich IndexLab:** 142 wiązki (368 zadań, 457 pkt) we wszystkich działach — zadania krótkie (prawda/fałsz, rozstrzygnij i uzasadnij, przyporządkuj, porównaj, argumenty), pisma za 5 pkt (prywatny akt oskarżenia, petycja, odwołanie, skarga do WSA, wniosek o informację publiczną, wniosek do RPO, wystąpienia publiczne) i wypracowania za 7 pkt. Materiały zawierają wykresy, tabele oraz opisy rysunków satyrycznych, plakatów i map. Zadania i dane oznaczone jako „przykładowe” są autorskie i służą wyłącznie ćwiczeniu.

Podział na działy wynika z wymagań egzaminacyjnych (podstawy programowej). Najwięcej punktów w arkuszach 2023–2024 przypadało na: prawo w RP, organy władzy w RP, człowieka i społeczeństwo, systemy polityczne państw, ład międzynarodowy i społeczeństwo obywatelskie.

Każda fiszka i każde pytanie ma pole `zrodlo` — numer artykułu aktu prawnego (np. „Konstytucja RP, art. 104”, „Kodeks cywilny, art. 158”) albo dział podstawy programowej. Błędy można zgłaszać przyciskiem „Zgłoś błąd”.

## Funkcje

| Ekran | Co robi |
|---|---|
| **Logowanie i przedmiot** | Na start ekran „Kto się uczy?” (profile na urządzeniu lub logowanie e-mailem), po zalogowaniu wybór przedmiotu — ikona przedmiotu w lewym górnym rogu pozwala go zmienić. |
| **Aktualności** | „Kto jest kim” i oś wydarzeń 2025–2026 (stan na 10 X 2026 r., na podstawie tematu 18 kursu IndexLab), z wyszukiwarką obsługującą skróty (RPO, SN, TK…). Dane: `przedmioty/wos/aktualnosci.json`. |
| **Dziś** (pierwsza zakładka) | Cel dnia (liczba odpowiedzi), seria dni nauki, przycisk „Kontynuuj”, lista „Na dziś” i **ścieżka nauki** — kolejne poddziały jako punkty na trasie, z postępem opanowania i liczbą powtórek. |
| **Lekcja** | 12 mieszanych ćwiczeń: wybór odpowiedzi, prawda/fałsz, dopasuj pary, wpisz odpowiedź (z tolerancją literówek i polskich znaków), pytania ABCD. 5 serc, seria poprawnych odpowiedzi, błędne ćwiczenia wracają na koniec, podsumowanie z XP, celnością i czasem. |
| **Dział / poddział** | Postęp, liczba powtórek i nowych fiszek, przyciski: fiszki, test, zadania maturalne z działu, przegląd treści. Naukę można prowadzić dla całego działu albo pojedynczego poddziału. |
| **Fiszki** | Pytanie z przodu, odpowiedź po dotknięciu. Oceny **Nie wiem / Trudne / Umiem**. Powtórki według systemu Leitnera. Tryb „trening swobodny” — 50 losowych fiszek bez wpływu na harmonogram. |
| **Test** | 10 losowych pytań ABCD (kolejność odpowiedzi też losowa), od razu informacja o poprawności z wyjaśnieniem i źródłem, na końcu wynik procentowy i lista błędów. |
| **Matura** | Próbne matury na czas (180 min, ok. 50 pkt, struktura jak w arkuszach CKE od 2026 r.): 12 ponumerowanych i losowe, z samooceną i wynikiem według działów. Trening zadań autorskich według działów. Arkusze CKE i zadania według działów — materiał źródłowy, polecenie, miejsce na odpowiedź, klucz z zasadami oceniania i samoocena punktowa. |
| **Błędy do poprawy** | Pomyłki z lekcji i testów zbierają się na liście; specjalna lekcja wraca do nich, a poprawna odpowiedź usuwa błąd z listy. |
| **Szukaj** | Wyszukiwarka po wszystkich fiszkach (bez polskich znaków i wielkości liter), z linkiem do poddziału. |
| **Statystyki** | Poziom i łączne XP, XP z ostatnich 7 dni, 14 odznak z postępem, opanowane i poznane fiszki, seria dni nauki, ostatnie 14 dni, wynik zadań maturalnych, opanowanie działów, ostatnie testy. |
| **Ustawienia** | Motyw jasny / ciemny / systemowy, dzienny cel XP (10/20/30/50), dźwięki, liczba nowych fiszek dziennie (10/20/30/50), instalacja aplikacji, kopia postępów, zerowanie postępów. |
| **Zgłoś błąd** | Przy każdej fiszce, pytaniu i zadaniu. Otwiera e-mail do `roc7et@gmail.com` z pełną treścią. |

Skróty klawiszowe: **spacja** odwraca fiszkę, **1 / 2 / 3** to oceny, w teście **A–D** lub **1–4** wybiera odpowiedź, **Enter** przechodzi dalej, **←/→** przełącza zadania maturalne, **Esc** kończy sesję.

### Jak działają powtórki (system Leitnera)

| Pudełko | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Następna powtórka za | 1 dzień | 2 dni | 4 dni | 8 dni | 16 dni | 32 dni |

- **Nie wiem** — fiszka wraca do pudełka 1 i pojawia się jeszcze w tej samej sesji.
- **Trudne** — fiszka nie awansuje (z pudełka 3 lub wyższego spada o jedno) i wraca jutro.
- **Umiem** — fiszka przechodzi do wyższego pudełka.

Fiszka jest **opanowana** od pudełka 4. Nowe fiszki dochodzą w dziennym limicie na przedmiot (domyślnie 20 — zmiana w Ustawieniach), powtórki są bez limitu. Parametry: `js/srs.js`.

## Druga aplikacja: IndexLab Kursy

Z tego samego kodu powstaje `kursy.indexlab.pl` (kursy olimpijskie, na start OWoPC): `node narzedzia/zbuduj-aplikacje.mjs kursy` → `_kursy/`. Treści kursów są tylko w Supabase (`kurs_tresci`, Storage `kursy`), nie w repozytorium. Opis: `docs/27-aplikacja-kursy.md`.

## Struktura projektu

```
index.html, manifest.webmanifest, sw.js    strona, PWA, działanie offline
css/style.css                              wygląd
js/app.js  js/srs.js  js/store.js  js/data.js
ikony/                                     ikony aplikacji
przedmioty/
  index.json                               lista przedmiotów (budowana automatycznie)
  wos.json                                 przedmiot WOS — lista działów i arkuszy
  wos/<dział>.json                         działy z poddziałami, fiszkami i pytaniami
  wos/arkusze/<arkusz>.json                zadania maturalne
narzedzia/zbuduj-indeks.mjs                sprawdza treści i buduje przedmioty/index.json
(w prywatnym repo kolumb-tresci) dopisz-z-tekstu.py, zbuduj-*.py, nowy-przedmiot.mjs — zob. docs/28-tresci-prywatne.md
.github/workflows/pages.yml                automatyczne wdrożenie na GitHub Pages
```

## Konta użytkowników

IndexLab ma **profile** (każdy uczeń na wspólnym urządzeniu ma swoje postępy, serię i odznaki — zakładka *Profil*) oraz opcjonalne **konta w chmurze**: logowanie e-mailem i hasłem, dzięki któremu postępy są te same na telefonie i komputerze. Po zalogowaniu postępy z urządzenia i z konta są **scalane** (nic nie ginie), a później zmiany wysyłają się automatycznie.

Konta wymagają bezpłatnego projektu [Supabase](https://supabase.com) — strona na GitHub Pages nie ma własnego serwera:

1. Załóż projekt w Supabase.
2. W *SQL Editor* uruchom:

```sql
create table postepy (
  user_id uuid primary key references auth.users on delete cascade,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table postepy enable row level security;
create policy "własne postępy" on postepy
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);
```

3. W *Authentication → URL Configuration* ustaw *Site URL* na adres aplikacji (np. `https://devrocketyy.github.io/kolumb/`). Jeśli nie chcesz wymagać potwierdzenia e-maila, wyłącz *Confirm email* w *Authentication → Providers → Email*.
4. W *Project Settings → API* skopiuj **Project URL** i klucz **anon public** do pliku `js/config.js` i wypchnij zmianę.

Klucz *anon* jest publiczny z założenia — każdy uczeń widzi i zmienia wyłącznie własny wiersz dzięki regule RLS. Bez konfiguracji aplikacja działa jak dotąd: postępy są na urządzeniu, a w zakładce *Profil* widać informację, że konta nie są jeszcze włączone.

## Płatny dostęp (subskrypcja)

Model: **pierwszy dział każdego przedmiotu, najnowszy arkusz CKE i aktualności są za darmo**, a pełny kurs odblokowuje:

- **subskrypcja miesięczna** (Stripe, karta / Apple Pay / Google Pay, odnawiana automatycznie, anulowanie w panelu klienta),
- **dostęp „do matury”** — jednorazowa płatność (Stripe: BLIK, Przelewy24, karta) ważna do daty `DOSTEP_MATURA_DO`,
- **kod dostępu** — np. sprzedawany na Naffy; uczeń wpisuje go w aplikacji (*Profil → IndexLab Premium*).

Dostęp jest przypisany do **konta e-mail** (działa na każdym urządzeniu). Bez włączenia (`PREMIUM.wlaczone = false` w `js/config.js`) aplikacja działa jak dotąd — wszystko za darmo z plików.

Jak to chroni treści: w trybie premium aplikacja nie czyta plików z `przedmioty/`, tylko tabelę `tresci` w Supabase. Reguła RLS wydaje pliki płatne wyłącznie kontom z aktywnym wierszem w tabeli `dostep`, a ten wiersz może zapisać tylko webhook Stripe (klucz serwisowy) albo funkcja `wykorzystaj_kod`.

Uruchomienie:

1. Supabase → *SQL Editor* → uruchom `supabase/migrations/001_dostep.sql` (tworzy też tabelę `postepy`).
2. Wgraj treści: `SUPABASE_URL=… SUPABASE_SERVICE_ROLE_KEY=… node narzedzia/wgraj-tresci.mjs` (podgląd: `--sprawdz`; listę darmowych działów zmienisz w `DEMO` na początku skryptu). Uruchamiaj po każdej zmianie treści.
3. Supabase → *SQL Editor* → uruchom `supabase/migrations/004_dostep_przedmioty.sql` (dostęp osobno na każdy przedmiot).
   Stripe → utwórz 6 cen (każda jako osobny „Price” — może być w jednym produkcie „IndexLab”) i włącz BLIK oraz Przelewy24:
   - jednorazowe „do matury”: 1 przedmiot (179 zł), 2 przedmioty (289 zł), 3 i więcej — „wszystko” (369 zł);
   - cykliczne miesięczne: 1 przedmiot (35 zł), 2 przedmioty (55 zł), 3 i więcej — „wszystko” (70 zł).
   Chemia i geografia: uruchom też `supabase/migrations/006_chemia.sql` i `supabase/migrations/007_geografia.sql`.
   Kwoty do wyświetlenia w aplikacji są w `js/config.js` → `PREMIUM.cennik` (muszą zgadzać się ze Stripe).
4. Funkcje (wymaga [Supabase CLI](https://supabase.com/docs/guides/cli)):

```bash
supabase secrets set STRIPE_SECRET_KEY=sk_live_… STRIPE_WEBHOOK_SECRET=whsec_… \
  STRIPE_PRICE_MATURA_1=price_… STRIPE_PRICE_MATURA_2=price_… STRIPE_PRICE_MATURA_3=price_… \
  STRIPE_PRICE_MIESIAC_1=price_… STRIPE_PRICE_MIESIAC_2=price_… STRIPE_PRICE_MIESIAC_3=price_… \
  APP_URL=https://app.indexlab.pl/ DOSTEP_MATURA_DO=2027-05-31
supabase functions deploy checkout portal stripe-webhook
```

5. Stripe → *Developers → Webhooks* → adres `https://<projekt>.supabase.co/functions/v1/stripe-webhook`, zdarzenia: `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `invoice.paid`, `customer.subscription.updated`, `customer.subscription.deleted`. Włącz też *Customer portal* (*Settings → Billing → Customer portal*).
5a. Ocenianie AI odpowiedzi otwartych: uruchom migracje `supabase/migrations/008_ocena_ai.sql`, `009_ocena_ai_limity.sql`, `010_ocena_ai_pamiec.sql` i `011_ocena_ai_koszty.sql`, dodaj sekret `ANTHROPIC_API_KEY` (Supabase → Edge Functions → Secrets; nigdy w kodzie) i wdroż funkcję: `supabase functions deploy ocen` (albo wklej `supabase/do-przegladarki/ocen.ts` w edytorze funkcji pod nazwą `ocen`). Zadania za 1–2 pkt ocenia `claude-haiku-5-5`, za 3+ pkt `claude-sonnet-5-5`; gdy Haiku zgłosi „niepewne”, ocenę powtarza Sonnet (eskalacja). Zadania zamknięte (`abcd`, `pf`) nie mają przycisku AI. Zużycie i budżet AI widać w panelu właściciela (karta „Zużycie AI”), koszt liczony z tokenów zapisanych przy ocenach. Limity (wspólne na konto): bez dostępu 3 oceny zadań łącznie i bez matur AI; 1 przedmiot — 12 ocen zadań tygodniowo i 1 próbna matura AI miesięcznie; 2 przedmioty — 18 i 2; 3+ lub pełny dostęp — 20 i 3 (liczone na najgorszy przypadek: każda ocena na Sonnecie, ok. 11 gr; matura ok. 2,75 zł). Wszystko zmienisz sekretami: `OCENA_MODEL_PROSTE`, `OCENA_MODEL_TRUDNE`, `OCENA_PROG_PKT`, `OCENA_TRUDNE_PRZEDMIOTY` (np. `historia,wos`), `OCENA_EFFORT` (`low`), `OCENA_LIMITY` (JSON — opis w nagłówku funkcji). Ustaw też miesięczny limit wydatków w console.anthropic.com. Przycisk wyłącza `AI.ocena = false` w `js/config.js`.
6. Kody: `SUPABASE_URL=… SUPABASE_SERVICE_ROLE_KEY=… node narzedzia/kody.mjs --ile 100 --do 2027-05-31 --partia naffy` — powstaje plik CSV z kodami do wgrania w sklepie (nie dodawaj go do repozytorium).
7. W `js/config.js` ustaw `PREMIUM.wlaczone = true`, ceny do wyświetlenia i ewentualnie `sklepKodow`.
8. **Usuń płatne treści z publicznej strony** — pliki w `przedmioty/` (poza spisem) nie mogą być publicznie dostępne: przenieś treści do prywatnego repozytorium albo ustaw repozytorium jako prywatne i publikuj stronę bez katalogu `przedmioty/`. Inaczej każdy pobierze je z GitHuba z pominięciem płatności.

Klucze `service_role` i `sk_…` podawaj tylko w zmiennych środowiskowych i w `supabase secrets` — nigdy w repozytorium.

## Jak dodać nowy przedmiot

**Najszybciej — generator szkieletu** (np. historia, filozofia):

```bash
node narzedzia/nowy-przedmiot.mjs historia "Historia" HIS "starozytnosc:Starożytność" "sredniowiecze:Średniowiecze"
```

Tworzy `przedmioty/historia.json` i pliki działów w `przedmioty/historia/` z przykładową fiszką i pytaniem. Kurs ma pole `"szkic": true` — walidator go sprawdza, ale uczniowie go nie widzą. Gdy treści są gotowe, usuń to pole i uruchom `node narzedzia/zbuduj-indeks.mjs`. Ekran wyboru kursów, nawigacja, lekcje, testy i próbne matury działają dla każdego przedmiotu bez zmian w kodzie; zakładka Aktualności pojawia się tylko, gdy przedmiot ma pole `"aktualnosci"`. Ikonę kursu dodaje się w `SUBJECT_ICONS` w `js/app.js` (historia i filozofia już ją mają; inne dostają skrót literowy).

Opis ręczny:

1. Utwórz plik `przedmioty/<id>.json`, np. `przedmioty/historia.json`. Najprostsza wersja — wszystko w jednym pliku:

```json
{
  "id": "historia",
  "nazwa": "Historia",
  "skrot": "HIS",
  "ikona": "🏛️",
  "opis": "Matura rozszerzona.",
  "dzialy": [
    {
      "id": "polska-piastow",
      "nazwa": "Polska Piastów",
      "poddzialy": [
        {
          "id": "his-mieszko",
          "nazwa": "Państwo Mieszka I",
          "fiszki": [
            { "id": "f001", "przod": "W którym roku odbył się chrzest Mieszka I?", "tyl": "W 966 roku.", "zrodlo": "Podręcznik, rozdz. 1" }
          ],
          "pytania": [
            {
              "id": "p01",
              "pytanie": "Kto został pierwszym królem Polski?",
              "odpowiedzi": ["Mieszko I", "Bolesław Chrobry", "Mieszko II", "Kazimierz Odnowiciel"],
              "poprawna": "B",
              "wyjasnienie": "Bolesław Chrobry koronował się w 1025 roku.",
              "zrodlo": "Podręcznik, rozdz. 2"
            }
          ]
        }
      ]
    }
  ]
}
```

2. Zapisz zmiany w gałęzi `main` (commit + push). Przy wdrożeniu przez GitHub Actions lista `przedmioty/index.json` zbuduje się **sama**.

Przy dużym przedmiocie każdy dział warto trzymać w osobnym pliku (telefon ładuje mniejsze pliki szybciej). W pliku przedmiotu wpisujesz wtedy tylko odnośnik:

```json
"dzialy": [
  { "id": "polska-piastow", "plik": "historia/polska-piastow.json" }
]
```

a plik `przedmioty/historia/polska-piastow.json` zawiera `id`, `nazwa`, `opis` i `poddzialy`. Tak zbudowany jest WOS.

> Bez GitHub Actions (opcja „Deploy from a branch”) albo lokalnie zaktualizuj listę przedmiotów poleceniem `node narzedzia/zbuduj-indeks.mjs`.

### Jak dodać nowy dział lub poddział

- **Dział** — dopisz obiekt do listy `"dzialy"` w pliku przedmiotu (inline albo z polem `"plik"`).
- **Poddział** — dopisz obiekt do listy `"poddzialy"` działu.
- Dział może też mieć `fiszki` i `pytania` bezpośrednio, bez poddziałów — aplikacja potraktuje go jak jeden poddział.

### Zasady pól

| Element | Pola |
|---|---|
| Przedmiot | `id`, `nazwa`, `skrot`, `ikona`, `opis`, `dzialy`, `arkusze` (opcjonalnie) |
| Dział | `id`, `nazwa`, `opis`, `poddzialy` albo `fiszki`/`pytania`, albo `plik` |
| Poddział | `id` (unikalne w całym przedmiocie), `nazwa`, `opis`, `fiszki`, `pytania` |
| Fiszka | `id`, `przod`, `tyl`, `zrodlo` |
| Pytanie ABCD | `id`, `pytanie`, `odpowiedzi` (dokładnie 4), `poprawna` (`"A"`–`"D"`), `wyjasnienie`, `zrodlo` |

`id` działów i poddziałów: małe litery a–z, cyfry i myślniki. **Nie zmieniaj `id`** po publikacji — po nich aplikacja pamięta postępy. Treść fiszek możesz poprawiać dowolnie.

### Szybkie dopisywanie fiszek z pliku tekstowego

Zamiast pisać JSON ręcznie, możesz przygotować plik tekstowy:

```
# prawo | Prawo w Rzeczypospolitej Polskiej | opis działu
## prawo-karne | Prawo karne i wykroczeń | opis poddziału
Q Od ilu lat odpowiada się karnie? :: Co do zasady od 17 lat. :: KK 10
T zbrodnia :: Czyn zagrożony karą co najmniej 3 lat pozbawienia wolności. :: KK 7 § 2
P Monteskiusz :: Autor „O duchu praw”, trójpodział władzy. :: PP ZR V
? Zbrodnią jest czyn zagrożony karą od: :: *3 lat :: 1 roku :: 5 lat :: 8 lat :: Wyjaśnienie. :: KK 7 § 2
```

- `Q` — zwykła fiszka; `T` — pojęcie (powstają 2 fiszki: pojęcie → definicja i definicja → pojęcie); `P` — postać (2 fiszki); `?` — pytanie ABCD (poprawna odpowiedź z `*`).
- Źródła można skracać: `K 104` → „Konstytucja RP, art. 104”, `KC`, `KK`, `KP`, `KRO`, `KPA`, `KPK`, `KPC`, `KW`, `TUE`, `TFUE`, `KNZ`, `EKPC`, `PP ZR VIII` (podstawa programowa) i inne (lista w skrypcie).

```bash
python3 narzedzia/dopisz-z-tekstu.py wos moje-fiszki.txt
```

Skrypt tylko **dopisuje** — niczego nie usuwa, a fiszki o tym samym przodzie aktualizuje (zachowując `id` i postępy).

### Zadania maturalne (arkusze)

W pliku przedmiotu: `"arkusze": [{ "id": "2023-maj", "plik": "wos/arkusze/2023-maj.json" }]`. Arkusz składa się z wiązek (`wiazki`): `nr`, `tytul`, `material`, `uwaga` oraz `zadania` z polami `nr`, `punkty`, `polecenie`, `odpowiedz`, `zasady`, `dzialy` (lista `id` działów).

### Bank zadań autorskich

Wiązki pisze się w prostym formacie tekstowym i zamienia na JSON:

```bash
python3 narzedzia/zbuduj-bank.py wos moje-zadania.txt
```

```text
@W g001 | polityka | Frekwencja w wyborach — wykres
@M
[[linia: Frekwencja w wyborach do Sejmu | %]]
# | 2015 | 2019 | 2023
Frekwencja | 50,9 | 61,7 | 74,4
[[/]]
@R Na podstawie danych PKW.
@Z wyjasnij | 1
@P
Sformułuj wniosek dotyczący zmian frekwencji.
@O
Frekwencja systematycznie rosła.
```

Typy zadań (`@Z typ | punkty`): `pf`, `abcd`, `przyporzadkuj`, `rozstrzygnij`, `argument`, `podaj`, `wyjasnij`, `porownaj`, `pismo`, `wypracowanie`. Pole `@S` (zasady oceniania) jest opcjonalne. Bloki w materiale:

| Blok | Zawartość |
|---|---|
| `[[wykres: tytuł \| jednostka]]` | wykres słupkowy; wiersze `etykieta \| wartość [\| wartość…]`, opcjonalny nagłówek `# \| seria 1 \| seria 2` |
| `[[linia: tytuł \| jednostka]]` | wykres liniowy; nagłówek `# \| x1 \| x2 …`, potem wiersze serii |
| `[[tabela: tytuł]]` | tabela; pierwszy wiersz to nagłówek, kolumny rozdzielone `\|` |
| `[[rysunek: tytuł]]`, `[[mapa: tytuł]]` | opis rysunku satyrycznego, plakatu lub mapy |

Każdy blok kończy się wierszem `[[/]]`.

### Sprawdzanie treści

```bash
node narzedzia/zbuduj-indeks.mjs
```

Skrypt wykrywa błędy (zły JSON, brak pól, powtórzone `id`, brak 4 odpowiedzi, zła litera w `poprawna`, brak pliku działu) i ostrzega o brakującym `zrodlo` lub `wyjasnienie`. To samo sprawdzenie wykonuje się przy każdym wdrożeniu — jeśli treść ma błąd, nowa wersja się nie opublikuje.

## Jak włączyć GitHub Pages

1. Repozytorium na GitHubie → **Settings** → **Pages**.
2. W sekcji **Build and deployment** ustaw **Source: GitHub Actions**.
3. Zrób push do `main` (albo **Actions** → „Wdrożenie na GitHub Pages” → **Run workflow**).
4. Po minucie–dwóch strona będzie pod adresem `https://<twoja-nazwa>.github.io/kolumb/`.

Każdy push do `main` publikuje nową wersję; zainstalowana aplikacja pokaże komunikat „Dostępna nowa wersja”.

## Instalacja na telefonie i tablecie

- **Android (Chrome):** przycisk „Zainstaluj” w aplikacji albo menu ⋮ → **Zainstaluj aplikację**.
- **iPhone / iPad (Safari):** **Udostępnij** → **Do ekranu początkowego**.

Po pierwszym otwarciu wszystkie treści są zapisywane w pamięci urządzenia — nauka działa w trybie samolotowym.

## Uruchomienie lokalne

```bash
python3 -m http.server 8000
```

Następnie otwórz `http://localhost:8000`.

## Postępy i prywatność

Postępy są zapisane wyłącznie w przeglądarce na danym urządzeniu — nic nie jest wysyłane na serwer. W **Ustawieniach** można pobrać kopię i wczytać ją na innym urządzeniu.

## Źródła zadań

Zadania maturalne pochodzą z arkuszy egzaminacyjnych i zasad oceniania Centralnej Komisji Egzaminacyjnej (cke.gov.pl). Materiały graficzne (rysunki, wykresy, mapy) nie są w aplikacji odtwarzane — przy takich zadaniach jest odpowiednia uwaga i odesłanie do oryginalnego arkusza.
