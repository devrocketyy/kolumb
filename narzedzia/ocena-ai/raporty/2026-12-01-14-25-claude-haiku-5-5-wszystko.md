# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T14:25:06.432Z · tokeny 138017/18076 · koszt 0.08 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 47 | 95.7% | 0.0% | 2.1% | 2.1% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia | 27 | 96.3% | 0.0% | 0.0% | 3.7% | 0 |
| geografia | 13 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 47 | 95.7% | 0.0% | 2.1% | 2.1% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 15 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| 2 | 24 | 95.8% | 0.0% | 0.0% | 4.2% | 0 |
| 3 | 8 | 87.5% | 0.0% | 12.5% | 0.0% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 45 | 95.6% | 0.0% | 2.2% | 2.2% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia/oblicz | 27 | 96.3% | 0.0% | 0.0% | 3.7% | 0 |
| geografia/oblicz | 13 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/3pkt | 4 | 75.0% | 0.0% | 25.0% | 0.0% | 0 |
| chemia/1pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 19 | 94.7% | 0.0% | 0.0% | 5.3% | 0 |
| chemia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/1pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| nie | 46 | 95.7% | 0.0% | 2.2% | 2.2% | 0 |

## Rozbieżności
- **biologia/2025-czerwiec/19.2#4** wzór 0/3, AI 1/3 — „Samica BbMm, samiec Bbmm; prawdopodobieństwo 50%.”
  - AI: Podałeś genotypy, ale w odpowiedni sposób: samica BbMm jest błędna (powinna być bbMm, czekoladowa marmurkowa), a samiec Bbmm jest poprawny tylko co do locus B, lecz nie jest zgodny z treścią zadania. Krzyżówka nie została przedstawiona, a wynik 50% jest błędny (poprawne prawdopodobieństwo to 25%). Zgodnie z zasadami przyznaję 1 punkt za jeden poprawnie wskazany element.
- **chemia/b-stechiometria-67/1#3** wzór 1/2, AI 0/2 — „n(C₂H₂) = 1 mol, więc n(CaC₂) = 1 mol i m = 64 g. 64/80 = 0,8, czyli 8%.”
  - AI: Uczeń poprawnie obliczył n(C₂H₂) = 1 mol i masę CaC₂ = 64 g, ale podał zły wynik procentowy: 64/80 = 0,8 to 80%, a nie 8%. Ponadto wynik 8% jest sprzeczny z kluczem (80%), więc odpowiedź końcowa jest błędna i nie spełnia kryteriów punktowych (elementy wymagane: poprawna metoda i poprawny wynik).

## „Czego zabrakło” — do przeglądu
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: Wyznaczenie częstości allelu a: p = 1 − 0,3 = 0,7; Poprawny wynik częstości heterozygot: 2pq = 2 · 0,7 · 0,3 = 0,42
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie: roztwór nasycony z osadem (rozpuszczalność 20 g/100 g wody, dla 150 g wody maks. 30 g soli).; Masa rozpuszczonego CuSO₄ = 30 g, a nie 70 g.; Poprawny wynik Cp = 30/(30+150)·100% ≈ 16,7%.
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli (30 g), a nie z całej masy 70 g; Masa roztworu równa 180 g (150 g wody + 30 g rozpuszczonego CuSO₄)
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na stałą równowagi: Kc = [NH₃]²/([N₂]·[H₂]³); Poprawny wynik Kc ≈ 14,8 (bez jednostki, bo dla tej reakcji jednostka wynika z wykładników)
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Bilans reakcji N2 + 3H2 ⇌ 2NH3 i stężenia równowagowe (np. z zależności ciśnienia od liczby moli); Wyrażenie na Kc z odpowiednimi wykładnikami; Obliczenie wartości Kc (ok. 14,8) z uwzględnieniem jednostek dm⁶·mol⁻² lub wyniku bezwymiarowego zgodnie z kluczem
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Wyznaczenie liczby moli Mg i Cu oraz objętości/moli wodoru wydzielonego przez mieszaninę Mg i Cu; Zapis reakcji Al z HCl i wykazanie, że Ag nie reaguje z HCl; Bilans masy i obliczenie udziału procentowego Al w mieszaninie Al + Ag
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: przeliczenie na całą próbkę: n dla 100 cm³ = 10 · n dla 10 cm³ (czyli m ≈ 0,99 g); zapisane jawnie stechiometryczne 1:1 między witaminą C a I₂
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo (25%) czekoladowego marmurkowego szczenięcia; wyraźne wskazanie gamet lub schemat krzyżówki (bM, bm × Bm, bm)
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców (bbMm i Bbmm); schemat krzyżówki z gametami (bM, bm; Bm, bm) i genotypami potomstwa
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: poprawny genotyp samicy (bbMm, czekoladowa marmurkowa); krzyżówka z gametami (bM, bm × Bm, bm) i potomstwem; poprawne prawdopodobieństwo 25% zamiast 50%
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: Jednostka stałej szybkości k: dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: wykładniki reakcji: rząd 2 względem NO i rząd 1 względem O₂ (z zależności v = k·[NO]²·[O₂]); zapis równania szybkości v = k·[NO]²·[O₂]; obliczenie k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z podaną jednostką
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: odczytane wartości szybkości dla c(NO) = 0,056 M (v = 1,10) i c(NO) = 0,034 M (v ≈ 0,40); poprawne wykładniki: rząd 2 względem NO i rząd 1 względem O₂; poprawna wartość k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z jednostką
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawna wartość SEM: 0,44 V (dodatnia)
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: Poprawna wartość SEM: 0,44 V
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny wynik końcowy: 80% (0,8 należy pomnożyć przez 100%, a nie przez 10%)
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Obliczenie liczby moli etynu: n = 22,4 dm³ / 22,4 dm³/mol = 1 mol; Wyznaczenie z równania CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ liczby moli CaC₂ (1 mol) i jego masy: m = 1 mol · 64 g/mol = 64 g; Obliczenie zawartości procentowej: 64 g / 80 g · 100% = 80%
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: Obliczenie liczby moli etynu: n(C₂H₂) = 22,4 dm³ : 22,4 dm³/mol = 1 mol; Wykorzystanie stechiometrii reakcji (1 mol CaC₂ daje 1 mol C₂H₂) i masy molowej CaC₂: m(CaC₂) = 1 mol · 64 g/mol = 64 g; Poprawny wynik zawartości procentowej: 64 g / 80 g · 100% = 80%
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Wartość Ka = 2·10⁻⁵ (wraz z jednostką lub bez niej, jako wynik przeliczenia z pKa)
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: poprawna wartość pKa = 4,7; poprawna wartość Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (podano 5); Ka = 2·10⁻⁵ (podano 10⁻⁵)
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: Przeliczenie 30 000 GWh na 30 TWh przed porównaniem z produkcją 165 TWh; Poprawny wynik końcowy: ok. 18% (30/165 ≈ 0,18)
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: poprawny wynik ok. 18% (30 TWh / 165 TWh)
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Poprawny czas podwojenia dla kraju A: 70 lat; Poprawny czas podwojenia dla kraju B: 20 lat
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5).
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: Poprawna jednostka końcowego wyniku: ok. 73 m, a nie 73 cm
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: poprawna metoda: objętość lądolodu / powierzchnia oceanów; poprawny wynik ok. 73 m
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Zapis metody: objętość lądolodu podzielona przez powierzchnię oceanów; Przeliczenie jednostek (km³ na m³, km² na m²) lub przynajmniej wskazanie tego kroku; Obliczenie wyniku z użytą wartością liczbową