# Integracja AI — stan prac (1.12.2026)

Notatka zbiorcza do czatu „Lista zadań integracji AI”. Plan całości: `docs/integracja-ai-lista.md`, szkolenie Haiku: `docs/ocena-ai-szkolenie.md`.

## Gdzie jest kod

- **`main`** — funkcja `ocen` (Haiku < 2 pkt, Sonnet ≥ 2 pkt), limity, „bez płacenia dwa razy” (migracja 010), przycisk „Oceń moją odpowiedź (AI)” przy zadaniach z arkuszy.
- **`claude/practical-turing-ez567o`** (12 commitów, NIE na `main`) — wszystko ze szkolenia Haiku: wspólna instrukcja `supabase/functions/_shared/ocena-instrukcja.ts` (wersje v2 i v3 z przykładami dla chemii), `narzedzia/ocena-ai/` (zbiór 154 odpowiedzi, `test.mjs`, raporty), poprawki klucza testowego `INDEXLAB_KLUCZ_TESTOWY`.
- **`claude/sharp-edison-dj5q65`** (6 commitów) — wcześniejszy etap tej samej pracy. `practical-turing` jest jego kontynuacją.

## Zrobione

**Kroki właściciela (28.11)** — wszystkie wykonane: migracje 008–010, konto API IndexLab (doładowanie $20, auto-reload wyłączony, limit $25/mies., alerty $10 i $18), klucz produkcyjny w sekretach Supabase, funkcja `ocen` wdrożona (Verify JWT włączone), klucz testowy w środowisku „apliakcja”.

**Zadanie 1** — `ocen` działa w aplikacji (biologia: Sonnet 2/2, Haiku 1/1 i 0/1 poprawnie, zapis w `ocena_ai`, licznik limitu działa).

**Zadanie 2** — „bez płacenia dwa razy” (identyczna odpowiedź → zapisany wynik, 0 zł).

**Zadanie 3 — szkolenie Haiku (w toku).** Wyniki na części roboczej (97 odpowiedzi):

| Przebieg | Zgodność | Poważne pomyłki | Koszt |
|---|---|---|---|
| Haiku, instrukcja v1 | 92,8% | 0% | 0,09 zł |
| Sonnet, instrukcja v1 | 96,9% | 0% | 1,78 zł |
| Haiku, instrukcja v2 | 93,8% | 0% | 0,11 zł |

Przedmioty (Haiku v2): biologia 100%, WOS 100%, geografia 94%, historia 88%, **chemia 82%**. Typ „oblicz”: 70–80% — najsłabsze miejsce. Instrukcja v3 (przykłady dla chemii) jest gotowa, ale **jeszcze nieprzetestowana**.

Dwa sporne wzorce (biologia czerwiec 2024 zad. 19.1, historia czerwiec 2026 zad. 22.2) wyłączone z testu do czasu sprawdzenia zasad CKE.

## Następne kroki (w tej kolejności)

1. Test chemii z instrukcją v3 — Haiku, część robocza (ok. 0,02 zł). **Czeka na zgodę właściciela.**
2. Pole „niepewne” → przekazanie do Sonneta; reguły CKE wprost w instrukcji (np. wynik bez obliczeń = 0).
3. Sprawdzian końcowy na części kontrolnej (Haiku + Sonnet, ok. 1,20 zł).
4. Wdrożenie: scalić `claude/practical-turing-ez567o` z `main`, podbić `WERSJA_INSTRUKCJI`, `node narzedzia/ocena-ai/przegladarka.mjs`, wkleić nowe `supabase/do-przegladarki/ocen.ts` w Supabase.
5. Decyzje właściciela: czy historia/WOS zawsze na Sonnecie, nowe limity (`OCENA_LIMITY`), czy wyłączyć przycisk AI przy zadaniach za 3+ pkt do czasu testów.
6. Dalej wg listy: Sesja dnia → Próbna matura AI → limity na ekranie Plany → licznik kosztów w panelu.

## Do pamiętania

- Klucz testowy wygasa ok. 28.12.2026 — po testach usuń go w console.anthropic.com i zmienną `INDEXLAB_KLUCZ_TESTOWY` ze środowiska „apliakcja”.
- Zmienna `ANTHROPIC_API_KEY` w środowisku sesji jest ignorowana — skrypt testu czyta `INDEXLAB_KLUCZ_TESTOWY`.
- W kluczach WOS (`odpowiedz`) są stopki skopiowane z PDF CKE — do wyczyszczenia.
- Arkusze `-f2015` (stara formuła) są w zbiorze testowym razem z nowymi — warto raportować je osobno.

## Prompt do wklejenia w nowej sesji (środowisko „apliakcja”)

```
Przeczytaj docs/integracja-ai-stan.md (na main), docs/integracja-ai-lista.md i docs/ocena-ai-szkolenie.md. Pracuj na gałęzi claude/practical-turing-ez567o (tam są narzedzia/ocena-ai i instrukcja v3). Klucz testowy jest w zmiennej INDEXLAB_KLUCZ_TESTOWY — nigdy go nie wypisuj. Zacznij od kroku 1 z sekcji „Następne kroki”: przed każdym płatnym przebiegiem podaj szacunek kosztu i poczekaj na moją zgodę. Rozmawiaj ze mną po polsku.
```
