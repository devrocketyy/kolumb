# Strona główna indexlab.pl

Statyczna strona marki: sprzedaż aplikacji maturalnej, kursy olimpijskie i darmowy e-book. Bez frameworków i bez kroku budowania. Fonty są lokalne, a strona nie ma cookies ani narzędzi śledzących.

Tej strony nie publikuje `.github/workflows/pages.yml`, który wdraża tylko aplikację (`app.indexlab.pl`).

## Pliki

| Plik | Co to |
|---|---|
| `index.html` | cała strona; logo wklejone jako SVG z `ikony/logo/` |
| `styl.css` | wygląd: papier i czerń jak logo i okładki, kolory przedmiotów jak w aplikacji |
| `strona.js` | pokazy (fiszki na telefonie, quiz, podcast z pytaniem, ocena AI), cennik, spis e-booka |
| `img/` | logo, favicon, okładki e-booka (webp z Dysku) |
| `audio/podcast-probka.mp3` | 56 s z `podcast/mp3/biologia-01-czasowniki.mp3` (173–229,5 s), pytanie o erytrocyt |
| `ebook/` | pusty — repozytorium jest publiczne, więc PDF e-booka **nie trafia tutaj** (patrz „E-book na maila”) |
| `fonty/` | Inter i Inter Tight (licencja OFL) |

## Zanim strona pójdzie na produkcję

1. Strona ma tryb prywatny (skrypt na górze `index.html`, `PRYWATNA = true`): bez klucza widać tylko „Wkrótce”. Klucz jest ten sam co w aplikacji — wystarczy raz otworzyć `https://indexlab.pl/?klucz=TWÓJ_KLUCZ`. Przy premierze ustaw `PRYWATNA = false`.
   Uwaga: to blokada w przeglądarce, a kod strony jest w publicznym repozytorium — nie trzymaj tu niczego poufnego.
2. E-book: formularz „wyślij na maila” jest gotowy; włączenie po stronie Supabase opisuje `docs/24-ebook-na-maila.md`.
3. Ustal ceny: strona pokazuje 35 / 55 / 70 zł miesięcznie i 179 / 289 / 369 zł do matury (jak `js/config.js`). Regulamin ma 69 zł, więc trzeba wybrać jedną kwotę. Ceny są w `strona.js` (`CENY`).
4. Liczby treści (`#nums` w `index.html` i obiekt `S` w `strona.js`) policzone z plików przedmiotów 5.12.2026 — aktualizuj przy większych dodaniach.
5. Usuń `<meta name="robots" content="noindex">` z `index.html`, gdy aplikacja wyjdzie z trybu prywatnego.
6. Kurs OWoPC ma na razie przycisk „Zapytaj o dostęp” (e-mail), bo zakup kursów przez Stripe nie jest jeszcze zbudowany.

## Hosting (propozycja: Netlify, DNS już tam jest)

1. Netlify → Add new site → Import from GitHub → repozytorium `kolumb`.
2. Base directory: `strona`. Build command: puste. Publish directory: `strona`.
3. Domain management → dodaj `indexlab.pl` (i `www.indexlab.pl` z przekierowaniem).

## Zakup

Przyciski „Kup dostęp” prowadzą do `https://app.indexlab.pl/#/plany`. Logowanie, zgoda na utratę prawa odstąpienia i płatność Stripe zostają w aplikacji. Funkcje `checkout`, `portal` i `stripe-webhook` są bez zmian.

## Podgląd lokalny

```
cd strona && python3 -m http.server 8000
```

Fragment podcastu przeskakuje do odpowiedzi tylko na serwerze, który obsługuje zakresy (Netlify tak, `http.server` nie).

## Tymczasowa blokada hasłem (przed premierą)
`brama.js` zasłania stronę, dopóki ktoś nie poda hasła (właściciel je zna; w repo jest tylko skrót SHA-256).
Przeglądarka zapamiętuje dostęp. To blokada „dla ludzi”, nie zabezpieczenie — repo strony jest publiczne.
Wyłączenie przy premierze: usuń linię `<script src="brama.js"></script>` z `index.html`, `newsletter.html`
oraz `<script src="../brama.js"></script>` z `kalkulator/index.html`.
