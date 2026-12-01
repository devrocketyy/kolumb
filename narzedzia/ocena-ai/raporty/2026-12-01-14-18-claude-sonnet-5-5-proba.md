# Test oceny AI — claude-sonnet-5-5 (effort low), część proba

2026-12-01T14:18:53.816Z · tokeny 275490/29854 · koszt 3.14 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 112 | 98.2% | 1.8% | 1.8% | 0.0% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 24 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 24 | 95.8% | 4.2% | 4.2% | 0.0% | 0 |
| geografia | 24 | 95.8% | 4.2% | 4.2% | 0.0% | 0 |
| historia | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| oblicz | 23 | 91.3% | 8.7% | 8.7% | 0.0% | 0 |
| podaj | 30 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| porownaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| przyporzadkuj | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wyjasnij | 35 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 2 | 100 | 98.0% | 2.0% | 2.0% | 0.0% | 0 |
| 3 | 12 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| inna | 112 | 98.2% | 1.8% | 1.8% | 0.0% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/przyporzadkuj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 14 | 92.9% | 7.1% | 7.1% | 0.0% | 0 |
| chemia/podaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/oblicz | 5 | 80.0% | 20.0% | 20.0% | 0.0% | 0 |
| geografia/podaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/przyporzadkuj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/wyjasnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/porownaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/wyjasnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/2pkt | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 20 | 95.0% | 5.0% | 5.0% | 0.0% | 0 |
| chemia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 20 | 95.0% | 5.0% | 5.0% | 0.0% | 0 |
| geografia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/2pkt | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| nie | 101 | 98.0% | 2.0% | 2.0% | 0.0% | 0 |

## Rozbieżności
- **chemia/b-stechiometria-67/1#4** wzór 0/2, AI 2/2 — „80%”
  - AI: Wynik 80% zgadza się z kluczem: 22,4 dm³ etynu to 1 mol, czyli 64 g CaC₂, a 64/80·100% = 80%. Klucz podaje tylko wynik końcowy i nie wymaga osobno metody.
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 2/2 — „Ok. 73 m.”
  - AI: Wynik 73 m jest zgodny z kluczem (26,5 mln km³ / 361 mln km² ≈ 0,0734 km ≈ 73 m) i jest zaokrąglony do 1 m. Odpowiedź jest pełna, więc przyznano 2 pkt.

## „Czego zabrakło” — do przeglądu
- **biologia/b-genetyka-37/1#2** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Poprawna częstość gamet zrekombinowanych Ab i aB: po 10% (a nie 25%)
- **biologia/b-genetyka-37/1#3** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB: po 10% (a nie 20%)
- **biologia/b-genetyka-37/1#4** wzór: rodzicielskie AB i ab – po 40%; zrekombinowane Ab i aB – po 10%
  - AI: AB i ab po 40%; Ab i aB po 10%
- **biologia/b-genetyka-37/1#5** wzór: gamety zrekombinowane Ab i aB po 10%; częstość 40%
  - AI: częstość gamet rodzicielskich AB i ab: po 40%, a nie 50%; gamety zrekombinowane Ab i aB; częstość gamet zrekombinowanych: po 10%
- **biologia/b-ewolucja-ekologia-51/1#3** wzór: widelnice wymagają czystej, natlenionej wody; rurecznik toleruje zanieczyszczenia
  - AI: Widelnice to stenobionty wymagające czystej, natlenionej wody, więc ich zanik wskazuje na pogorszenie jakości wody; Skąposzczety (rurecznik) tolerują zanieczyszczenia, więc ich liczne pojawienie się wskazuje na zanieczyszczenie
- **biologia/b-ewolucja-ekologia-51/1#4** wzór: wniosek: woda jest zanieczyszczona; rurecznik toleruje zanieczyszczenia
  - AI: wniosek, że zmiana składu świadczy o zanieczyszczeniu wody (np. ściekami z fermy); wskazanie, że skąposzczety (rurecznik) tolerują zanieczyszczenia/niskie natlenienie
- **biologia/b-ewolucja-ekologia-51/1#5** wzór: zanieczyszczenie wody jako przyczyna zmiany składu
  - AI: Widelnice jako stenobionty wymagające czystej, natlenionej wody; Rurecznik jako organizm tolerujący zanieczyszczenia; Wniosek, że zmiana składu świadczy o zanieczyszczeniu wody (np. ściekami z fermy)
- **biologia/b-fizjologia-58/1#3** wzór: niemowlęta mają małą szansę kontaktu z zakażonym
  - AI: odniesienie do niemowląt: mają małe ryzyko kontaktu z zakażonym, mimo że same nie są szczepione; wskazanie wysokiego odsetka (ok. 95%) – „większość” jest zbyt ogólna
- **biologia/b-fizjologia-58/1#4** wzór: brak podatnych osób – wirus nie może się szerzyć
  - AI: Wyjaśnienie, że gdy prawie wszyscy są zaszczepieni i odporni, wirus nie ma podatnych osób i nie może się szerzyć; Powiązanie niskiego ryzyka kontaktu z wysokim odsetkiem zaszczepionych
- **biologia/b-fizjologia-58/1#5** wzór: brak krążenia wirusa gdy prawie wszyscy są odporni
  - AI: wyjaśnienie, że przy ok. 95% zaszczepionych wirus nie ma podatnych osób i nie krąży w populacji; wniosek, że niemowlęta mają małą szansę kontaktu z zakażonym (odporność zbiorowa)
- **biologia/b-biochemia-06/1#3** wzór: Trommer: 1 – ujemny, 3 – dodatni
  - AI: Trommer, probówka 1: wynik ujemny, bo skrobia nie jest cukrem redukującym; Trommer, probówka 3: wynik dodatni, bo amylaza ze śliny rozłożyła skrobię do cukrów redukujących
- **biologia/b-biochemia-06/1#4** wzór: Lugol: 1 – dodatni, 2 i 3 – ujemny
  - AI: Lugol: probówka 1 powinna być dodatnia (skrobia daje granatowe zabarwienie), a nie ujemna; Lugol: probówka 2 powinna być ujemna (glukoza nie reaguje z jodem), a nie dodatnia; Lugol: probówka 3 powinna być ujemna lub słabsza (skrobia rozłożona przez amylazę), a nie dodatnia
- **biologia/b-biochemia-06/1#5** wzór: oba wyniki prób
  - AI: Lugol: probówka 1 powinna być dodatnia (skrobia), 2 ujemna, 3 ujemna lub słabsza (skrobia rozłożona przez amylazę); Trommer: probówka 1 powinna być ujemna (skrobia nie jest cukrem redukującym), 2 dodatnia (glukoza), 3 dodatnia (powstają cukry redukujące)
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo (25%) urodzenia czekoladowego marmurkowego szczenięcia bbMm; wskazanie, który genotyp potomstwa odpowiada fenotypowi czekoladowemu marmurkowemu; gamety rodziców lub szachownica Punnetta
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm, samiec Bbmm; krzyżówka: gamety bM, bm oraz Bm, bm i genotypy potomstwa BbMm, Bbmm, bbMm, bbmm
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: poprawny genotyp samicy: bbMm; gamety rodziców; krzyżówka (szachownica Punnetta) z czterema genotypami potomstwa; poprawne prawdopodobieństwo 25%
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: jednostka stałej szybkości k: dm⁶·mol⁻²·s⁻¹; brak pokazanej metody obliczenia k (podstawienie do równania)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: równanie kinetyczne v = k·[NO]²·[O₂] z wykładnikami; obliczenie stałej k ≈ 7·10³; jednostka k: dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: uzupełnienie tabeli: c(NO)=0,056 → v=1,10; c=0,034 → v≈0,40; poprawne wykładniki: v = k·[NO]²·[O₂]; poprawna wartość k ≈ 7·10³; poprawna jednostka k: dm⁶·mol⁻²·s⁻¹
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: wykazanie szkodliwości dla Egiptu: szybkie napełnianie zmniejsza przepływ Nilu; brak wody do nawadniania i dla zapory/elektrowni w Asuanie
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: Atut przyrodniczy Etiopii: wyżyna z głębokimi dolinami; Atut przyrodniczy Etiopii: źródła rzek i duże opady monsunowe
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: atut: wyżyna z głębokimi dolinami (rzeźba terenu); atut: źródła rzek / duże opady monsunowe w Etiopii; wyjaśnienie: szybkie napełnianie zmniejsza przepływ Nilu do Egiptu; skutek: brak wody do nawadniania i dla zapory Asuan
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: poprawny wynik końcowy: 80% (zapisano 8%)
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: —
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Ka = 2·10⁻⁵
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: obliczenie liczby moli etynu (22,4 dm³ : 22,4 dm³/mol = 1 mol); masa CaC₂ 64 g (1 mol · 64 g/mol) zamiast 22,4 g; poprawny wynik końcowy 80%
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: poprawna wartość pKa = 4,7; poprawna wartość Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (pKa = pH − log([A⁻]/[HA]) = 5,0 − log2); Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-42/1#3** wzór: uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)
  - AI: uzasadnienie odczynu roztworu I (hydroliza kationu NH₄⁺); uzasadnienie odczynu roztworu II (hydroliza anionu CH₃COO⁻)
- **chemia/b-roztwory-wodne-42/1#4** wzór: I – kwasowy; II – zasadowy; uzasadnienie hydrolizą
  - AI: Odczyn roztworu I: kwasowy; Uzasadnienie dla I: hydroliza kationu NH₄⁺; Odczyn roztworu II: zasadowy; Uzasadnienie dla II: hydroliza anionu CH₃COO⁻
- **chemia/b-roztwory-wodne-42/1#5** wzór: odczyn każdego roztworu; uzasadnienie dla I i II
  - AI: odczyn roztworu I – kwasowy; odczyn roztworu II – zasadowy; odczyn roztworu III – obojętny; uzasadnienie dla I – hydroliza kationu NH₄⁺; uzasadnienie dla II – hydroliza anionu CH₃COO⁻
- **chemia/b-wiazania-02/1#3** wzór: trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa
  - AI: wyjaśnienie wzrostu temperatury wrzenia od H₂S do H₂Te; wzrost masy i rozmiaru cząsteczek; silniejsze oddziaływania van der Waalsa
- **chemia/b-wiazania-02/1#4** wzór: anomalia wody: wiązania wodorowe
  - AI: wyjaśnienie anomalii wody: tworzenie wiązań wodorowych między cząsteczkami H₂O; wskazanie silnej elektroujemności tlenu jako przyczyny wiązań wodorowych
- **chemia/b-wiazania-02/1#5** wzór: wiązania wodorowe; rosnące oddziaływania van der Waalsa
  - AI: wiązania wodorowe między cząsteczkami wody (silnie elektroujemny tlen); wzrost masy i rozmiaru cząsteczek od H₂S do H₂Te; silniejsze oddziaływania van der Waalsa w szeregu H₂S → H₂Te, a więc wzrost temperatury wrzenia
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: —
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: przeliczenie 0,0734 km na metry (ok. 73 m); poprawna jednostka wyniku (m, a nie cm)
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: poprawne wyrażenie: wysokość = objętość lodu / powierzchnia oceanów (26,5/361); przeliczenie km na m (≈0,0734 km = ok. 73 m); poprawny wynik ok. 73 m
- **geografia/b-czlowiek-02/2#3** wzór: druga przyczyna: programy zwiększania lesistości, ochrona lasów
  - AI: Drugi poprawny element, np. programy zwiększania lesistości, ochrona lasów albo spadek powierzchni upraw; Wycinka lasów pod osiedla jest błędna, bo zmniejsza lesistość
- **geografia/b-czlowiek-02/2#5** wzór: zalesianie gruntów porolnych; programy zwiększania lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości lub ochrona lasów; spadek powierzchni upraw
- **geografia/b-czlowiek-02/2#4** wzór: dwie przyczyny wzrostu lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości lub ochrona lasów; spadek powierzchni upraw; druga przyczyna (podano tylko jedną, błędną)
- **geografia/b-atmosfera-32/2#2** wzór: Moskwa – wpływ mas kontynentalnych / wyż azjatycki
  - AI: Moskwa leży w głębi kontynentu, z dala od oceanu; wpływ mroźnych mas powietrza kontynentalnego (wyż azjatycki) na Moskwę; ewentualnie wiatry zachodnie niosące łagodne powietrze oceaniczne do Londynu
- **geografia/b-atmosfera-32/2#4** wzór: wpływ Atlantyku i prądu; wpływ kontynentu na Moskwę
  - AI: wpływ Atlantyku, Prądu Północnoatlantyckiego i wiatrów zachodnich na Londyn; kontynentalny klimat Moskwy, wpływ mroźnych mas powietrza z wnętrza kontynentu (wyż azjatycki); usunięcie błędnego argumentu o różnicy szerokości i nasłonecznienia
- **geografia/b-atmosfera-32/2#3** wzór: Londyn – Prąd Północnoatlantycki, wiatry zachodnie
  - AI: Londyn: bliskość Atlantyku i ciepły Prąd Północnoatlantycki; Londyn: wiatry zachodnie niosące łagodne powietrze oceaniczne
- **geografia/b-atmosfera-32/2#5** wzór: oba elementy: wpływ oceaniczny i kontynentalny
  - AI: wpływ Atlantyku i ciepłego Prądu Północnoatlantyckiego oraz wiatrów zachodnich niosących łagodne powietrze oceaniczne do Londynu; położenie Moskwy w głębi kontynentu i wpływ mroźnych mas kontynentalnych (wyż azjatycki)
- **geografia/b-hydrosfera-18/2#3** wzór: pobór wody z rzek do nawadniania
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania upraw (np. bawełny), który ograniczył dopływ do jeziora
- **geografia/b-hydrosfera-18/2#2** wzór: w suchym klimacie parowanie przewyższa dopływ
  - AI: wskazanie, że w suchym klimacie parowanie przewyższa dopływ wody, więc jezioro wysycha; nazwy rzek (Amu-daria i Syr-daria) – niewymagane, ale doprecyzowują odpowiedź
- **geografia/b-hydrosfera-18/2#4** wzór: nawadnianie z rzek Amu-darii i Syr-darii; parowanie większe niż dopływ
  - AI: pobór wody z Amu-darii i Syr-darii do nawadniania pól (bawełny); w suchym klimacie parowanie przewyższa dopływ wody, więc jezioro wysycha
- **geografia/b-hydrosfera-18/2#5** wzór: nawadnianie pól; parowanie większe niż dopływ
  - AI: pobór wody z Amu-darii i Syr-darii do nawadniania pól bawełny; parowanie większe od dopływu wody w suchym klimacie, prowadzące do wysychania jeziora
- **historia/h-starozytnosc-59/1#3** wzór: trybuni ludowi
  - AI: Obrońcy plebejuszy: trybuni ludowi (zamiast edylów)
- **historia/h-starozytnosc-59/1#5** wzór: konsulowie; senat; trybuni ludowi
  - AI: konsulowie (zamiast królów); senat (zamiast rady starszych); trybuni ludowi (zamiast cenzorów)
- **historia/h-starozytnosc-59/1#4** wzór: senat
  - AI: Nazwa rady: senat (podano błędnie zgromadzenie ludowe)
- **historia/h-xviii-wiek-06/2#4** wzór: druga przyczyna wewnętrzna (atak Rosji jest zewnętrzny)
  - AI: druga wewnętrzna przyczyna, np. słabość armii i skarbu albo prywata magnatów i zdrada (Targowica); wyjaśnienie, jak liberum veto paraliżowało sejm i osłabiało państwo
- **historia/h-xviii-wiek-06/2#3** wzór: druga wewnętrzna przyczyna (np. prywata magnatów, słaba armia)
  - AI: druga wewnętrzna przyczyna upadku, np. słaba armia i pusty skarb albo prywata magnatów i zdrada (Targowica); wyjaśnienie, jak liberum veto paraliżowało obrady sejmu i osłabiało władzę
- **historia/h-xviii-wiek-06/2#5** wzór: dwie przyczyny wewnętrzne
  - AI: pierwsza wewnętrzna przyczyna upadku wraz z wyjaśnieniem (np. liberum veto i słabość władzy centralnej); druga wewnętrzna przyczyna wraz z wyjaśnieniem (np. mała armia i słaby skarb albo prywata magnatów i zdrada)
- **historia/h-ii-wojna-28/1#3** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy (podano błędnie Wandę Półtawską)
- **historia/h-ii-wojna-28/1#4** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy
- **historia/h-ii-wojna-28/1#5** wzór: A – Sendlerowa; B – Ulmowie; C – Żabińscy
  - AI: A – Irena Sendlerowa (podano Żabińskich); B – Ulmowie (podano Sendlerową); C – Antonina i Jan Żabińscy (podano Ulmów)
- **historia/h-sredniowiecze-79/2#3** wzór: argument za
  - AI: argument za tezą, np. prestiż dynastii lub wpływy w Europie Środkowej
- **historia/h-sredniowiecze-79/2#2** wzór: argument przeciw
  - AI: argument przeciw tezie, np. Polska nie zyskała ziem, angażowała siły w cudze sprawy albo trony czeski i węgierski szybko przejęli Habsburgowie
- **historia/h-sredniowiecze-79/2#4** wzór: konkretny argument za; konkretny argument przeciw
  - AI: konkretny argument za (np. prestiż dynastii, wpływy w Europie Środkowej); konkretny argument przeciw (np. brak zysków terytorialnych, angażowanie sił w cudze sprawy, przejęcie tronów przez Habsburgów)
- **historia/h-sredniowiecze-79/2#5** wzór: poprawny argument za; poprawny argument przeciw
  - AI: Poprawny argument za: prestiż dynastii lub wpływy w Europie Środkowej; Poprawny argument przeciw: brak zysków terytorialnych, angażowanie sił w cudze sprawy lub szybkie przejęcie tronów przez Habsburgów; Odwołanie do materiału źródłowego (synowie na tronach Czech, Węgier, Polski i Litwy; 1526 r.)
- **wos/p002/1#3** wzór: obliczenia (ilorazy d’Hondta)
  - AI: zapis obliczeń: ilorazy dla komitetów (dzielenie przez 1, 2, 3...); wskazanie pięciu najwyższych ilorazów
- **wos/p002/1#4** wzór: A – 2, B – 2, C – 1, D – 0
  - AI: Obliczenia ilorazów metodą d'Hondta (dzielenie przez 1, 2, 3...); Poprawny podział: A – 2, B – 2, C – 1, D – 0; Wskazanie pięciu najwyższych ilorazów (42 000, 30 000, 21 000, 16 000, 15 000)
- **wos/p002/1#5** wzór: obliczenia; podział mandatów
  - AI: ilorazy d'Hondta dla komitetów (dzielenie przez 1, 2, 3...); wskazanie pięciu najwyższych ilorazów; podział mandatów: A – 2, B – 2, C – 1, D – 0
- **wos/t002/2#2** wzór: negatywny skutek: wzrost bezrobocia
  - AI: Negatywny skutek: gwałtowny wzrost bezrobocia (z 6,5% w 1990 r. do ponad 16% w 1993 r.)
- **wos/t002/2#3** wzór: pozytywny skutek: spadek inflacji
  - AI: pozytywny skutek reform: spadek inflacji z 586% w 1990 r. do 35% w 1993 r. (stabilizacja gospodarki i pieniądza)
- **wos/t002/2#5** wzór: spadek inflacji; wzrost bezrobocia
  - AI: pozytywny skutek: spadek inflacji z 586% w 1990 r. do 35% w 1993 r.; negatywny skutek: wzrost bezrobocia z 6,5% do ponad 16%; odwołanie do danych z wykresów
- **wos/t002/2#4** wzór: pozytywny – spadek inflacji; negatywny – wzrost bezrobocia
  - AI: Spadek inflacji powinien być wskazany jako skutek pozytywny (stabilizacja gospodarki, z 586% w 1990 do 35% w 1993).; Wzrost bezrobocia powinien być wskazany jako skutek negatywny (z 6,5% do 16,4%, m.in. przez likwidację nierentownych zakładów).
- **wos/u002/1#2** wzór: różnica w większości potrzebnej do odwołania rządu
  - AI: Druga różnica: w Polsce potrzebna jest bezwzględna większość ustawowej liczby posłów (231), a w Q zwykła większość (lub 46 posłów składających wniosek, głosowanie nie wcześniej niż po 7 dniach)
- **wos/u002/1#3** wzór: różnica: konstruktywne wotum nieufności w Polsce
  - AI: Różnica dotycząca konstruktywnego wotum nieufności: w Polsce wniosek musi wskazywać kandydata na Prezesa Rady Ministrów, w Q nie trzeba wskazywać następcy.
- **wos/u002/1#4** wzór: dwie różnice: konstruktywność wotum, wymagana większość
  - AI: różnica: w Polsce wotum nieufności jest konstruktywne (wniosek wskazuje kandydata na premiera), w Q nie trzeba wskazywać następcy; różnica: w Polsce wymagana jest bezwzględna większość ustawowej liczby posłów (231), w Q zwykła większość; błędna informacja, że w Q rząd odwołuje prezydent
- **wos/u002/1#5** wzór: dwie konkretne różnice w zasadach odwołania rządu
  - AI: Różnica: w Polsce wotum nieufności jest konstruktywne (wniosek wskazuje kandydata na premiera), w Q nie trzeba wskazywać następcy; Różnica: w Polsce potrzebna jest bezwzględna większość ustawowej liczby posłów (231), w Q wystarczy zwykła większość
- **wos/g004/3#4** wzór: działanie z zakresu rynku pracy
  - AI: Działanie państwa dotyczące rynku pracy, np. zachęty do dłuższej aktywności zawodowej, aktywizacja kobiet i seniorów lub polityka migracyjna
- **wos/g004/3#3** wzór: działanie z zakresu polityki rodzinnej
  - AI: Działanie z zakresu polityki rodzinnej, np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie, programy mieszkaniowe
- **wos/g004/3#5** wzór: działanie dotyczące rynku pracy; działanie dotyczące polityki rodzinnej
  - AI: Działanie dotyczące rynku pracy, np. zachęty do dłuższej aktywności zawodowej, aktywizacja kobiet i seniorów, polityka migracyjna; Działanie z zakresu polityki rodzinnej, np. świadczenia na dzieci, żłobki, ulgi podatkowe, urlopy rodzicielskie, programy mieszkaniowe