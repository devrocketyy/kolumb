# IndexLab — lista rzeczy do zrobienia (stan 1.12.2026)

Kolejność orientacyjna. Odhaczaj ✅ po zrobieniu.

## Teraz

- ✅ **Podcast WOS** — wszystkie 63 scenariusze w formacie 2.0.
- ⬜ **Rozliczenia Google Cloud** — sprawdzić, czy opłaty (Text-to-Speech) schodzą z konta prawidłowo.
- ⬜ **Integracja AI** — prowadzona w czacie „Lista zadań integracji AI”. Stan: `docs/integracja-ai-stan.md`.

## Wkrótce

- ✅ **E-maile konta** — Resend + `mail.indexlab.pl` (DNS w Netlify), własne SMTP w Supabase, nowe szablony (`supabase/emaile/`). Do zrobienia przez właściciela: wgrać 3 pozostałe szablony i test rejestracji.
- ⬜ **Newsletter** (Resend: Audiences/Broadcasts) — osobna zgoda w aplikacji, synchronizacja z listą, poddomena `news.indexlab.pl`, zapis w Polityce prywatności.
- ⬜ **Poczta Zimbra na @indexlab.pl** — DNS jest w Netlify, brak rekordów MX; skrzynka prawdopodobnie nie odbiera poczty (decyzja: naprawić albo zrezygnować).
- ⬜ **Wygląd** — sprawdzić nowy widok na komputerze (boczny pasek, „Dziś” w dwóch kolumnach) i karta oceny AI z kryteriami ✓/✗.

- ⬜ **Poprawa schematów** we wszystkich przedmiotach — styl v2 (kolory z tokenów, jasny/ciemny, 360 px; narzedzia/biologia/styl_schematow.py) ma 3 próbki w biologii: komórka zwierzęca, fotosynteza (faza jasna + cykl Calvina), krwiobieg. Interaktywność (Ucz się z podświetlaniem struktur, Podpisz, Wpisz, Wskaż, adaptacyjna kolejność, Powtórz błędy) działa we wszystkich rysunkach; struktury oznacza `node narzedzia/oznacz-struktury.mjs` — **uruchomić ponownie po każdym zbuduj-*.py**. Do zrobienia: przerysowanie pozostałych rysunków w kolorowym stylu v2 (porcjami, zaczynając od anatomii). Uwaga: JSON-y wstawiać przez narzedzia/biologia/wstaw_schematy_v2.py — zbuduj-biologie.py nadpisuje treści dopisane ręcznie.
- ⬜ **Wydłużenie podcastów** do formatu 7–9 min (750–1000 słów, 5–6 pytań): historia 46–72 i WOS 2–63 (dziś zwykle 3–5 min, 3 pytania).
- ✅ **Podcast z geografii** — 50 scenariuszy w formacie 6–8 min, 6 pytań (powtórki 5–6 min); dział umiejętności maturalnych usunięty (docs/23); nagrania mp3 tylko po zgodzie.
- ⬜ **Nagrania mp3** — chemia 3–58, historia, WOS (tylko po zgodzie i szacunku kosztu).
- ⬜ **Dział „Jak zdobywać punkty na maturze”** — sprawdzić nową lekcję-poradnik na telefonie; ewentualnie dalsze zmiany treści (decyzja właściciela).
- ⬜ **Fiszki odwrotne „Rozpoznaj…”** w pozostałych działach — ok. 1900 z odpowiedzią na 3+ słowa; rozważyć usunięcie lub zamianę na ABCD.

## W przyszłości

- ⬜ **Geografia — ponowna analiza zakresu maturalnego** (wymagania egzaminacyjne 2027, arkusze CKE) i więcej zadań, które realnie mają szansę pojawić się na maturze.
- ⬜ Treści w najsłabszych poddziałach (kolejne porcje wg pomiaru).
- ⬜ Arkusze `-f2015` — oznaczyć w aplikacji jako „stara formuła”.
- ⬜ Wyczyścić stopki z PDF CKE w kluczach odpowiedzi WOS.
