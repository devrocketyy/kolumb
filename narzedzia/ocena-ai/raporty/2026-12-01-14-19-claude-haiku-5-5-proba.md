# Test oceny AI — claude-haiku-5-5 (effort low), część proba

2026-12-01T14:19:35.069Z · tokeny 469762/61830 · koszt 0.29 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 192 | 96.4% | 0.5% | 0.5% | 3.1% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 40 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 40 | 92.5% | 0.0% | 0.0% | 7.5% | 0 |
| geografia | 40 | 92.5% | 2.5% | 2.5% | 5.0% | 0 |
| historia | 36 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos | 36 | 97.2% | 0.0% | 0.0% | 2.8% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| oblicz | 35 | 91.4% | 2.9% | 2.9% | 5.7% | 0 |
| podaj | 58 | 96.6% | 0.0% | 0.0% | 3.4% | 0 |
| porownaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| przyporzadkuj | 18 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| rozstrzygnij | 16 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wyjasnij | 51 | 98.0% | 0.0% | 0.0% | 2.0% | 0 |
| wykaz | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 80 | 98.8% | 0.0% | 0.0% | 1.3% | 0 |
| 2 | 100 | 96.0% | 1.0% | 1.0% | 3.0% | 0 |
| 3 | 12 | 83.3% | 0.0% | 0.0% | 16.7% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| inna | 192 | 96.4% | 0.5% | 0.5% | 3.1% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 13 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/przyporzadkuj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 18 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| chemia/podaj | 13 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| geografia/oblicz | 13 | 92.3% | 7.7% | 7.7% | 0.0% | 0 |
| geografia/podaj | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| geografia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| historia/argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/przyporzadkuj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/wyjasnij | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 14 | 92.9% | 0.0% | 0.0% | 7.1% | 0 |
| wos/porownaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/przyporzadkuj | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/wyjasnij | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 16 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/2pkt | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 16 | 93.8% | 0.0% | 0.0% | 6.3% | 0 |
| chemia/2pkt | 20 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| chemia/3pkt | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| geografia/1pkt | 16 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 20 | 90.0% | 5.0% | 5.0% | 5.0% | 0 |
| geografia/3pkt | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| historia/1pkt | 16 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/1pkt | 16 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/2pkt | 20 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 7 | 42.9% | 14.3% | 14.3% | 42.9% | 0 |
| nie | 185 | 98.4% | 0.0% | 0.0% | 1.6% | 0 |

## Rozbieżności
- **chemia/2026-czerwiec/8#3** wzór 1/3, AI 0/3 — „v = 1,10 i ≈ 0,40.”
  - AI: Uczeń podał tylko dwie wartości szybkości z tabeli, zgodne z kluczem, ale nie wyznaczył wykładników reakcji, nie zapisał równania kinetyki i nie obliczył stałej k z jednostką. Brakuje więc metody i wyniku, a za same odczytane wartości punktów nie przyznaje się w tym zadaniu.
- **geografia/2023-czerwiec/26#2** wzór 2/3, AI 1/3 — „Atuty: wyżyna z głębokimi dolinami i obfite opady monsunowe.”
  - AI: Podajesz dwa poprawne atuty przyrodnicze: wyżynę z głębokimi dolinami oraz obfite opady monsunowe, ale bez wyjaśnienia, jak wpływają na budowę tamy. Brak też jakiegokolwiek wykazania, dlaczego szybkie napełnianie zbiornika szkodziło Egiptowi, a to drugi element polecenia.
- **chemia/b-umiejetnosci-03/1#2** wzór 1/1, AI 0/1 — „Węglan wapnia to osad, więc zapisujemy go w całości: CaCO₃ + 2H⁺ → Ca²⁺ + H₂O + CO₂↑.”
  - AI: Nie wskazałeś wprost błędu w zapisie jonowym (choć sens jest zbliżony, to nie napisałeś, co było błędne). Twój poprawny zapis reakcji jest zgodny z kluczem, ale uzasadnienie 'osad' jest niepełne: CaCO₃ jest trudno rozpuszczalny i nie rozpisujemy go na jony, a w zadaniu trzeba było jasno wskazać błąd z poprawnym zapisem. Odpowiedź jest zatem merytorycznie poprawna co do zapisu, ale nie spełnia pełnego polecenia w zakresie wskazania błędu.
- **chemia/b-stechiometria-67/1#3** wzór 1/2, AI 0/2 — „n(C₂H₂) = 1 mol, więc n(CaC₂) = 1 mol i m = 64 g. 64/80 = 0,8, czyli 8%.”
  - AI: Obliczenie n(C₂H₂) = 1 mol jest poprawne, ale wynik końcowy to 8% zamiast 80%, a jednostka i sposób podania wyniku są błędne (0,8 to 80%, nie 8%). Zabrakło też poprawnego przeliczenia masy na procent, więc żaden z dwóch wymaganych elementów nie jest w pełni poprawny.
- **geografia/b-hydrosfera-36/1#4** wzór 0/2, AI 2/2 — „Ok. 73 m.”
  - AI: Wynik 73 m jest poprawny: 26,5 mln km³ podzielone przez 361 mln km² daje ok. 0,073 km, czyli ok. 73 m, z właściwą jednostką. Zasady nie precyzują dwóch elementów, a poprawny wynik z jednostką zwykle wystarcza, więc przyznaję pełne 2 pkt.
- **geografia/b-czlowiek-02/2#3** wzór 1/2, AI 0/2 — „Zalesianie gruntów porolnych oraz wycinka lasów pod osiedla.”
  - AI: Pierwsza przyczyna, zalesianie gruntów porolnych, jest poprawna. Druga, wycinka lasów pod osiedla, jest błędna, bo wycinka zmniejsza lesistość i przeczy wzrostowi lesistości, o który pytano. Obok poprawnej informacji podano błędną, więc odpowiedź nie otrzymuje punktów.
- **wos/p002/1#3** wzór 1/2, AI 0/2 — „A – 2, B – 2, C – 1, D – 0.”
  - AI: Podano poprawny podział mandatów (A–2, B–2, C–1, D–0), ale bez żadnych obliczeń, a polecenie wyraźnie wymagało zapisania obliczeń. Zgodnie z zasadami 1 pkt przysługuje za poprawny podział bez obliczeń, a więc przy 2 pkt maksymalnie 1 pkt; uczeń nie zapisał jednak żadnych ilorazów, więc nie spełnia nawet tego kryterium dla 1 pkt wprost, ponieważ zasady przewidują 1 pkt za poprawny podział bez obliczeń.

## „Czego zabrakło” — do przeglądu
- **biologia/b-genetyka-21/2#3** wzór: rodzice, z których powstają wyłącznie osobniki R_P_ (np. RRpp × rrPP)
  - AI: Genotypy rodziców, z których wszystkie potomstwo ma genotyp R_P_ (np. RRPP × RRPP lub RRPP × RRPp itp.).
- **biologia/b-genetyka-21/2#4** wzór: rodzice dający tylko grzebień orzechowy (np. RRpp × rrPP)
  - AI: Rodzice muszą mieć allel R i allel P (np. RRPP × RRPP lub RRPP × RrPP), aby każdy potomek miał co najmniej jeden R i co najmniej jeden P.; Uczeń nie uwzględnił, że dla grzebienia orzechowego potrzebne są oba geny w postaci dominującej.
- **biologia/b-ewolucja-ekologia-44/1#4** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: Nazwa właściwa: ubarwienie ostrzegawcze (aposematyzm)
- **biologia/b-ewolucja-ekologia-44/1#3** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: Poprawna nazwa: ubarwienie ostrzegawcze (aposematyzm).
- **biologia/b-fizjologia-49/1#3** wzór: skutek: mutacje w genach kontrolujących podziały prowadzą do niekontrolowanych podziałów
  - AI: nienaprawione mutacje w genach kontrolujących podziały komórkowe; niekontrolowane podziały melanocytów prowadzące do nowotworu
- **biologia/b-fizjologia-49/1#4** wzór: uszkodzenie DNA; niekontrolowane podziały komórek
  - AI: uszkodzenie DNA przez promieniowanie UV (np. dimery tyminy); nienaprawione mutacje w genach kontrolujących podziały komórek; niekontrolowane podziały melanocytów prowadzące do nowotworu
- **biologia/b-biochemia-29/1#3** wzór: wniosek: nie, bo za mało lizyny (27 < 45 mg/g)
  - AI: Poprawne rozstrzygnięcie: nie, białko pszenicy nie jest pełnowartościowe.; Uwzględnienie lizyny: 27 mg/g przy zapotrzebowaniu 45 mg/g, czyli za mało lizyny.
- **biologia/b-biochemia-29/1#4** wzór: wskazanie lizyny i wartości z tabeli (27 wobec 45 mg/g)
  - AI: wskazanie konkretnego aminokwasu (lizyny) jako niedoboru; porównanie zawartości lizyny w pszenicy (27 mg/g) z zapotrzebowaniem wzorca (45 mg/g) na podstawie tabeli
- **biologia/b-genetyka-37/1#2** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB powinna wynosić po 10% (20 cM = 20% rekombinacji, po 10% na każdą gametę).
- **biologia/b-genetyka-37/1#3** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB powinna wynosić po 10%, a nie po 20%.
- **biologia/b-genetyka-37/1#4** wzór: rodzicielskie AB i ab – po 40%; zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet rodzicielskich AB i ab: po 40% (zamiast 25%).; Częstość gamet zrekombinowanych Ab i aB: po 10% (zamiast 25%).
- **biologia/b-genetyka-37/1#5** wzór: gamety zrekombinowane Ab i aB po 10%; częstość 40%
  - AI: Częstość gamet rodzicielskich AB i ab: 40% (nie 50%); Gamety zrekombinowane Ab i aB, każda po 10%
- **biologia/b-ewolucja-ekologia-51/1#3** wzór: widelnice wymagają czystej, natlenionej wody; rurecznik toleruje zanieczyszczenia
  - AI: Wskazanie, że widelnice (stenobionty) wymagają czystej, natlenionej wody i dlatego zniknęły; Odniesienie do rurecznika jako organizmu tolerującego zanieczyszczenia, np. ściekami z fermy
- **biologia/b-ewolucja-ekologia-51/1#4** wzór: wniosek: woda jest zanieczyszczona; rurecznik toleruje zanieczyszczenia
  - AI: wniosek, że zmiana składu świadczy o zanieczyszczeniu wody; informacja, że rurecznik jest organizmem tolerującym zanieczyszczenia (pojawił się w miejsce widelnic)
- **biologia/b-ewolucja-ekologia-51/1#5** wzór: zanieczyszczenie wody jako przyczyna zmiany składu
  - AI: Widelnice są wrażliwe i wymagają czystej, natlenionej wody (stenobionty).; Zmiana składu świadczy o zanieczyszczeniu wody, np. ściekami z fermy.; Rurecznik toleruje zanieczyszczenia.
- **biologia/b-fizjologia-58/1#3** wzór: niemowlęta mają małą szansę kontaktu z zakażonym
  - AI: wyjaśnienie, dlaczego niemowlęta są chronione (mają małą szansę kontaktu z zakażonym w otoczeniu, bo wokół brak podatnych osób)
- **biologia/b-fizjologia-58/1#4** wzór: brak podatnych osób – wirus nie może się szerzyć
  - AI: Wyjaśnienia, że wirus nie może się szerzyć, bo prawie wszyscy w otoczeniu są odporni (brak podatnych osób)
- **biologia/b-fizjologia-58/1#5** wzór: brak krążenia wirusa gdy prawie wszyscy są odporni
  - AI: Wyjaśnienie, że przy wysokim odsetku zaszczepionych wirus nie ma jak się szerzyć (brak podatnych osób w otoczeniu).; Wniosek, że niemowlęta mają małą szansę kontaktu z zakażonym.
- **biologia/b-biochemia-06/1#3** wzór: Trommer: 1 – ujemny, 3 – dodatni
  - AI: Próba Trommera w probówce 1: skrobia nie jest cukrem redukującym, wynik powinien być ujemny, a nie dodatni.; Próba Trommera w probówce 3: po hydrolizie skrobi przez ślinę powstają cukry redukujące (maltoza), więc wynik powinien być dodatni.
- **biologia/b-biochemia-06/1#4** wzór: Lugol: 1 – dodatni, 2 i 3 – ujemny
  - AI: Lugol w probówce 1 – powinien być dodatni (granatowe zabarwienie ze skrobią), a podano ujemny; Lugol w probówce 2 – powinien być ujemny (brak skrobi), a podano dodatni; Lugol w probówce 3 – powinien być ujemny lub słabszy (skrobia zhydrolizowana przez ślinę), a podano dodatni
- **biologia/b-biochemia-06/1#5** wzór: oba wyniki prób
  - AI: Lugol: probówka 1 powinna być dodatnia (granatowe zabarwienie skrobi), a nie ujemna; Lugol: probówki 2 i 3 powinny być ujemne lub słabsze, a nie dodatnie; Trommer: probówka 1 powinna być ujemna, a nie dodatnia; Trommer: probówki 2 i 3 powinny być dodatnie, a nie ujemne
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: zapis krzyżówki z gametami rodziców (bM, bm × Bm, bm); wynik liczbowy: prawdopodobieństwo 25% (1/4) dla czekoladowego marmurkowego szczenięcia (bbMm)
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm i samiec Bbmm; schemat krzyżówki z gametami (bM, bm; Bm, bm); genotypy potomstwa (BbMm, Bbmm, bbMm, bbmm)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: wykładniki reakcji (rząd względem NO równy 2, względem O₂ równy 1) z uzasadnieniem; równanie v = k·[NO]²·[O₂] i jego przekształcenie do k; obliczona wartość k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z jednostką
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: Genotyp samicy: bbMm (czekoladowa to bb, marmurkowa to M_).; Krzyżówka z gametami samicy (bM, bm) i samca (Bm, bm) oraz genotypami potomstwa.; Poprawny wynik: 25% szczeniąt czekoladowych marmurkowych (bbMm).
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: uzupełnienie tabeli (v dla c(NO) = 0,056 M i 0,034 M); poprawny wykładnik przy [NO] (równy 2); poprawny wykładnik przy [O₂] (równy 1) w zapisie wzoru; poprawna wartość k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: Jednostka stałej szybkości k: dm⁶·mol⁻²·s⁻¹; Jawne wskazanie wykładników reakcji (rząd 2 względem NO i rząd 1 względem O₂) w tekście
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: Atut przyrodniczy 1: wyżyna z głębokimi dolinami; Atut przyrodniczy 2: źródła rzek i duże opady monsunowe
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: Wyjaśnienia, dlaczego wyżyna z głębokimi dolinami i opady sprzyjają budowie tamy (np. wąskie doliny to tańsze zapory, stały dopływ wody do zbiornika); Wykazania, że szybkie napełnianie zmniejsza przepływ Nilu, co ogranicza wodę do nawadniania i dla Asuanu w Egipcie
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: Atut: wyżyna z głębokimi dolinami (np. wysoka Etiopia z wąskimi dolinami nadającymi się pod zaporę); Atut: źródła rzek i duże opady monsunowe (zasilanie zbiornika wodą); Wyjaśnienie: szybkie napełnianie zbiornika zmniejsza przepływ Nilu, co ogranicza wodę do nawadniania w Egipcie i dla Asuanu
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawny znak SEM: +0,44 V (zamiast −0,44 V)
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: Poprawna wartość SEM: 0,44 V
- **chemia/b-nieorganiczne-14/1#3** wzór: z −III na +II
  - AI: poprawny końcowy stopień utlenienia azotu w NO: +II (zamiast +IV)
- **chemia/b-nieorganiczne-14/1#4** wzór: kierunek zmiany: z −III na +II
  - AI: Poprawny kierunek zmiany: z −III na +II (utlenienie azotu).
- **chemia/b-roztwory-wodne-19/1#3** wzór: zapis jonowy
  - AI: Rozpisanie mocnych elektrolitów na jony: Ba²⁺ + 2OH⁻ i 2H⁺ + SO₄²⁻; Jony widzów nie są wymagane, ale pełne równanie jonowe musi zawierać jony z substratów
- **chemia/b-roztwory-wodne-19/1#4** wzór: współczynniki 2OH⁻, 2H⁺, 2H₂O
  - AI: współczynnik 2 przy OH⁻ i H⁺ (po lewej stronie są dwa jony OH⁻ i dwa jony H⁺); współczynnik 2 przy H₂O po prawej stronie; zbilansowanie ładunków i liczby atomów w równaniu
- **chemia/b-umiejetnosci-03/1#3** wzór: poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
  - AI: Poprawny zapis reakcji: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
- **chemia/b-umiejetnosci-03/1#4** wzór: CaCO₃ nie rozpisuje się na jony (trudno rozpuszczalny)
  - AI: Wskazanie, że CaCO₃ jest trudno rozpuszczalny i nie należy go zapisywać jako jonów CO₃²⁻ i Ca²⁺; Poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny wynik zawartości procentowej CaC₂: 80%, a nie 8%; Poprawne przeliczenie ułamka 0,8 na procenty (0,8 · 100% = 80%)
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: przeliczenie objętości etynu 22,4 dm³ na liczbę moli (1 mol w w. n.); wyznaczenie masy CaC₂ z reakcji CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ (m = 64 g); poprawny wynik zawartości procentowej: 64/80 · 100% = 80%
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Obliczenie masy CaC₂ na podstawie objętości etynu (22,4 dm³ to 1 mol C₂H₂, czyli 1 mol CaC₂ = 64 g); Wyliczenie zawartości procentowej: 64 g / 80 g · 100%
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Wartość stałej dysocjacji Ka = 2·10⁻⁵
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: Poprawna wartość pKa = 4,7 (przy pH = 5,0 i stosunku stężeń soli do kwasu 2:1 z równania Hendersona–Hasselbalcha pKa = pH − log(2) ≈ 4,7).; Poprawna wartość Ka = 2·10⁻⁵ (Ka = 10^(−pKa)).
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (zamiast 5); Ka = 2·10⁻⁵ (zamiast 10⁻⁵)
- **chemia/b-roztwory-wodne-42/1#3** wzór: uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)
  - AI: uzasadnienie odczynu roztworu I (hydroliza kationu NH₄⁺ z wytworzeniem jonów H₃O⁺); uzasadnienie odczynu roztworu II (hydroliza anionu CH₃COO⁻ z wytworzeniem jonów OH⁻)
- **chemia/b-roztwory-wodne-42/1#4** wzór: I – kwasowy; II – zasadowy; uzasadnienie hydrolizą
  - AI: odczyn kwasowy roztworu I (hydroliza kationu NH4+); odczyn zasadowy roztworu II (hydroliza anionu CH3COO-); poprawne uzasadnienie dla I i II oparte na hydrolizie soli
- **chemia/b-wiazania-02/1#3** wzór: trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa
  - AI: Wyjaśnienie trendu dla H₂S → H₂Te: wzrost masy i rozmiaru cząsteczek prowadzi do silniejszych oddziaływań van der Waalsa i wyższych temperatur wrzenia.
- **chemia/b-roztwory-wodne-42/1#5** wzór: odczyn każdego roztworu; uzasadnienie dla I i II
  - AI: odczyn roztworu I (kwasowy); odczyn roztworu II (zasadowy); uzasadnienie dla I: hydroliza kationu NH4+ daje jony H3O+; uzasadnienie dla II: hydroliza anionu CH3COO- daje jony OH-
- **chemia/b-wiazania-02/1#4** wzór: anomalia wody: wiązania wodorowe
  - AI: wyjaśnienie anomalii wody: tworzenie wiązań wodorowych (silnie elektroujemny O)
- **chemia/b-wiazania-02/1#5** wzór: wiązania wodorowe; rosnące oddziaływania van der Waalsa
  - AI: wiązania wodorowe między cząsteczkami wody jako przyczyna anomalii; wzrost masy i rozmiaru cząsteczek od H₂S do H₂Te; silniejsze oddziaływania van der Waalsa w kierunku H₂S → H₂Te jako przyczyna wzrostu temperatury wrzenia
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: Poprawny wynik końcowy: ok. 18% (30 TWh / 165 TWh); Przeliczenie jednostek: 30 000 GWh to 30 TWh, a produkcja Polski podana jest w TWh
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: poprawny wynik ok. 18% (30 TWh / 165 TWh)
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5), a nie 35 lat.
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Poprawny czas podwojenia dla kraju A: 70 lat; Poprawny czas podwojenia dla kraju B: 20 lat
- **geografia/b-mapa-83/2#4** wzór: przykład analizy strefy wpływu (np. hałas)
  - AI: Wskazania zastosowania analizy buforowej, np. policzenia budynków lub obszarów chronionych w strefie 500 m od drogi.
- **geografia/b-mapa-83/2#3** wzór: konkretny przykład zastosowania bufora
  - AI: Konkretny przykład analizy, np. ocena liczby budynków lub obszarów chronionych w strefie hałasu drogi; Opis zastosowania bufora 500 m do wskazania obiektów w jego zasięgu
- **geografia/b-ludnosc-01/3#3** wzór: saldo migracji +30 tys. przewyższa ubytek naturalny −20 tys.
  - AI: Rozstrzygnięcie: liczba ludności wzrosła (odpowiedź „nie” jest błędna).; Uwzględnienie salda migracji: 60 tys. imigrantów minus 30 tys. emigrantów = +30 tys.; Porównanie salda migracji z ubytkiem naturalnym (−20 tys.) i wniosek o wzroście.
- **geografia/b-ludnosc-01/3#4** wzór: uwzględnienie emigracji i ubytku naturalnego
  - AI: Saldo migracji: 60 tys. przyjazdów minus 30 tys. wyjazdów, czyli +30 tys.; Saldo naturalne: 400 tys. urodzeń minus 420 tys. zgonów, czyli −20 tys.; Wniosek, że dodatnie saldo migracji przewyższa ubytek naturalny, więc ludność wzrosła.
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: Wynik podany w złej jednostce: 0,0734 km to ok. 73 m, a nie 73 cm.; Brak poprawnego wyniku końcowego w metrach zaokrąglonego do 1 m.
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: —
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: Poprawna metoda: objętość lądolodu podzielona przez powierzchnię oceanów (a nie odwrotnie).; Poprawny wynik: ok. 0,073 km, czyli ok. 73 m po zaokrągleniu.
- **geografia/b-czlowiek-02/2#4** wzór: dwie przyczyny wzrostu lesistości
  - AI: Przyczyna poprawna merytorycznie, np. zalesianie słabych gruntów porolnych lub programy zwiększania lesistości.; Druga poprawna przyczyna, np. ochrona lasów lub spadek powierzchni upraw rolnych.
- **geografia/b-czlowiek-02/2#5** wzór: zalesianie gruntów porolnych; programy zwiększania lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości; ochrona lasów; spadek powierzchni upraw rolnych
- **geografia/b-czlowiek-02/2#3** wzór: druga przyczyna: programy zwiększania lesistości, ochrona lasów
  - AI: Druga przyczyna wzrostu lesistości, np. programy zwiększania lesistości, ochrona lasów lub spadek powierzchni upraw rolnych.
- **geografia/b-atmosfera-32/2#3** wzór: Londyn – Prąd Północnoatlantycki, wiatry zachodnie
  - AI: wpływ Oceanu Atlantyckiego na Londyn; ciepły Prąd Północnoatlantycki; wiatry zachodnie niosące łagodne powietrze oceaniczne
- **geografia/b-atmosfera-32/2#2** wzór: Moskwa – wpływ mas kontynentalnych / wyż azjatycki
  - AI: wiatry zachodnie przenoszące łagodne powietrze oceaniczne nad Londyn; położenie Moskwy w głębi kontynentu i wpływ mroźnych mas kontynentalnych (wyż azjatycki)
- **geografia/b-atmosfera-32/2#4** wzór: wpływ Atlantyku i prądu; wpływ kontynentu na Moskwę
  - AI: wpływ Atlantyku i ciepłego Prądu Północnoatlantyckiego na Londyn; wpływ wiatrów zachodnich niosących łagodne powietrze oceaniczne; wpływ położenia Moskwy w głębi kontynentu i mroźnych mas kontynentalnych (wyż azjatycki)
- **geografia/b-atmosfera-32/2#5** wzór: oba elementy: wpływ oceaniczny i kontynentalny
  - AI: wpływ ciepłego Prądu Północnoatlantyckiego i łagodnego powietrza oceanicznego na Londyn; wpływ położenia Moskwy w głębi kontynentu i mroźnych mas powietrza kontynentalnego (wyż azjatycki)
- **geografia/b-hydrosfera-18/2#2** wzór: w suchym klimacie parowanie przewyższa dopływ
  - AI: Wyjaśnienie, że w suchym klimacie parowanie przewyższa dopływ wody, co prowadzi do wysychania jeziora
- **geografia/b-hydrosfera-18/2#3** wzór: pobór wody z rzek do nawadniania
  - AI: pobieranie wody z Amu-darii i Syr-darii do nawadniania pól bawełny; wskazanie, że to działalność człowieka ograniczyła dopływ wody do jeziora
- **geografia/b-hydrosfera-18/2#4** wzór: nawadnianie z rzek Amu-darii i Syr-darii; parowanie większe niż dopływ
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny; parowanie przewyższające dopływ wody w suchym klimacie, prowadzące do wysychania jeziora
- **geografia/b-hydrosfera-18/2#5** wzór: nawadnianie pól; parowanie większe niż dopływ
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny; parowanie przewyższające dopływ wody w suchym klimacie
- **historia/h-xix-wiek-45/2#4** wzór: Królestwo Polskie (Kongresowe)
  - AI: Królestwo Polskie (Kongresowe)
- **historia/h-xix-wiek-45/2#3** wzór: Królestwo Polskie (Kongresowe)
  - AI: Królestwo Polskie (Kongresowe) – podano błędną nazwę państwa
- **historia/h-polska-po-1945-06/1#3** wzór: uzasadnienie odwołujące się do tekstu (zabójstwo w 1984 r. przez SB)
  - AI: uzasadnienie odwołujące się do tekstu; wskazanie porwania i zamordowania ks. Popiełuszki przez funkcjonariuszy SB w październiku 1984 r.; wniosek, że przemoc trwała po stanie wojennym
- **historia/h-polska-po-1945-06/1#4** wzór: nie – przemoc trwała (zabójstwo w 1984 r.)
  - AI: Poprawne rozstrzygnięcie: nie, aparat bezpieczeństwa nadal stosował przemoc.; Odwołanie do tekstu: porwanie i zamordowanie kapelana przez funkcjonariuszy SB w 1984 r.
- **historia/h-xix-wiek-57/1#3** wzór: B – Matejko; C – Sienkiewicz
  - AI: B – Jan Matejko (podano Sienkiewicza); C – Henryk Sienkiewicz (podano Matejkę)
- **historia/h-xix-wiek-57/1#4** wzór: A – Chopin; B – Matejko
  - AI: A – Fryderyk Chopin (podano Matejkę); B – Jan Matejko (podano Chopina)
- **historia/h-starozytnosc-26/1#3** wzór: wyjaśnienie, jak zasada działa we współczesnym prawie
  - AI: wyjaśnienie, na czym polega obowiązywanie zasady B we współczesnym prawie; odwołanie do wyłączenia sędziego ze sprawy (np. gdy jest stroną lub spokrewniony ze stroną)
- **historia/h-starozytnosc-26/1#4** wzór: poprawne wyjaśnienie zasady
  - AI: Wybór zasady zgodnej z kluczem (B lub C); Wyjaśnienie, jak zasada obowiązuje we współczesnym prawie (np. wyłączenie sędziego ze sprawy, prawo stron do przedstawienia stanowiska)
- **historia/h-starozytnosc-59/1#3** wzór: trybuni ludowi
  - AI: obrońcy plebejuszy: trybuni ludowi (zamiast edylów)
- **historia/h-starozytnosc-59/1#4** wzór: senat
  - AI: rada – właściwie senat, a nie zgromadzenie ludowe
- **historia/h-starozytnosc-59/1#5** wzór: konsulowie; senat; trybuni ludowi
  - AI: Najwyżsi urzędnicy: konsulowie (uczeń podał królów – błędnie); Rada: senat (uczeń podał radę starszych – nie jest to właściwa nazwa); Obrońcy plebejuszy: trybuni ludowi (uczeń podał cenzorów – błędnie)
- **historia/h-xviii-wiek-06/2#3** wzór: druga wewnętrzna przyczyna (np. prywata magnatów, słaba armia)
  - AI: druga wewnętrzna przyczyna upadku, np. mała armia i słaby skarb, prywata magnatów lub zdrada (Targowica); wyjaśnienia, jak liberum veto przyczyniło się do upadku państwa
- **historia/h-xviii-wiek-06/2#4** wzór: druga przyczyna wewnętrzna (atak Rosji jest zewnętrzny)
  - AI: Druga wewnętrzna przyczyna: słabość armii i skarbu, prywata magnatów lub zdrada (Targowica).
- **historia/h-xviii-wiek-06/2#5** wzór: dwie przyczyny wewnętrzne
  - AI: przyczyna wewnętrzna 1: liberum veto i słabość władzy (anarchia); przyczyna wewnętrzna 2: mała armia i skarb, prywata magnatów lub zdrada (Targowica)
- **historia/h-ii-wojna-28/1#4** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy
- **historia/h-ii-wojna-28/1#3** wzór: C – Antonina i Jan Żabińscy
  - AI: C: Antonina i Jan Żabińscy (zamiast Wandy Półtawskiej)
- **historia/h-ii-wojna-28/1#5** wzór: A – Sendlerowa; B – Ulmowie; C – Żabińscy
  - AI: A – Irena Sendlerowa; B – Ulmowie; C – Antonina i Jan Żabińscy
- **historia/h-sredniowiecze-79/2#3** wzór: argument za
  - AI: Argument za tezą: prestiż dynastii Jagiellonów lub wpływy w Europie Środkowej
- **historia/h-sredniowiecze-79/2#2** wzór: argument przeciw
  - AI: Argument przeciw tezie, np. Polska nie zyskała nowych ziem mimo unii dynastycznej; Argument przeciw tezie, np. angażowanie sił w cudze sprawy lub szybkie przejęcie tronów przez Habsburgów po 1526 r.
- **historia/h-sredniowiecze-79/2#4** wzór: konkretny argument za; konkretny argument przeciw
  - AI: argument za tezą (prestiż dynastii lub wpływy w Europie Środkowej); argument przeciw tezie (np. brak zyskanych ziem, zaangażowanie w cudze sprawy lub przejęcie tronów przez Habsburgów)
- **historia/h-sredniowiecze-79/2#5** wzór: poprawny argument za; poprawny argument przeciw
  - AI: Za: prestiż dynastii lub wpływy w Europie Środkowej (np. obsadzanie tronów Czech, Węgier, Litwy).; Przeciw: Polska nie zyskała ziem, a trony węgierski i czeski przejęli Habsburgowie po 1526 r.; Przeciw: angażowanie sił Polski w cudze sprawy (np. na rzecz innych dynastii).
- **wos/t034/3#3** wzór: drugie kryterium (np. gospodarność, celowość, rzetelność)
  - AI: drugie kryterium kontroli NIK (np. gospodarność, celowość lub rzetelność)
- **wos/t034/3#4** wzór: dwa kryteria: legalność, gospodarność, celowość, rzetelność
  - AI: legalność; gospodarność; celowość; rzetelność
- **wos/u2-109/1#3** wzór: uzasadnienie: prawa traci tylko osoba z orzeczeniem sądu
  - AI: Uzasadnienia, że sam pobyt w zakładzie karnym nie odbiera prawa wybierania; Wskazania, że prawo traci wyłącznie osoba, wobec której sąd orzekł pozbawienie praw publicznych lub wyborczych albo ubezwłasnowolnienie (art. 62 ust. 2 Konstytucji)
- **wos/u2-109/1#4** wzór: tak – prawa nie traci się samym pobytem w więzieniu
  - AI: poprawne rozstrzygnięcie: osoba odbywająca karę pozbawienia wolności może głosować; wskazanie, że prawo wybierania tracą tylko osoby pozbawione praw wyborczych/publicznych prawomocnym orzeczeniem sądu lub ubezwłasnowolnione; odwołanie do art. 62 ust. 2 Konstytucji
- **wos/m203/1#3** wzór: A – G7; B – G20
  - AI: A – powinno być G7, a nie G20; B – powinno być G20, a nie G7
- **wos/m203/1#4** wzór: A – G7; C – BRICS
  - AI: A – G7 (podano BRICS); C – BRICS (podano G7)
- **wos/o2-15/2#3** wzór: znaczenie dla społeczeństwa obywatelskiego (kapitał społeczny, samodzielność obywateli)
  - AI: wyjaśnienie, jak aktywność wzmacnia więzi i zaufanie społeczne (kapitał społeczny); odwołanie do samodzielnego rozwiązywania problemów wspólnoty bez czekania na państwo; wskazanie, że działanie uczy współpracy i odpowiedzialności; odwołanie do materiału: wolontariat Mai w fundacji
- **wos/o2-15/2#4** wzór: znaczenie dla społeczeństwa obywatelskiego
  - AI: Wskazania, że aktywność ma charakter wolontariatu w organizacji pozarządowej; Wyjaśnienia znaczenia dla społeczeństwa obywatelskiego (kapitał społeczny, zaufanie, samoorganizacja obywateli); Odwołania do materiału: pomoc zwierzętom prowadzona przez fundację
- **wos/p002/1#5** wzór: obliczenia; podział mandatów
  - AI: Obliczenie ilorazów d'Hondta dla komitetów A, B, C i D; Wybór pięciu najwyższych ilorazów; Liczba mandatów dla każdego komitetu: A – 2, B – 2, C – 1, D – 0
- **wos/p002/1#4** wzór: A – 2, B – 2, C – 1, D – 0
  - AI: Poprawny podział mandatów: A – 2, B – 2, C – 1, D – 0.; Zapis ilorazów d'Hondta (np. dzielenie głosów przez 1, 2, 3 itd.) i wybór pięciu najwyższych wartości.
- **wos/p002/1#3** wzór: obliczenia (ilorazy d’Hondta)
  - AI: zapisanie ilorazów d'Hondta dla każdego komitetu (np. 42 000, 21 000, 14 000 itd.); wskazanie pięciu najwyższych ilorazów i przypisanie ich do komitetów; jakiegokolwiek zapisu obliczeń wymaganego w poleceniu
- **wos/t002/2#2** wzór: negatywny skutek: wzrost bezrobocia
  - AI: Negatywny skutek reform: gwałtowny wzrost bezrobocia (z 6,5% w 1990 r. do ponad 16% w 1993 r.) i jego przyczyny, np. likwidacja nierentownych zakładów i PGR
- **wos/t002/2#3** wzór: pozytywny skutek: spadek inflacji
  - AI: pozytywny skutek reform: szybki spadek inflacji (z 586% w 1990 r. do ok. 35% w 1993 r.)
- **wos/t002/2#4** wzór: pozytywny – spadek inflacji; negatywny – wzrost bezrobocia
  - AI: Pozytywny skutek: szybki spadek inflacji (stabilizacja gospodarki i pieniądza).; Negatywny skutek: gwałtowny wzrost bezrobocia (do ponad 16% w 1993 r.).
- **wos/t002/2#5** wzór: spadek inflacji; wzrost bezrobocia
  - AI: skutek pozytywny: szybki spadek inflacji (z kilkuset procent do ok. 35% w 1993 r.) jako stabilizacja gospodarki; skutek negatywny: gwałtowny wzrost bezrobocia (do ponad 16% w 1993 r.) wskutek likwidacji nierentownych zakładów i PGR
- **wos/u002/1#2** wzór: różnica w większości potrzebnej do odwołania rządu
  - AI: Różnica dotycząca wymaganej większości głosów: w Polsce większość ustawowej liczby posłów (231), w Q zwykła większość.
- **wos/u002/1#3** wzór: różnica: konstruktywne wotum nieufności w Polsce
  - AI: Brak drugiej różnicy: w Polsce wniosek o wotum nieufności musi wskazywać kandydata na Prezesa Rady Ministrów, a w państwie Q nie trzeba wskazywać nowego szefa rządu.
- **wos/u002/1#4** wzór: dwie różnice: konstruktywność wotum, wymagana większość
  - AI: Poprawna informacja, że w Q odwołuje parlament (zwykłą większością), a nie prezydent.; Różnica dotycząca konieczności wskazania następcy (konstruktywne wotum nieufności w Polsce).; Różnica dotycząca wymaganej większości (większość ustawowej liczby posłów, czyli 231 głosów, w Polsce wobec zwykłej większości w Q).
- **wos/u002/1#5** wzór: dwie konkretne różnice w zasadach odwołania rządu
  - AI: Różnica w charakterze wotum nieufności (w Polsce konstruktywne, wskazanie następcy; w Q bez wskazania następcy); Różnica w wymaganej większości (w Polsce większość ustawowej liczby posłów; w Q zwykła większość)
- **wos/g004/3#3** wzór: działanie z zakresu polityki rodzinnej
  - AI: Działanie z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie).
- **wos/g004/3#4** wzór: działanie z zakresu rynku pracy
  - AI: Działanie dotyczące rynku pracy, np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa kobiet i seniorów lub polityka migracyjna.
- **wos/g004/3#5** wzór: działanie dotyczące rynku pracy; działanie dotyczące polityki rodzinnej
  - AI: działanie dotyczące rynku pracy (np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa kobiet i seniorów, migracja zarobkowa); działanie z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie)