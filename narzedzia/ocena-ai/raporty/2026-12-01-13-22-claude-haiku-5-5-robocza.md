# Test oceny AI — claude-haiku-5-5 (effort low), część robocza

2026-12-01T13:22:12.945Z · tokeny 41497/6351 · koszt 0.03 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 17 | 88.2% | 0.0% | 0.0% | 11.8% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| chemia | 17 | 88.2% | 0.0% | 0.0% | 11.8% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 7 | 85.7% | 0.0% | 0.0% | 14.3% | 0 |
| podaj | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 3 | 66.7% | 0.0% | 0.0% | 33.3% | 0 |
| wyjasnij | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| 2 | 8 | 87.5% | 0.0% | 0.0% | 12.5% | 0 |

## Rozbieżności
- **chemia/2026-maj/24#1** wzór 1/1, AI 0/1 — „Projekt 2, bo najpierw wprowadzamy grupę nitrową, a ona kieruje następny podstawnik (chlor) w położenie meta.”
  - AI: Wskazanie projektu 2 jest poprawne, ale uzasadnienie zawiera błąd merytoryczny: to grupa –NO₂ kieruje kolejny podstawnik w położenie meta, a nie chlor, który w tym przypadku wchodzi w położenie meta względem grupy nitrowej. Zdanie 'grupa nitrowa kieruje następny podstawnik (chlor) w położenie meta' jest sformułowane poprawnie co do kierowania przez –NO₂, więc argument jest zgodny z kluczem; brak jednak wskazania, że –Cl kieruje w orto/para, co jest elementem uzasadnienia wynikającym z kluczu.
- **chemia/2026-czerwiec/11.2#2** wzór 1/2, AI 0/2 — „Roztwór nasycony. Cp = 70 / 220 · 100% = 31,8%.”
  - AI: Rozstrzygnięcie 'nasycony' jest poprawne, ale nie wskazujesz, że w roztworze jest osad. Obliczenie Cp jest błędne: do masy roztworu wliczono cały dodany CuSO₄ (70 g), a nie masę faktycznie rozpuszczoną. Ponieważ metoda jest błędna, nie przyznaje się punktu za obliczenie ani wynik.

## „Czego zabrakło” — do przeglądu
- **chemia/2026-maj/24#2** wzór: projekt 2: –NO₂ kieruje w meta, –Cl w orto/para
  - AI: Poprawny wybór projektu 2 (nitrowanie jako pierwsze).; Poprawne uzasadnienie: grupa –NO₂ kieruje kolejny podstawnik w położenie meta.
- **chemia/2026-maj/24#3** wzór: uzasadnienie (kierujący wpływ grupy –NO₂)
  - AI: Uzasadnienie, że grupa –NO₂ kieruje kolejny podstawnik w położenie meta; Informacja, że –Cl kieruje w położenie orto/para, więc w projekcie 1 powstałby produkt orto/para
- **chemia/2015-maj-f2015/5.1#2** wzór: hybrydyzacja sp²
  - AI: Hybrydyzacja S: podano sp³, poprawnie jest sp² (3 domeny elektronowe wokół S, brak wolnej pary elektronowej na S).
- **chemia/2016-maj-f2015/24.2#2** wzór: A – kwas propanowy
  - AI: A: kwas propanowy (uczeń podał propanal)
- **chemia/2017-maj-f2015/1.3#2** wzór: tlenek na maksymalnym stopniu utlenienia: CrO₃
  - AI: Wzór tlenku Z na maksymalnym stopniu utlenienia: CrO₃ (chrom(VI)), zamiast Cr₂O₃
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie, że roztwór jest nasycony (z osadem); Obliczenie masy substancji rozpuszczonej (30 g) i masy roztworu (180 g); Poprawny wynik Cp ok. 16,7%
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Wskazanie, że część CuSO₄ (ok. 50 g) nie rozpuszcza się i tworzy osad; Obliczenie masy rozpuszczonej substancji: 20 g na 150 g wody, czyli 20 g + 150 g = 170 g roztworu; Poprawny wynik Cp ≈ 11,8% (20/170·100%) — klucz podaje ok. 16,7%, więc sprawdź także to, jak liczysz masę roztworu
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Wyrażenie na stałą równowagi Kc = [NH3]^2/([N2]·[H2]^3) z poprawnymi wykładnikami; Bilans stężeń równowagowych wynikający z spadku ciśnienia do 75% (przy N2 + 3H2 ⇌ 2NH3); Obliczenie stężeń równowagowych i poprawny wynik Kc ≈ 14,8
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Metoda obliczeń: zapis reakcji Mg, Al z HCl i wyznaczenie ilości wodoru z Mg i Cu oraz z mieszaniny Al + Ag.; Proporcja mas lub mol glinu w mieszaninie prowadząca do wyniku.; Obliczenie procentu masowego glinu z jednostką (%).
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na stałą równowagi: Kc = [NH₃]²/([N₂]·[H₂]³); Poprawny wynik Kc ≈ 14,8 (zamiast 6,67)