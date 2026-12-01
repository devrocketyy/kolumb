# Wdrożenie oceny AI — krok po kroku (dla każdego)

Stan na 1.12.2026. Wszystko, co zrobił Claude, jest na gałęzi `claude/practical-turing-ez567o`. **Nic z tego nie działa jeszcze na stronie**, dopóki nie zrobisz kroków poniżej.

## Najpierw: o co chodzi (obrazek)

Wyobraź sobie szkołę:
- **Strona (aplikacja)** to klasa, w której siedzi uczeń.
- **Supabase** to nauczycielskie biuro za ścianą. Tam leży „pan sprawdzający” — funkcja `ocen`.
- **Anthropic (Claude)** to mądry egzaminator, do którego biuro dzwoni, gdy trzeba sprawdzić odpowiedź.
- **Klucz API** to numer telefonu do egzaminatora. Każdy rozmowa kosztuje grosze. Klucza nigdy nikomu nie pokazujesz.

Masz **dwa klucze** (to widać na Twoim zrzucie ekranu z console.anthropic.com):

| Klucz | Do czego | Wygasa |
|---|---|---|
| `indexlab-test-3` | Tylko do **moich testów** (Claude w tej sesji). Ma go „środowisko apliakcja”. Nie wolno go wkładać do aplikacji. | 28.12.2026 |
| `IndexLab-Produkcja` (konto usługi `indexlab-ocen`) | Do **prawdziwej aplikacji**. Leży w Supabase jako sekret `ANTHROPIC_API_KEY`. | 1.12.2027 |

Test: kolumna „Cost” przy kluczu produkcyjnym ma teraz „—” (czyli jeszcze nic nie kosztował). Gdy uczeń kliknie ocenę w aplikacji, koszt powinien pojawić się **przy produkcyjnym**, a nie przy testowym. Jeśli rośnie przy testowym — w Supabase jest wpisany zły klucz (patrz krok 3).

---

## KROK 1 — Dodaj nowe „szufladki” w bazie (migracja 011)

1. Wejdź na **supabase.com** i zaloguj się. Wybierz swój projekt IndexLab.
2. W menu po lewej kliknij **SQL Editor**.
3. Kliknij **New query** (nowe zapytanie).
4. Na GitHubie otwórz plik `supabase/migrations/011_ocena_ai_koszty.sql` (repozytorium → gałąź `claude/practical-turing-ez567o`). Kliknij **Raw**, zaznacz wszystko (Ctrl+A), skopiuj (Ctrl+C).
5. Wklej do okienka w Supabase (Ctrl+V).
6. Kliknij zielony **Run**.
7. Powinno być napisane „Success”. **Jeśli kliknąłeś dwa razy — nic się nie psuje**, skrypt można uruchamiać wiele razy.
8. Sprawdzenie: lewe menu **Table Editor** → tabela `ocena_ai` → powinny być nowe kolumny: `tokeny_wej`, `tokeny_wyj`, `koszt_usd`, `eskalacja`, `niepewne`.

## KROK 2 — Wymień „pana sprawdzającego” na nowego (funkcja `ocen`)

1. W Supabase kliknij **Edge Functions** (lewe menu).
2. Kliknij funkcję **ocen**.
3. Otwórz edytor kodu (przycisk **Code** albo **Edit function**).
4. Na GitHubie otwórz `supabase/do-przegladarki/ocen.ts` → **Raw** → Ctrl+A → Ctrl+C.
5. W edytorze Supabase zaznacz cały stary kod (Ctrl+A), skasuj i wklej nowy (Ctrl+V).
6. Kliknij **Deploy** (wdróż). Poczekaj kilkadziesiąt sekund.
7. **Verify JWT ma zostać włączone** (przełącznik „ON”) — to zamek, żeby nikt z zewnątrz nie dzwonił do egzaminatora za Twoje pieniądze.

## KROK 3 — Sprawdź „sekrety” (hasła funkcji)

1. Supabase → **Edge Functions** → **Secrets** (albo „Manage secrets”).
2. Musi być wpis **`ANTHROPIC_API_KEY`**. Wartości nie zobaczysz (to dobrze). Jeśli nie masz pewności, czy to klucz produkcyjny: kliknij „edit”/dodaj ponownie i wklej klucz **`IndexLab-Produkcja`** (z console.anthropic.com → API keys; nowego klucza nie da się podejrzeć drugi raz, więc ew. utwórz nowy i usuń stary).
3. Jeśli jest wpis **`OCENA_PROG_PKT`** i ma wartość `2` — zmień na **`3`** albo skasuj wpis (wtedy działa domyślne 3).
4. Reszty (`OCENA_LIMITY`, `OCENA_MODEL_...`) **na razie nie ruszaj**.

## KROK 4 — Opublikuj stronę (GitHub)

Strona działa na GitHub Pages, czyli publikuje się sama, gdy zmiany trafią na gałąź `main`.

1. **Powiedz Claude: „scal do main”** (Claude to zrobi; gałąź jest już zgodna z `main`, bez konfliktów). Możesz też zrobić to sam na GitHubie przez Pull Request.
2. Na GitHubie wejdź w zakładkę **Actions**. Powinien ruszyć workflow „pages”. Poczekaj na **zielony ptaszek** (1–3 minuty).
3. Otwórz stronę. Naciśnij **Ctrl+Shift+R** (twarde odświeżenie). Jeśli widać starą wersję — zamknij kartę, otwórz ponownie (aplikacja zapamiętuje się w przeglądarce i odświeża po chwili).

## KROK 5 — Ustaw budżet w panelu właściciela

1. Zaloguj się na stronie na **konto właściciela** (to, które jest w tabeli `admini`).
2. Otwórz **Panel właściciela** (adres kończy się na `#/panel`).
3. Znajdź kartę **„Zużycie AI”**. Jeśli pisze „Brak danych — uruchom migrację 011” — wróć do kroku 1.
4. W polu „budżet miesięczny w zł” wpisz kwotę (np. **80**; Twój limit w Anthropic to ok. 25 USD ≈ 92 zł) i kliknij **Zapisz budżet**.

## KROK 6 — Sprawdź, czy działa (test na prawdziwej stronie)

Użyj zwykłego konta ucznia z dostępem do jakiegoś przedmiotu.

1. Wejdź w **Matura → arkusze** i wybierz zadanie **za 1 pkt**, otwarte (np. „podaj/wyjaśnij”).
2. Wpisz odpowiedź i kliknij **„Oceń moją odpowiedź (AI)”**. Powinien pojawić się wynik z punktami i uzasadnieniem. ✔ To zadziałał Haiku (tani).
3. Wejdź w zadanie **za 3 pkt** (np. chemia). Oceń. ✔ Tu ocenia Sonnet (droższy, ale mądrzejszy).
4. Wejdź w zadanie **zamknięte** (A/B/C/D albo prawda–fałsz). ✔ Przycisku AI **nie ma** — tak ma być.
5. Kliknij ocenę **drugi raz z tą samą odpowiedzią**. ✔ Wynik wraca od razu, bez zużycia limitu („zapisana”).
6. Wróć do **Panelu → Zużycie AI**: powinno być więcej niż 0 ocen i koszt większy niż 0 zł.
7. Wejdź w **console.anthropic.com → API keys**: koszt przy **`IndexLab-Produkcja`** powinien przestać być „—” (może pojawić się z opóźnieniem — czasem po kilkunastu minutach, czasem po godzinie).

## KROK 7 — Porównaj pieniądze (ważne!)

Po 10–20 ocenach:
1. Zapisz, ile pokazuje **panel** (Zużycie AI) i ile pokazuje **console** przy kluczu produkcyjnym.
2. Napisz mi obie liczby. Ceny w funkcji są **przybliżone**. Przy moich testach zauważyłem, że console pokazuje dla klucza testowego **1,72 USD**, a mój skrypt policzył ok. **4,6 USD** (to może być opóźnienie panelu Anthropic albo moje zawyżone ceny). Dzięki Twoim liczbom poprawię ceny.

## KROK 8 — Limity dla uczniów (zrób dopiero po 2–3 tygodniach)

Na start zostaw to, co jest (3 darmowe oceny, 12/18/20 tygodniowo). Gdy zobaczysz, że koszt jest mały, wejdź w Supabase → Edge Functions → Secrets → dodaj **`OCENA_LIMITY`** z wartością:

```
{"darmowe":5,"1":{"tydzien":30,"matury":1},"2":{"tydzien":45,"matury":2},"3":{"tydzien":60,"matury":3},"naMature":30}
```

(Jeśli po zapisaniu nic się nie zmienia, wdróż funkcję `ocen` jeszcze raz — krok 2.)

## KROK 9 — Zabezpiecz pieniądze

1. console.anthropic.com → **Settings → Limits**: miesięczny limit wydatków (25 USD) i alerty (10 i 18 USD) — **już ustawione**, tylko sprawdź.
2. **Auto-reload ma być wyłączony** (żeby konto samo się nie doładowywało).
3. Klucz **testowy** wygasa 28.12.2026. Po zakończeniu testów **usuń go** (`...` przy kluczu → Delete) i usuń zmienną `INDEXLAB_KLUCZ_TESTOWY` ze środowiska „apliakcja”.
4. **Nigdy nie wklejaj klucza na czacie ani na GitHubie.**

## KROK 10 — Pilotaż: sprawdź na prawdziwych uczniach

1. Zaproś 10–30 uczniów. Powiedz im: „Ocena AI jest orientacyjna — porównaj z kluczem”.
2. Poproś, żeby przy podejrzanej ocenie klikali **Zgłoś błąd** i dopisywali „ocena AI”. Zgłoszenia zobaczysz w **Panelu → Zgłoszenia błędów**.
3. Co tydzień: przejrzyj 20–30 ocen i zgłoszenia, potem napisz mi najciekawsze przypadki — zrobię z nich nowy zbiór testowy i sprawdzę, czy AI poprawnie je ocenia.
4. Poproś też nauczyciela o sprawdzenie ok. 150–200 moich „wzorcowych” ocen (są w `narzedzia/ocena-ai/zbior_*.py` i `przeglad-proba.md`). Mój zbiór testowy jest sztuczny, więc ludzka weryfikacja podniesie wiarygodność całego pomiaru.

## KROK 11 — Gdyby coś poszło źle

- **Chcesz wyłączyć AI od razu:** w Supabase → Secrets **skasuj** `ANTHROPIC_API_KEY` (funkcja powie „ocenianie nie jest skonfigurowane”) albo poproś mnie o zmianę `AI.ocena = false` w `js/config.js`.
- **Chcesz cofnąć funkcję `ocen` do starej wersji:** poproś mnie o „cofnij ocen” — wkleisz starą wersję z `main` z kroku 2.
- **Pieniądze rosną za szybko:** wejdź w Panel → Zużycie AI → „Najwięcej wydających” i console → Usage; zmniejsz limity (krok 8) lub wyłącz AI.

---

## Szybka lista „odhacz”

- [ ] 1. Migracja 011 w SQL Editor
- [ ] 2. Nowy kod funkcji `ocen` + Deploy (Verify JWT ON)
- [ ] 3. Sekrety: `ANTHROPIC_API_KEY` = klucz produkcyjny, `OCENA_PROG_PKT` = 3
- [ ] 4. Scalenie do `main`, zielony ptaszek w Actions, odświeżenie strony
- [ ] 5. Budżet w Panelu → Zużycie AI
- [ ] 6. Test: zadanie 1 pkt, 3 pkt, zamknięte, ta sama odpowiedź dwa razy
- [ ] 7. Porównanie kosztu: panel vs console
- [ ] 8. Limity (po 2–3 tygodniach)
- [ ] 9. Limity wydatków w Anthropic sprawdzone, klucz testowy do usunięcia po testach
- [ ] 10. Pilotaż z uczniami i weryfikacja wzorców przez nauczyciela
