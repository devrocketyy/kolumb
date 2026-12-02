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
| `ebook/` | **tu wgraj PDF** `Najlepsze_Olimpiady_2026-2027_IndexLab.pdf` (z Dysku, folder INDEXLAB) |
| `fonty/` | Inter i Inter Tight (licencja OFL) |

## Zanim strona pójdzie na produkcję

1. Wgraj PDF e-booka do `strona/ebook/` pod dokładnie tą nazwą. Bez niego przycisk „Pobierz” zwraca błąd 404.
2. Ustal ceny: strona pokazuje 35 / 55 / 70 zł miesięcznie i 179 / 289 / 369 zł do matury (jak `js/config.js`). Regulamin ma 69 zł, więc trzeba wybrać jedną kwotę. Ceny są w `strona.js` (`CENY`).
3. Liczby treści (`#nums` w `index.html` i obiekt `S` w `strona.js`) są ze stanu z 25.11.2026 (docs/16). Zaktualizuj je, zwłaszcza chemię.
4. Usuń `<meta name="robots" content="noindex">` z `index.html`, gdy aplikacja wyjdzie z trybu prywatnego.
5. Kurs OWoPC ma na razie przycisk „Zapytaj o dostęp” (e-mail), bo zakup kursów przez Stripe nie jest jeszcze zbudowany.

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
