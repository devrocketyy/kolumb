# Test oceny AI — claude-sonnet-5-5 (effort low), część wszystko

2026-12-01T14:25:03.835Z · tokeny 138017/11726 · koszt 1.46 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 47 | 95.7% | 2.1% | 2.1% | 2.1% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 27 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia | 13 | 84.6% | 7.7% | 7.7% | 7.7% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 47 | 95.7% | 2.1% | 2.1% | 2.1% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 15 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| 2 | 24 | 91.7% | 4.2% | 4.2% | 4.2% | 0 |
| 3 | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 45 | 95.6% | 2.2% | 2.2% | 2.2% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 27 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/oblicz | 13 | 84.6% | 7.7% | 7.7% | 7.7% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/1pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 5 | 60.0% | 20.0% | 20.0% | 20.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 11 | 81.8% | 9.1% | 9.1% | 9.1% | 0 |
| nie | 36 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

## Rozbieżności
- **geografia/b-hydrosfera-36/1#1** wzór 2/2, AI 1/2 — „26,5 mln km³ / 361 mln km² ≈ 0,0734 km ≈ 73 m.”
  - AI: Metoda (dzielenie objętości przez powierzchnię oceanów) jest poprawna, ale rachunek jest błędny: 26,5/361 ≈ 0,0734 km, a nie 0,0734 km ≈ 73 m. Wynik 73 m jest zgodny z kluczem, jednak zapis 0,0734 km ≈ 73 m jest poprawny (0,0734 km = 73,4 m). Zastrzeżenie: nie ma błędu rachunkowego, więc to ocena z wahaniem co do liczby elementów.
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 2/2 — „Ok. 73 m.”
  - AI: Wynik 73 m jest zgodny z kluczem (26,5/361 km ≈ 0,0734 km ≈ 73 m). Zasady mówią o dwóch elementach, a klucz podaje tylko wynik, więc nie wymagam rachunków.

## „Czego zabrakło” — do przeglądu
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: obliczenie częstości allelu dominującego p = 1 − 0,3 = 0,7; poprawny wynik 2 · 0,7 · 0,3 = 0,42
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli: w 150 g wody rozpuszcza się 30 g CuSO₄, masa roztworu 180 g; Poprawny wynik Cp ≈ 16,7%
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Poprawne rozstrzygnięcie: roztwór nasycony z osadem (w 150 g wody rozpuszcza się tylko 30 g soli); Poprawna metoda Cp: 30 g / (150 g + 30 g) · 100%; Poprawny wynik ok. 16,7%
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: poprawne wyrażenie na Kc z wykładnikami: [NH₃]²/([N₂]·[H₂]³); poprawny wynik Kc ≈ 14,8 (z jednostką, jeśli wymagana)
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: równanie reakcji N₂ + 3H₂ ⇌ 2NH₃; bilans stężeń równowagowych na podstawie spadku ciśnienia (zmiana liczby moli); wyrażenie Kc = [NH₃]²/([N₂]·[H₂]³); poprawny wynik Kc ≈ 14,8
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: uwzględnienie, że miareczkowano 10 cm³ z 100 cm³ (mnożenie ×10); poprawny wynik końcowy ok. 0,99 g
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: obliczenie masy mieszaniny Mg i Cu oraz ilości wodoru (8 mol Mg → 8 mol H2); wyznaczenie masy Al z liczby moli H2 (n Al = 16/3 mol); ułożenie proporcji mas w mieszaninie Al + Ag i obliczenie % Al; pełny tok rozumowania prowadzący do wyniku
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: Podanie prawdopodobieństwa 25% (1/4) urodzenia czekoladowego marmurkowego szczenięcia (bbMm); Wskazanie, który genotyp potomstwa odpowiada fenotypowi czekoladowemu marmurkowemu
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm, samiec Bbmm; krzyżówka z gametami (bM, bm × Bm, bm) i genotypami potomstwa
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: poprawny genotyp samicy: bbMm; gamety i krzyżówka (szachownica); poprawny wynik: 25%
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: jednostka stałej szybkości k (dm⁶·mol⁻²·s⁻¹)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: równanie kinetyczne v = k·[NO]²·[O₂] z ustalonymi wykładnikami; obliczenie stałej k; wartość k ≈ 7·10³ z jednostką dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: wartości v do tabeli (1,10 oraz ok. 0,40); poprawne równanie kinetyczne v = k·[NO]²·[O₂]; poprawna wartość k ≈ 7·10³; poprawna jednostka dm⁶·mol⁻²·s⁻¹; jakiekolwiek obliczenia
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: poprawna wartość SEM równa +0,44 V (dodatnia); obliczenie SEM = E katody − E anody = 0 − (−0,44) V
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: poprawny wynik SEM = 0,44 V; uwzględnienie, że E°(H⁺/H₂) = 0 V, więc nie należy podwajać wartości potencjału żelaza
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: poprawny wynik końcowy: 80% (a nie 8%) – błąd przy zamianie ułamka na procenty
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: równanie reakcji CaC₂ + 2H₂O → Ca(OH)₂ + C₂H₂; obliczenie liczby moli etynu (22,4 dm³ : 22,4 dm³/mol = 1 mol); obliczenie masy CaC₂ (1 mol · 64 g/mol = 64 g); obliczenie zawartości procentowej (64/80 · 100%)
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: przeliczenie 22,4 dm³ etynu na 1 mol; wyznaczenie masy CaC₂ = 64 g z użyciem M = 64 g/mol; poprawny wynik 80%
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: pKa = 4,7; Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (pH − log([A⁻]/[HA]) = 5,0 − 0,3); Ka = 2·10⁻⁵; uwzględnienie stosunku stężeń soli do kwasu równego 2
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: zamiana jednostek: 30 000 GWh = 30 TWh; poprawny wynik końcowy ok. 18%
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: poprawny wynik końcowy ok. 18%
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Kraj A: 70 lat (70/1), a nie 20 lat; Kraj B: 20 lat (70/3,5), a nie 70 lat
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5)
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: —
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: poprawny wynik końcowy z właściwą jednostką: ok. 73 m (0,0734 km przeliczone na metry); przeliczenie km na m
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: poprawne działanie: objętość lądolodu / powierzchnia oceanów; wynik ok. 73 m; przeliczenie km na m (0,0734 km = 73 m)