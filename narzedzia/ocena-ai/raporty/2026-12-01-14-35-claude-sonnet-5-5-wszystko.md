# Test oceny AI — claude-sonnet-5-5 (effort low), część wszystko

2026-12-01T14:35:19.727Z · tokeny 55501/5310 · koszt 0.61 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 20 | 95.0% | 5.0% | 5.0% | 0.0% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia | 9 | 88.9% | 11.1% | 11.1% | 0.0% | 0 |
| historia | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 14 | 92.9% | 7.1% | 7.1% | 0.0% | 0 |
| podaj | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| 2 | 5 | 80.0% | 20.0% | 20.0% | 0.0% | 0 |
| 3 | 12 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| inna | 20 | 95.0% | 5.0% | 5.0% | 0.0% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/oblicz | 4 | 75.0% | 25.0% | 25.0% | 0.0% | 0 |
| geografia/podaj | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/uzasadnij | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/1pkt | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 3 | 66.7% | 33.3% | 33.3% | 0.0% | 0 |
| geografia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/1pkt | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 5 | 80.0% | 20.0% | 20.0% | 0.0% | 0 |
| nie | 15 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

## Rozbieżności
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 2/2 — „Ok. 73 m.”
  - AI: Wynik 73 m zgadza się z kluczem (26,5/361 km ≈ 0,0734 km ≈ 73 m). Zasady zadania nagradzają sam wynik, a brak obliczeń nie obniża punktacji, bo klucz nie wymaga rachunków.

## „Czego zabrakło” — do przeglądu
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo czekoladowego marmurkowego szczenięcia (bbMm) – 25%; wskazanie, który genotyp potomstwa odpowiada fenotypowi czekoladowemu marmurkowemu
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotyp samicy (bbMm); genotyp samca (Bbmm); krzyżówka z gametami i genotypami potomstwa
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: poprawny genotyp samicy: bbMm; gamety i krzyżówka (szachownica Punnetta); poprawny wynik: 25%
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: jednostka stałej k: dm⁶·mol⁻²·s⁻¹; brak pokazanych obliczeń k
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: równanie kinetyczne v = k·[NO]²·[O₂] z ustalonymi wykładnikami; obliczenie stałej k; wartość k ≈ 7·10³ z jednostką dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: wartości v do tabeli (1,10 oraz ok. 0,40); poprawny wykładnik przy [NO] (rząd 2); poprawna wartość k ≈ 7·10³; poprawna jednostka dm⁶·mol⁻²·s⁻¹; obliczenia k
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: atut przyrodniczy 1: wyżyna z głębokimi dolinami; atut przyrodniczy 2: źródła rzek i duże opady monsunowe
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: wyjaśnienie, że szybkie napełnianie zbiornika zmniejsza przepływ Nilu do Egiptu; skutek dla Egiptu: brak wody do nawadniania i dla zapory w Asuanie
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: Poprawny atut: wyżyna z głębokimi dolinami rzecznymi; Poprawny atut: źródła rzek i duże opady monsunowe; Wyjaśnienie: szybkie napełnianie zmniejsza przepływ Nilu do Egiptu; Konsekwencje: brak wody do nawadniania i dla zapory w Asuanie
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: poprawna jednostka wyniku: 73 m (a nie 73 cm); przeliczenie 0,0734 km na metry
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: —