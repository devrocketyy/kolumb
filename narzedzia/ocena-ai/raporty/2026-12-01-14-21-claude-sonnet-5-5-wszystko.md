# Test oceny AI — claude-sonnet-5-5 (effort low), część wszystko

2026-12-01T14:21:59.516Z · tokeny 131484/12107 · koszt 1.42 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 47 | 93.6% | 2.1% | 4.3% | 2.1% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia | 27 | 96.3% | 3.7% | 0.0% | 3.7% | 0 |
| geografia | 13 | 92.3% | 0.0% | 7.7% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 47 | 93.6% | 2.1% | 4.3% | 2.1% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 15 | 93.3% | 0.0% | 6.7% | 0.0% | 0 |
| 2 | 24 | 95.8% | 0.0% | 4.2% | 0.0% | 0 |
| 3 | 8 | 87.5% | 12.5% | 0.0% | 12.5% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 45 | 93.3% | 2.2% | 4.4% | 2.2% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia/oblicz | 27 | 96.3% | 3.7% | 0.0% | 3.7% | 0 |
| geografia/oblicz | 13 | 92.3% | 0.0% | 7.7% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 3 | 66.7% | 0.0% | 33.3% | 0.0% | 0 |
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/3pkt | 4 | 75.0% | 25.0% | 0.0% | 25.0% | 0 |
| geografia/1pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 5 | 80.0% | 0.0% | 20.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 7 | 71.4% | 14.3% | 14.3% | 14.3% | 0 |
| nie | 40 | 97.5% | 0.0% | 2.5% | 0.0% | 0 |

## Rozbieżności
- **biologia/2024-czerwiec/19.1#3** wzór 0/1, AI 1/1 — „Heterozygoty to 0,42.”
  - AI: Podany wynik 0,42 jest zgodny z kluczem. W zadaniu za 1 pkt poprawny wynik końcowy wystarcza, a częstość nie wymaga jednostki.
- **chemia/2026-czerwiec/8#1** wzór 3/3, AI 0/3 — „c(NO) = 0,056 → v = 1,10; c = 0,034 → v ≈ 0,40; v = k·[NO]²·[O₂]; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹.”
  - AI: Odpowiedź jest identyczna z kluczem, ale w zadaniu za 3 pkt samo przepisanie wyników bez pokazanej metody nie daje punktów. Brak odczytu z wykresu, uzasadnienia wykładników i obliczenia k.
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 1/2 — „Ok. 73 m.”
  - AI: Wynik 73 m jest poprawny (26,5/361 ≈ 0,0734 km ≈ 73 m), ale zadanie za 2 pkt wymaga pokazania metody obliczeń, a uczeń podał sam wynik. Zgodnie z zasadami sam wynik bez obliczeń nie daje pełnej punktacji.

## „Czego zabrakło” — do przeglądu
- **biologia/2024-czerwiec/19.1#3** wzór: obliczenia (p = 0,7; 2pq = 2 · 0,7 · 0,3) – sam wynik bez metody
  - AI: —
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: obliczenie częstości allelu dominującego p = 1 − q = 0,7; poprawny wynik 0,42
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli (30 g CuSO₄ w 180 g roztworu); Wynik ok. 16,7% (podany 31,8% jest błędny)
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Poprawne rozstrzygnięcie: roztwór nasycony z osadem; Obliczenie masy soli rozpuszczonej: 30 g w 150 g wody; Cp = 30/180·100% ≈ 16,7%
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: poprawne wyrażenie Kc = [NH₃]²/([N₂]·[H₂]³); poprawny wynik ≈ 14,8; jednostka (mol⁻²·dm⁶) lub informacja o niej
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: równanie reakcji N₂ + 3H₂ ⇌ 2NH₃; bilans stężeń równowagowych na podstawie spadku ciśnienia do 75%; wyrażenie na Kc: [NH₃]²/([N₂]·[H₂]³); poprawny wynik Kc ≈ 14,8
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: uwzględnienie, że miareczkowano 10 cm³ z 100 cm³ (mnożenie przez 10); poprawny wynik końcowy ok. 0,99 g
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: bilans wodoru z Mg (8 mol Mg → 8 mol H2); obliczenie masy mieszaniny Mg+Cu; zależność n(H2) z Al = 1,5·n(Al) i przyrównanie ilości wodoru; obliczenie masy Al i wyniku procentowego z widoczną metodą
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm, samiec Bbmm; krzyżówka (gamety bM, bm oraz Bm, bm i genotypy potomstwa BbMm, Bbmm, bbMm, bbmm)
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo urodzenia czekoladowego marmurkowego szczenięcia (25%, 1/4); wskazanie, że to genotyp bbMm; gamety rodziców (lub szachownica Punnetta)
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: poprawny genotyp samicy: bbMm; gamety rodziców (bM, bm oraz Bm, bm); krzyżówka z czterema genotypami potomstwa; poprawny wynik: 25%
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: jednostka k (dm⁶·mol⁻²·s⁻¹); pokazane obliczenie k (podstawienie do równania)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: równanie kinetyczne v = k·[NO]²·[O₂] z wykładnikami (rzędy reakcji); obliczenie stałej k wraz z metodą; wartość k ≈ 7·10³ z jednostką dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: uzupełnienie tabeli: v = 1,10 dla c(NO) = 0,056 i v ≈ 0,40 dla c(NO) = 0,034; poprawne równanie kinetyczne v = k·[NO]²·[O₂]; obliczenie k z pokazaną metodą (k ≈ 7·10³); poprawna jednostka k: dm⁶·mol⁻²·s⁻¹
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawna wartość SEM = +0,44 V (SEM ogniwa jest dodatnie, obliczane jako E katody − E anody)
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: poprawna wartość SEM = 0,44 V
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny wynik końcowy: 80% (zamiast 8%) – błąd przy zamianie ułamka 0,8 na procenty
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: obliczenie liczby moli etynu (22,4 dm³ / 22,4 dm³/mol = 1 mol); ustalenie masy CaC₂ (1 mol · 64 g/mol = 64 g); obliczenie zawartości procentowej 64/80·100%
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: obliczenie liczby moli etynu: 22,4 dm³ : 22,4 dm³/mol = 1 mol; ustalenie, że n(CaC₂) = 1 mol, czyli m = 64 g; poprawny wynik 80% (64 g / 80 g · 100%)
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (uwzględnienie log([A⁻]/[HA]) = 0,3); Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: pKa = 4,7 (masz 5,3); Ka = 2·10⁻⁵ (masz 5·10⁻⁶)
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: zamiana jednostek GWh na TWh (30 000 GWh = 30 TWh); poprawny wynik ok. 18% (30/165)
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: poprawny wynik końcowy: ok. 18%
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Kraj B: czas podwojenia powinien wynosić 20 lat (70 : 3,5), a nie 35 lat
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Kraj A: 70 lat (70/1), a nie 20 lat; Kraj B: 20 lat (70/3,5), a nie 70 lat
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: przeliczenie 0,0734 km na metry; poprawny wynik końcowy ok. 73 m (uczeń podał 73 cm)
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: zapis obliczeń: podzielenie objętości lądolodu przez powierzchnię oceanów (26,5 mln km³ : 361 mln km²); przeliczenie wyniku z km na m (0,0734 km = ok. 73 m)
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: poprawna metoda: objętość lodu podzielona przez powierzchnię oceanów (26,5/361); zamiana jednostek z km na m (0,0734 km = 73,4 m); poprawny wynik ok. 73 m