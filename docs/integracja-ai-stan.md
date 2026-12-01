# Integracja AI — stan prac (1.12.2026, wieczór)

Notatka zbiorcza do czatu „Lista zadań integracji AI”. Plan całości: `docs/integracja-ai-lista.md`, szkolenie Haiku: `docs/ocena-ai-szkolenie.md`.

## Gdzie jest kod

- **`main`** — wersja produkcyjna sprzed Etapu 2: funkcja `ocen` (Haiku < 2 pkt, Sonnet ≥ 2 pkt), limity, „bez płacenia dwa razy”, przycisk AI przy zadaniach z arkuszy.
- **`claude/practical-turing-ez567o`** — całość szkolenia i Etapu 2 (NIE na `main`, po scaleniu z `main` bez konfliktów w kodzie): instrukcja v6, zbiory testowe, raporty, routing Haiku/Sonnet z eskalacją „niepewne”, zapis kosztów (migracja 011), karta „Zużycie AI” w panelu, ukrycie przycisku AI przy zadaniach zamkniętych.
- `claude/sharp-edison-dj5q65` — wcześniejszy etap, nieaktualny.

## Wyniki testów (instrukcja v6, Haiku, 423 odpowiedzi)

| | Wynik |
|---|---|
| Zgodność Haiku | 97,4% (0% poważnych pomyłek), koszt przebiegu 0,68 zł |
| Z routingiem (Sonnet dla 3+ pkt i „niepewne”, ok. 5% odpowiedzi) | 98,8% |
| Najsłabsze miejsca | zadania za 3 pkt (83%), „oblicz” (91,5%), geografia (94%), odpowiedzi częściowe za 2 pkt (zaniżanie) |

Próby, które NIE pomogły i zostały odrzucone: instrukcja v7 (przykłady dla 2+ pkt: 96,7%) oraz kryteria rozbite z góry dla zadań za 2 pkt (Haiku: 85,7% wobec 94,0% bazy). Produkcyjna wersja to **v6**.

Zbiór testowy jest syntetyczny (wzorce pisał Claude): ok. 425 odpowiedzi — arkusze CKE (robocza, kontrolna, świeży) i próbka z banku autorskiego. Wypracowania i zadania za 4+ pkt NIE były testowane.

## Do wdrożenia (kroki właściciela)

1. Supabase → SQL Editor: uruchom `supabase/migrations/011_ocena_ai_koszty.sql`.
2. Wklej nowy `supabase/do-przegladarki/ocen.ts` w funkcji `ocen` (albo `supabase functions deploy ocen`). Sekret `OCENA_PROG_PKT` ustaw na 3 (domyślnie w kodzie 3; jeśli masz ustawiony sekret 2 — zmień lub usuń).
3. Scal `claude/practical-turing-ez567o` z `main` (GitHub Pages wdroży aplikację).
4. W panelu właściciela (#/panel) wpisz budżet AI w zł i zrób kilka ocen na koncie testowym; porównaj koszt w karcie „Zużycie AI” z konsolą Anthropic (ceny w funkcji są przybliżone: Haiku 0,10/0,50 $, Sonnet 2/10 $ za 1M tokenów).
5. Limity (sekret `OCENA_LIMITY`) — propozycja po routingu: darmowe 5, 1 przedmiot 30/tydz., 2 przedmioty 45/tydz., wszystkie 60/tydz.; matury bez zmian. Zmieniać stopniowo po 2–3 tygodniach pilotażu.

## Następne kroki

- Pilotaż z prawdziwymi uczniami, przycisk „ocena AI się myli”, zbiór z odpowiedzi uczniów i powtórny test.
- Weryfikacja ok. 150–200 wzorców przez nauczyciela (szczególnie odpowiedzi częściowe za 2–3 pkt).
- Test wypracowań i zadań za 4+ pkt (do tego czasu Sonnet bez gwarancji, rozważyć oznaczenie „beta”).
- Opcjonalnie: limit dzienny w kodzie, drugi przebieg Haiku dla zadań za 2 pkt.
- Dalej wg listy: Sesja dnia → Próbna matura AI → limity na ekranie Plany.

## Do pamiętania

- Klucz testowy wygasa ok. 28.12.2026 — po testach usuń go w console.anthropic.com i zmienną `INDEXLAB_KLUCZ_TESTOWY` ze środowiska „apliakcja”.
- Zmienna `ANTHROPIC_API_KEY` w środowisku sesji jest ignorowana — skrypt testu czyta `INDEXLAB_KLUCZ_TESTOWY`.
- W kluczach WOS (`odpowiedz`) są stopki skopiowane z PDF CKE — do wyczyszczenia.
- Arkusze `-f2015` (stara formuła) są w zbiorze testowym razem z nowymi — warto raportować je osobno.

## Prompt do wklejenia w nowej sesji (środowisko „apliakcja”)

```
Przeczytaj docs/integracja-ai-stan.md (na main), docs/integracja-ai-lista.md i docs/ocena-ai-szkolenie.md. Pracuj na gałęzi claude/practical-turing-ez567o (tam są narzedzia/ocena-ai i instrukcja v6). Klucz testowy jest w zmiennej INDEXLAB_KLUCZ_TESTOWY — nigdy go nie wypisuj. Zacznij od sekcji „Następne kroki”: przed każdym płatnym przebiegiem podaj szacunek kosztu i poczekaj na moją zgodę. Rozmawiaj ze mną po polsku.
```
