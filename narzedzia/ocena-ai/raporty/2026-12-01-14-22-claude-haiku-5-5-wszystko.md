# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T14:22:03.193Z · tokeny 131484/18567 · koszt 0.08 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 47 | 85.1% | 2.1% | 6.4% | 8.5% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia | 27 | 81.5% | 3.7% | 3.7% | 14.8% | 0 |
| geografia | 13 | 92.3% | 0.0% | 7.7% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 47 | 85.1% | 2.1% | 6.4% | 8.5% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 15 | 93.3% | 0.0% | 6.7% | 0.0% | 0 |
| 2 | 24 | 87.5% | 0.0% | 8.3% | 4.2% | 0 |
| 3 | 8 | 62.5% | 12.5% | 0.0% | 37.5% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 45 | 84.4% | 2.2% | 6.7% | 8.9% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| chemia/oblicz | 27 | 81.5% | 3.7% | 3.7% | 14.8% | 0 |
| geografia/oblicz | 13 | 92.3% | 0.0% | 7.7% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 3 | 66.7% | 0.0% | 33.3% | 0.0% | 0 |
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 19 | 89.5% | 0.0% | 5.3% | 5.3% | 0 |
| chemia/3pkt | 4 | 25.0% | 25.0% | 0.0% | 75.0% | 0 |
| geografia/1pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 5 | 80.0% | 0.0% | 20.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 2 | 50.0% | 0.0% | 50.0% | 0.0% | 0 |
| nie | 45 | 86.7% | 2.2% | 4.4% | 8.9% | 0 |

## Rozbieżności
- **biologia/2024-czerwiec/19.1#3** wzór 0/1, AI 1/1 — „Heterozygoty to 0,42.”
  - AI: Podałeś poprawny wynik częstości heterozygot, 0,42, co zgadza się z kluczem (2pq = 2·0,7·0,3). Zadanie za 1 pkt wymaga tylko poprawnego wyniku końcowego, więc otrzymujesz pełny punkt.
- **chemia/2025-maj/13#2** wzór 0/2, AI 1/2 — „x = 0,1, więc [N₂] = 0,1, [H₂] = 0,3, [NH₃] = 0,2. Kc = 0,2 / (0,1 · 0,3) = 6,67.”
  - AI: Stężenia równowagowe są poprawne: x = 0,1 mol·dm⁻³ wynika z spadku liczby moli gazu o 2x przy spadku ciśnienia do 75%, co daje [N₂] = 0,10, [H₂] = 0,30 i [NH₃] = 0,20 mol·dm⁻³. Wyrażenie na Kc jest jednak błędne, bo pominięto wykładniki (powinno być [NH₃]²/([N₂]·[H₂]³)), dlatego za Kc nie przyznaję punktu.
- **chemia/2026-czerwiec/8#1** wzór 3/3, AI 1/3 — „c(NO) = 0,056 → v = 1,10; c = 0,034 → v ≈ 0,40; v = k·[NO]²·[O₂]; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹.”
  - AI: Uczeń poprawnie uzupełnił tabelę odczytu z wykresu oraz podał poprawną postać równania kinetycznego v = k·[NO]²·[O₂], co odpowiada punktom za odczyt i wykładniki. Nie podał jednak obliczenia k z pokazaną metodą, a sam wynik bez obliczeń nie daje pełnej punktacji, więc punkt za wyznaczenie stałej k nie został przyznany.
- **chemia/2026-czerwiec/8#2** wzór 2/3, AI 1/3 — „v = 1,10 i ≈ 0,40; v = k·[NO]²·[O₂]; k ≈ 7·10³.”
  - AI: Poprawnie odczytano szybkości v = 1,10 i v ≈ 0,40 oraz podano poprawne równanie kinetyki v = k·[NO]²·[O₂]. Brak jednak pokazanej metody wyznaczenia k z danych (podstawienia do równania) oraz jednostki wyniku, więc nie ma punktów za obliczenie k.
- **chemia/2026-czerwiec/8#3** wzór 1/3, AI 0/3 — „v = 1,10 i ≈ 0,40.”
  - AI: Uczeń podał tylko wartości szybkości z tabeli (1,10 i ≈0,40), bez wykładników reakcji i bez obliczenia stałej k. Brak metody i wyniku z jednostką, więc nie zdobywa punktów za pozostałe elementy zadania.
- **chemia/b-stechiometria-67/1#3** wzór 1/2, AI 0/2 — „n(C₂H₂) = 1 mol, więc n(CaC₂) = 1 mol i m = 64 g. 64/80 = 0,8, czyli 8%.”
  - AI: Metoda jest poprawna w części (n(C₂H₂) = 1 mol, n(CaC₂) = 1 mol, m = 64 g), ale wynik końcowy jest błędny: 64/80 = 0,8 to ułamek, a uczeń zapisał 8% zamiast 80%. Ponadto wynik 8% jest niezgodny z kluczem (80%), więc nie przyznaję punktu za wynik.
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 1/2 — „Ok. 73 m.”
  - AI: Wynik ok. 73 m jest poprawny (26,5 mln km³ / 361 mln km² ≈ 0,0734 km ≈ 73 m), więc spełniony jest jeden z dwóch elementów. Brak jednak widocznego sposobu obliczenia, dlatego drugiego punktu nie przyznaję.

## „Czego zabrakło” — do przeglądu
- **biologia/2024-czerwiec/19.1#3** wzór: obliczenia (p = 0,7; 2pq = 2 · 0,7 · 0,3) – sam wynik bez metody
  - AI: —
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: Wyznaczenie częstości allelu B: p = 1 − 0,3 = 0,7.; Poprawne podstawienie do wzoru: 2 · 0,7 · 0,3 = 0,42.
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie, że roztwór jest nasycony (z osadem), z uzasadnieniem z rozpuszczalności; Obliczenie masy rozpuszczonej soli (30 g) i masy roztworu (180 g); Poprawny wynik Cp ok. 16,7%
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli: w 150 g wody rozpuszcza się 20 g·1,5 = 30 g CuSO₄, a reszta (40 g) wytrąca się jako osad.; Poprawna masa roztworu: 150 g wody + 30 g CuSO₄ = 180 g, a nie 220 g.; Poprawny wynik Cp ≈ 16,7%.
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na Kc z wykładnikami: [NH₃]²/([N₂]·[H₂]³); Poprawny wynik Kc ≈ 14,8 (dm⁶·mol⁻²); Jednostka stałej równowagi
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Bilans reakcji N₂ + 3H₂ ⇌ 2NH₃ i stężenia równowagowe; Wyrażenie na stałą równowagi Kc = [NH₃]²/([N₂]·[H₂]³); Obliczenie Kc z podstawieniem stężeń i jednostką dm⁶·mol⁻²
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Zapis reakcji Mg i Al z HCl oraz wyznaczenie liczby moli H2 z Mg i Cu (8 : 3 mol); Układ równań lub proporcja, z którego wynika masa glinu i masa mieszaniny; Obliczenie procentu masowego Al w mieszaninie Al + Ag z jednostką %
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo (25%) czekoladowego marmurkowego szczenięcia; wyraźnego wskazania, które potomstwo jest czekoladowe marmurkowe (bbMm)
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: Przeliczenia masy witaminy C z 10 cm³ roztworu na całą próbkę (100 cm³), czyli pomnożenia przez 10.; Poprawnego wyniku końcowego ok. 0,99 g.
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm, samiec Bbmm; krzyżówka z gametami samicy (bM, bm) i samca (Bm, bm); zestawienie genotypów potomstwa, z którego wynika bbMm = 25%
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: Poprawny genotyp samicy: bbMm (czekoladowa marmurkowa, bb i M_).; Schemat krzyżówki z gametami: samica bM, bm; samiec Bm, bm.; Prawidłowe prawdopodobieństwo czekoladowego marmurkowego szczenięcia: 25% (bbMm).
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: Podstawienie wartości stężeń i szybkości do równania w celu wyliczenia k; Jednostka stałej szybkości (dm⁶·mol⁻²·s⁻¹)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: wykładniki reakcji: rząd 2 względem NO i rząd 1 względem O₂ (z porównania wartości v); zapis równania v = k·[NO]²·[O₂]; obliczenie k z podstawieniem danych z wykresu; wynik k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z poprawną jednostką
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: uzupełnienie tabeli: v ≈ 1,10 dla c(NO) = 0,056 M oraz v ≈ 0,40 dla c = 0,034 M; poprawny wykładnik przy [NO] (2) — równanie v = k·[NO]²·[O₂]; obliczenie k z poprawnej metody i wynik ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawna wartość SEM ogniwa: 0,44 V (bez znaku minus)
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: Poprawna wartość SEM: 0,44 V
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny wynik zawartości procentowej: 80% (0,8 · 100%), a nie 8%; Wyjaśnienie, że 22,4 dm³ etynu odpowiada 1 molowi, więc masa CaC₂ 64 g pochodzi z 80 g karbidu
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Obliczenie liczby moli etynu z objętości 22,4 dm³ (1 mol w w. n.); Wyznaczenie z równania CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ masy CaC₂ (64 g/mol) i obliczenie jej udziału w 80 g karbidu; Zapis wyniku z jednostką lub procentem wraz z tokiem obliczeń
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: obliczenie liczby moli etynu: 22,4 dm³ / 22,4 dm³/mol = 1 mol; wykorzystanie proporcji CaC₂ : C₂H₂ = 1 : 1 i obliczenie masy CaC₂ = 1 mol · 64 g/mol = 64 g; poprawny wynik zawartości procentowej: 64 g / 80 g · 100% = 80%
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Wartość Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: Poprawna wartość pKa = 4,7; Poprawna wartość Ka = 2·10⁻⁵; Metoda obliczenia z równania Hendersona-Hasselbalcha: pH = pKa + log([A⁻]/[HA]), czyli 5,0 = pKa + log(0,2/0,1)
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (z równania Hendersona-Hasselbalcha: 5,0 = pKa + log(0,2/0,1)); Ka = 2·10⁻⁵ (Ka = 10⁻⁴·⁷); obliczenia pokazujące metodę wyznaczenia pKa z pH buforu
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: poprawny wynik ok. 18% zamiast ok. 1,8%
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: Poprawny wynik: 30 TWh / 165 TWh ≈ 18%; Zamiana GWh na TWh (30 000 GWh = 30 TWh) przy porównaniu z produkcją podaną w TWh
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Poprawne przyporządkowanie: A – 70 lat, B – 20 lat
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5)
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: Poprawna jednostka wyniku: km (0,0734 km), a po zaokrągleniu około 73 m, a nie 73 cm.
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Zapis obliczenia: podział objętości lodu przez powierzchnię oceanów; Przeliczenie wyniku na metry (km → m)
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: Poprawna metoda: wysokość podniesienia poziomu = objętość lądolodu / powierzchnia oceanów; Poprawny wynik: ok. 73 m (26,5 mln km³ : 361 mln km² ≈ 0,0734 km ≈ 73 m)