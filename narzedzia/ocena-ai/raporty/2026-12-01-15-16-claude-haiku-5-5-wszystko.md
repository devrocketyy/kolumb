# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T15:16:15.971Z · tokeny 1317281/131752 · koszt 0.73 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 423 | 96.7% | 0.0% | 0.7% | 2.6% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 100 | 97.0% | 0.0% | 1.0% | 2.0% | 0 |
| chemia | 82 | 95.1% | 0.0% | 1.2% | 3.7% | 0 |
| geografia | 84 | 94.0% | 0.0% | 0.0% | 6.0% | 0 |
| historia | 78 | 98.7% | 0.0% | 1.3% | 0.0% | 0 |
| wos | 79 | 98.7% | 0.0% | 0.0% | 1.3% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| oblicz | 47 | 87.2% | 0.0% | 4.3% | 8.5% | 0 |
| okresl | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| podaj | 134 | 97.0% | 0.0% | 0.0% | 3.0% | 0 |
| porownaj | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| przyporzadkuj | 18 | 94.4% | 0.0% | 0.0% | 5.6% | 0 |
| rozstrzygnij | 63 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 20 | 95.0% | 0.0% | 5.0% | 0.0% | 0 |
| wyjasnij | 89 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 23 | 91.3% | 0.0% | 0.0% | 8.7% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 224 | 99.1% | 0.0% | 0.0% | 0.9% | 0 |
| 2 | 187 | 95.7% | 0.0% | 1.1% | 3.2% | 0 |
| 3 | 12 | 66.7% | 0.0% | 8.3% | 25.0% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 412 | 96.6% | 0.0% | 0.7% | 2.7% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 71.4% | 0.0% | 14.3% | 14.3% | 0 |
| biologia/okresl | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 33 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/przyporzadkuj | 5 | 80.0% | 0.0% | 0.0% | 20.0% | 0 |
| biologia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 24 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wykaz | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 27 | 88.9% | 0.0% | 3.7% | 7.4% | 0 |
| chemia/opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/podaj | 30 | 96.7% | 0.0% | 0.0% | 3.3% | 0 |
| chemia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/uzasadnij | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/oblicz | 13 | 92.3% | 0.0% | 0.0% | 7.7% | 0 |
| geografia/podaj | 20 | 90.0% | 0.0% | 0.0% | 10.0% | 0 |
| geografia/rozstrzygnij | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wyjasnij | 31 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 13 | 84.6% | 0.0% | 0.0% | 15.4% | 0 |
| historia/argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/przyporzadkuj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 28 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/uzasadnij | 4 | 75.0% | 0.0% | 25.0% | 0.0% | 0 |
| historia/wyjasnij | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 32 | 96.9% | 0.0% | 0.0% | 3.1% | 0 |
| wos/porownaj | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/przyporzadkuj | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/rozstrzygnij | 20 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/uzasadnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/wyjasnij | 13 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 51 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/2pkt | 45 | 97.8% | 0.0% | 0.0% | 2.2% | 0 |
| biologia/3pkt | 4 | 50.0% | 0.0% | 25.0% | 25.0% | 0 |
| chemia/1pkt | 42 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 36 | 91.7% | 0.0% | 2.8% | 5.6% | 0 |
| chemia/3pkt | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| geografia/1pkt | 40 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/2pkt | 40 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/3pkt | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| historia/1pkt | 40 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 38 | 97.4% | 0.0% | 2.6% | 0.0% | 0 |
| wos/1pkt | 51 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/2pkt | 28 | 96.4% | 0.0% | 0.0% | 3.6% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 7 | 85.7% | 0.0% | 0.0% | 14.3% | 0 |
| nie | 416 | 96.9% | 0.0% | 0.7% | 2.4% | 0 |

## Rozbieżności
- **chemia/2025-maj/13#2** wzór 0/2, AI 1/2 — „x = 0,1, więc [N₂] = 0,1, [H₂] = 0,3, [NH₃] = 0,2. Kc = 0,2 / (0,1 · 0,3) = 6,67.”
  - AI: Poprawnie wyznaczyłeś x = 0,1 i stężenia równowagowe: [N₂] = 0,1, [H₂] = 0,3, [NH₃] = 0,2 mol·dm⁻³, więc ten element jest zaliczony. Wyrażenie na Kc jest błędne, bo pominąłeś wykładniki stechiometryczne: powinno być Kc = [NH₃]²/([N₂]·[H₂]³). Dlatego wynik 6,67 jest niepoprawny i nie dostajesz punktu za Kc.
- **geografia/2024-grudzien/10#3** wzór 1/2, AI 0/2 — „Wiatr wieje od niżu równikowego do wyżów zwrotnikowych, a odchyla go ruch obrotowy Ziemi.”
  - AI: Uczeń odwrócił kierunek wiatru: podał, że wieje od niżu równikowego do wyżów zwrotnikowych, co jest sprzeczne z kluczem (od wyżów zwrotnikowych do niżu równikowego), więc element baryczny nie jest zaliczony. Wskazanie ruchu obrotowego Ziemi jako czynnika odchylającego jest poprawne ogólnie, ale nie podaje kierunku odchylenia ani związku z siłą Coriolisa, więc nie spełnia kryterium astronomicznego w pełni, a jako ogólnik nie daje punktu.
- **geografia/2024-grudzien/25.2#2** wzór 1/1, AI 0/1 — „Silnie rozwinięty przemysł (np. na Śląsku) i usługi, które dają więcej miejsc pracy niż rolnictwo.”
  - AI: Zadanie wymaga pozaprzyrodniczego uwarunkowania niskiego udziału I sektora (rolnictwa) na południu Polski, np. rozdrobnionych gospodarstw, silnego przemysłu wydobywczego czy odpływu ludności do miast. Podany czynnik (silny przemysł i usługi dające miejsca pracy) jest co prawda pozaprzyrodniczy i w pewnym sensie wyjaśnia niski udział rolnictwa w zatrudnieniu, ale nie jest zgodny z kluczem; jego sformułowanie jest ogólne i nie wskazuje konkretnego uwarunkowania wymienionego w kluczu.
- **historia/2026-czerwiec/22#2** wzór 0/2, AI 1/2 — „Wtedy wrócił Piłsudski i Polska odzyskała niepodległość.”
  - AI: Uczeń podał jeden argument: powrót Piłsudskiego (10 XI 1918), co zgadza się z kluczem dotyczącym ziem polskich. Drugi argument o abdykacji Wilhelma II i rewolucji w Niemczech nie pojawia się, a ogólne stwierdzenie o odzyskaniu niepodległości nie wskazuje konkretnego elementu z materiału.
- **biologia/b-biochemia-06/1#4** wzór 1/2, AI 0/2 — „Lugol: 1 – ujemny, 2 – dodatni, 3 – dodatni. Trommer: 1 – ujemny, 2 – dodatni, 3 – dodatni.”
  - AI: Wynik próby Lugola jest w całości błędny: w probówce 1 (skrobia) powinien być dodatni, a nie ujemny, a w probówkach 2 i 3 wynik powinien być ujemny (lub słabszy w 3), a nie dodatni. Próba Trommera jest poprawna we wszystkich trzech probówkach, ale zasady przyznają punkt tylko za jeden poprawny element z dwóch, więc przy błędnym Lugolu odpowiedź otrzymuje 0 pkt, bo nie spełnia progu 1 pkt (poprawny jeden z dwóch elementów oznacza jeden z dwóch całych wyników – tu trzy wyniki Lugola są błędne, a Trommer w całości poprawny daje 1 pkt).
- **biologia/2025-czerwiec/19.2#3** wzór 1/3, AI 0/3 — „Prawdopodobieństwo wynosi 25%.”
  - AI: Uczeń podał wyłącznie wynik prawdopodobieństwa 25%, bez genotypów rodziców, bez krzyżówki i bez wskazania, który genotyp jest czekoladowym marmurkowym szczenięciem. Zgodnie z zasadami przyznaje się punkty za genotypy, krzyżówkę i wynik; obecny jest tylko wynik, więc brak elementów pozwalających na przyznanie punktów (0 pkt).
- **biologia/2025-czerwiec/19.2#4** wzór 0/3, AI 1/3 — „Samica BbMm, samiec Bbmm; prawdopodobieństwo 50%.”
  - AI: Podałeś genotypy, ale są błędne: samica czekoladowa marmurkowa to bbMm (nie BbMm), a samiec czarny jednolity to Bbmm. Krzyżówka nie została przedstawiona, a wynik 50% jest błędny – prawidłowo wynosi 25%. Przyznano 1 pkt za jeden element (genotypy są częściowo poprawne – samiec).
- **chemia/2026-czerwiec/8#3** wzór 1/3, AI 0/3 — „v = 1,10 i ≈ 0,40.”
  - AI: Uczeń podał tylko dwie wartości odczytane z wykresu, co jest zgodne z pierwszym elementem klucza, ale nie podał wzoru na szybkość reakcji, wykładników ani wartości stałej k z jednostką. Brak metody i obliczeń uniemożliwia przyznanie punktów za pozostałe elementy.
- **geografia/2023-czerwiec/26#2** wzór 2/3, AI 1/3 — „Atuty: wyżyna z głębokimi dolinami i obfite opady monsunowe.”
  - AI: Uczeń poprawnie podał dwa przyrodnicze atuty Etiopii (wyżynę z głębokimi dolinami i obfite opady monsunowe), ale nie wykazał, dlaczego szybkie napełnianie zbiornika szkodziło Egiptowi, więc brakuje części drugiej. Zgodnie z progami zasad: dwa czynniki bez wyjaśnienia dają 1 pkt.
- **chemia/b-stechiometria-67/1#3** wzór 1/2, AI 0/2 — „n(C₂H₂) = 1 mol, więc n(CaC₂) = 1 mol i m = 64 g. 64/80 = 0,8, czyli 8%.”
  - AI: Uczeń poprawnie wyznaczył n(C₂H₂) = 1 mol i n(CaC₂) = 1 mol, ale błędnie policzył zawartość procentową: 64/80 = 0,8 to 80%, a nie 8%. Wynik końcowy jest więc niepoprawny, a odpowiedź nie spełnia kryteriów pełnej ani częściowej poprawności.
- **geografia/b-przemysl-26/2#2** wzór 1/1, AI 0/1 — „Ok. 18%.”
  - AI: Wynik 18% jest zgodny z kluczem, ale uczeń podał tylko gołą odpowiedź końcową bez żadnych obliczeń i bez wskazania metody. Zgodnie z zasadami oceniania odpowiedź ma być poprawna, zgodna z poleceniem i z trafnym uzasadnieniem, a takiego uzasadnienia brak.
- **wos/p002/1#3** wzór 1/2, AI 0/2 — „A – 2, B – 2, C – 1, D – 0.”
  - AI: Uczeń podał poprawny podział mandatów (A–2, B–2, C–1, D–0), ale nie zapisał żadnych obliczeń, a polecenie wprost wymagało ich zapisania. Zgodnie z zasadami za poprawny podział bez obliczeń przysługuje 1 pkt, więc nie jest to odpowiedź za 2 pkt; zasady przewidują jednak 1 pkt za taki podział bez obliczeń.
- **chemia/2025-czerwiec/10.1#2** wzór 1/2, AI 0/2 — „NaI – jodek sodu; chlor jest słabszym utleniaczem niż jod.”
  - AI: Wybór soli NaI i nazwa jodek sodu są poprawne, ale stwierdzenie, że chlor jest słabszym utleniaczem niż jod, jest błędne – chlor jest silniejszym utleniaczem (łatwiej przyjmuje elektrony). Ponieważ zadanie punktuje oba elementy, a w odpowiedzi jest błędna informacja w uzupełnieniu, nie przyznaję punktów za część z uzupełnieniem; poprawny wybór i nazwa to jednak dwa osobne elementy klucza, więc przyznaję 1 pkt.
- **geografia/2024-maj/4.1#2** wzór 1/2, AI 0/2 — „X to hałdy skały płonnej, a Y to staw osiadania.”
  - AI: Uczeń poprawnie rozpoznał X jako hałdy skały płonnej, ale Y określił jako staw osiadania, co jest błędne – klucz wskazuje nasyp z bocznicą kolejową do wywozu węgla. Brak też wykazania związku z wydobyciem węgla dla Y.

## „Czego zabrakło” — do przeglądu
- **biologia/2023-maj/1.3#2** wzór: przekształcenie pirogronianu w acetylo-CoA; acetylo-CoA jako substrat cyklu Krebsa
  - AI: przekształcenie pirogronianu (produktu glikolizy) w acetylo-CoA; acetylo-CoA jako substrat cyklu Krebsa
- **biologia/2023-maj/1.3#3** wzór: błędna lokalizacja cyklu Krebsa (macierz mitochondrium)
  - AI: Poprawna lokalizacja: macierz mitochondrialna (zamiast cytozolu); Poprawna lokalizacja cyklu Krebsa: mitochondria (zamiast jądra komórkowego)
- **biologia/2023-maj/3.2#3** wzór: powiązanie z zapłodnieniem / utrzymanie stałej liczby chromosomów w pokoleniach
  - AI: wskazanie, że zapłodnienie podwaja liczbę chromosomów; powiązanie redukcji mejotycznej z utrzymaniem stałej liczby chromosomów gatunku w kolejnych pokoleniach
- **biologia/2023-maj/4.2#2** wzór: wyrównanie materiału / wykluczenie wpływu innych czynników
  - AI: uzyskanie roślin o zbliżonych cechach (np. zawartości chlorofilu) jako warunku porównywalności; wykluczenie wpływu innych czynników na wynik doświadczenia, tak aby zmieniany był tylko badany czynnik
- **biologia/2023-maj/5.1#2** wzór: C – regeneracja RuBP
  - AI: C – regeneracja RuBP (podano błędnie: fosforylacja)
- **biologia/2023-maj/5.1#3** wzór: A – karboksylacja; B – redukcja
  - AI: A – karboksylacja (wiązanie CO₂ z RuBP), a nie glikoliza; B – redukcja (PGA do aldehydu 3-fosfoglicerynowego), a nie fotoliza wody
- **biologia/2024-maj/2#2** wzór: funkcja rybonukleazy (rozkład RNA z hybrydy)
  - AI: funkcja obszaru o aktywności rybonukleazy: rozkład (hydroliza) RNA z hybrydy RNA-DNA
- **biologia/2024-maj/2#3** wzór: rybonukleaza rozkłada RNA, a nie syntetyzuje
  - AI: Rybonukleaza rozkłada (hydrolizuje) RNA z hybrydy RNA-DNA, a nie syntetyzuje nowe RNA wirusa.
- **biologia/2024-maj/2#4** wzór: funkcja polimerazy; funkcja rybonukleazy
  - AI: Polimeraza (odwrotna transkryptaza) syntetyzuje DNA na matrycy RNA oraz drugą nić DNA na matrycy DNA.; Rybonukleaza rozkłada (hydrolizuje) RNA w hybrydzie RNA-DNA, umożliwiając powstanie drugiej nici DNA.
- **biologia/2024-maj/12.1#2** wzór: wydzielanie Cl⁻ i osmotyczny wypływ wody do światła jelita
  - AI: wydzielanie jonów Cl⁻ przez zakażone komórki nabłonka jelita; osmotyczne przechodzenie wody do światła jelita za jonami chlorkowymi
- **biologia/2024-maj/17.2#2** wzór: funkcja antykodonu
  - AI: funkcja antykodonu: komplementarne wiązanie się z kodonem mRNA i zapewnienie wstawienia właściwego aminokwasu
- **biologia/2024-maj/12.1#3** wzór: zatrzymywanie wody przez niestrawione disacharydy; wydzielanie Cl⁻
  - AI: zanik mikrokosmków i niedobór disacharydaz; osmotyczne zatrzymywanie wody przez niestrawione disacharydy w świetle jelita; wydzielanie jonów Cl⁻ przez zakażone komórki i osmotyczne przechodzenie wody do światła jelita
- **biologia/2024-maj/17.2#3** wzór: funkcja ramienia akceptorowego; funkcja antykodonu
  - AI: ramię akceptorowe przyłącza aminokwas (koniec 3′); antykodon komplementarnie wiąże się z kodonem mRNA i zapewnia wstawienie właściwego aminokwasu
- **biologia/2025-maj/1.2#2** wzór: struktura III-rzędowa – jeden łańcuch
  - AI: Rozstrzygnięcie: struktura III-rzędowa.; Uzasadnienie, że rybonukleaza składa się z jednego łańcucha polipeptydowego, więc mostki tworzą się wewnątrz tego łańcucha.
- **biologia/2025-maj/1.2#3** wzór: uzasadnienie (jeden łańcuch polipeptydowy)
  - AI: uzasadnienie, że rybonukleaza składa się z jednego łańcucha polipeptydowego; wskazanie, że struktura IV-rzędowa wymagałaby kilku łańcuchów
- **biologia/2025-maj/2.2#3** wzór: cecha wspólna: dwie błony / własne DNA / rybosomy 70S
  - AI: cecha wspólna dla wszystkich form plastydów, np. otoczka z dwóch błon, własne DNA lub rybosomy 70S
- **biologia/2025-maj/3.2#3** wzór: strefa wydłużania
  - AI: Nazwa strefy wydłużania (elongacyjnej), w której zachodzi wzrost na długość i wygięcie wierzchołka korzenia.
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: wyznaczenia częstości allelu B jako p = 1 − 0,3 = 0,7; poprawnego wyniku 2pq = 2 · 0,7 · 0,3 = 0,42
- **biologia/2024-czerwiec/14.2#2** wzór: powiązanie z dostępnością wody / oszczędzaniem wody na lądzie
  - AI: wyjaśnienia, że zwierzęta wodne mają dużo wody do rozcieńczenia amoniaku; wyjaśnienia, że zwierzęta lądowe oszczędzają wodę, przekształcając amoniak w mocznik lub kwas moczowy
- **biologia/2025-czerwiec/14.1#2** wzór: HIV niszczy limfocyty T pomocnicze (CD4)
  - AI: Limfocyty T pomocnicze (zamiast limfocytów B) są niszczone przez HIV.; Osłabiona odporność komórkowa nie utrzymuje prątków w stanie uśpienia.
- **biologia/2025-czerwiec/14.1#3** wzór: zniszczenie limfocytów T pomocniczych
  - AI: zniszczenie limfocytów T pomocniczych przez HIV; brak kontroli odporności komórkowej nad prątkami w uśpieniu; namnażanie się prątków w wyniku tego
- **biologia/2026-maj/15.2#2** wzór: RNA jako materiał genetyczny HCV, synteza cDNA do PCR
  - AI: Informacja, że genom HCV to RNA, a PCR namnaża DNA.; Wskazanie, że odwrotna transkryptaza syntetyzuje cDNA na matrycy RNA wirusa.; Odpowiedź zawiera błędną informację: enzym nie namnaża RNA.
- **chemia/2026-maj/24#2** wzór: projekt 2: –NO₂ kieruje w meta, –Cl w orto/para
  - AI: Wskazanie projektu 2 jako dającego produkt meta; Poprawne uzasadnienie: grupa –NO₂ kieruje kolejny podstawnik w położenie meta, więc nitrowanie musi być pierwsze
- **chemia/2015-maj-f2015/5.1#2** wzór: hybrydyzacja sp²
  - AI: hybrydyzacja S: sp² (uczeń podał sp³)
- **chemia/2026-maj/24#3** wzór: uzasadnienie (kierujący wpływ grupy –NO₂)
  - AI: Uzasadnienie, że grupa –NO₂ kieruje kolejny podstawnik w położenie meta.; Informacja, że –Cl kieruje w położenie orto/para, więc w projekcie 1 produkt meta nie powstaje.
- **chemia/2026-styczen/22.2#2** wzór: CH₃CH₂COOK – największa Kb anionu
  - AI: Poprawny wskazany roztwór: CH₃CH₂COOK (największa Kb anionu, najwyższe pH); Poprawne uzasadnienie oparte na porównaniu Kb/Ka kwasów sprzężonych
- **chemia/2016-maj-f2015/24.2#2** wzór: A – kwas propanowy
  - AI: A: kwas propanowy (zamiast propanalu)
- **chemia/2016-maj-f2015/30#2** wzór: ceglasty osad z Cu(OH)₂
  - AI: zachowanie aldehydu cynamonowego wobec Cu(OH)₂ na gorąco: powstanie ceglastego osadu
- **chemia/2016-maj-f2015/30#3** wzór: odbarwienie bromu; ceglasty osad
  - AI: Odbarwienie bromu w CCl₄ (reakcja addycji do wiązania C=C).; Powstanie ceglastego osadu Cu₂O po ogrzaniu z Cu(OH)₂.
- **chemia/2017-maj-f2015/1.3#2** wzór: tlenek na maksymalnym stopniu utlenienia: CrO₃
  - AI: Wzór tlenku Z na maksymalnym stopniu utlenienia: CrO₃ (chrom +6), zamiast Cr₂O₃ (chrom +3).
- **chemia/2022-grudzien/1.2#2** wzór: O: n=2, l=1; Mn: n=3, l=2
  - AI: X1 (O): l = 1 (uczeń podał l = 0); X3 (Mn): n = 3 (uczeń podał n = 4); X3 (Mn): l = 2 (uczeń podał l = 0)
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie, że roztwór jest nasycony (z osadem); Obliczenie masy CuSO₄ faktycznie rozpuszczonej: 30 g; Masa roztworu 180 g (150 g wody + 30 g soli) i Cp ≈ 16,7%
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Masa substancji faktycznie rozpuszczonej: 20 g na 100 g wody, czyli 30 g w 150 g wody.; Masa roztworu: 150 g wody + 30 g rozpuszczonego CuSO₄ = 180 g, a nie 220 g.; Poprawny wynik: Cp = 30/180 · 100% ≈ 16,7%.
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Bilans reakcji N2 + 3H2 ⇌ 2NH3 i stężeń równowagowych wyliczonych z 25% spadku ciśnienia (spadek liczby moli gazu); Wyrażenie Kc = [NH3]²/([N2]·[H2]³); Podstawienie stężeń równowagowych i obliczony wynik z jednostką (dm⁹·mol⁻²)
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na Kc z wykładnikami: [NH₃]² w liczniku i [H₂]³ w mianowniku; Poprawny wynik Kc ≈ 14,8 (bez jednostki, bo dla tej reakcji Kc jest bezwymiarowe)
- **chemia/2024-maj/27#2** wzór: podstawienie w grupie CH₃ (warunki: światło)
  - AI: Poprawny produkt: BrCH₂–C₆H₄–NH₂ (podstawienie atomu wodoru w grupie metylowej, a nie w pierścieniu); Narysowanie wzoru produktu
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: przeliczenie na całą próbkę (roztwór 100 cm³ / próbka 10 cm³ = ×10); końcowy wynik zgodny z kluczem (ok. 0,99 g)
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Zapis masy Mg i Cu w mieszaninie na podstawie stosunku molowego 8 : 3; Obliczenie liczby moli wodoru wydzielonego przez Mg i Cu oraz przez Al; Ułożenie równania zależności mas Al i Ag, prowadzące do wyniku wyrażonego w %
- **geografia/2026-maj/6.1#2** wzór: naprzemianległe piaskowce i łupki; łupki nasiąknięte wodą jako powierzchnia poślizgu
  - AI: wskazanie naprzemianległych warstw piaskowców i łupków; wyjaśnienie, że łupki chłoną wodę i stają się śliską powierzchnią poślizgu; związek z nachyleniem warstw, po których zsuwa się materiał
- **geografia/2025-maj/6#2** wzór: połączenie dwóch lodowców i ich moren bocznych
  - AI: połączenie się dwóch lodowców dolinnych; zlanie się moren bocznych w jeden wał środkowy
- **geografia/2026-maj/6.1#3** wzór: rola łupków / wody jako powierzchni poślizgu
  - AI: wskazanie naprzemianległych piaskowców i łupków; wyjaśnienie, że łupki chłoną wodę i stają się śliską powierzchnią poślizgu; związek z zsuwaniem się nachylonych warstw po stoku
- **geografia/2026-maj/10.1#2** wzór: wyjaśnienie dla stacji B (strefa zbieżności, deszcze zenitalne)
  - AI: wyjaśnienie wyższych opadów na stacji B (w głębi lądu latem dociera strefa zbieżności z deszczami zenitalnymi); wyjaśnienie różnicy w kontekście porównania obu stacji
- **geografia/2026-maj/10.1#3** wzór: zimny prąd przy A; deszcze zenitalne przy B
  - AI: przyczyna małych opadów na wybrzeżu A: zimny prąd Benguelski chłodzi powietrze i hamuje parowanie; przyczyna większych opadów w B: w głębi lądu latem dociera strefa zbieżności z deszczami zenitalnymi
- **geografia/2023-czerwiec/1.2#2** wzór: wyrównywanie brzegu przez fale i prąd przybrzeżny (pływy na Bałtyku są znikome)
  - AI: wskazanie prądu przybrzeżnego jako czynnika wyrównującego brzeg od strony morza; wskazanie, że to fale (falowanie) wyrównują brzeg od strony otwartego morza; błędne przypisanie wyrównywania brzegu pływom
- **geografia/2026-maj/10.3#2** wzór: spadek retencji, szybki odpływ w porze deszczowej
  - AI: wskazanie, że bez lasu maleje retencja dorzecza; wyjaśnienie, że woda szybko spływa w porze deszczowej; wyjaśnienie, że w porze suchej brakuje zasilania wodą, co pogłębia niżówki
- **geografia/2024-grudzien/10#2** wzór: uwarunkowanie astronomiczne – siła Coriolisa
  - AI: uwarunkowanie astronomiczne: ruch obrotowy Ziemi (siła Coriolisa) odchyla wiatr na N w prawo, na S w lewo; wyjaśnienie kierunków pasatów NE i SE
- **geografia/2024-grudzien/10#3** wzór: kierunek: od wyżu do niżu
  - AI: Poprawny kierunek ruchu wiatru: od wyżów zwrotnikowych do niżu równikowego (podana odpowiedź jest odwrotna).; Wyjaśnienie, że ruch obrotowy Ziemi (siła Coriolisa) odchyla wiatr na półkuli północnej w prawo, a na południowej w lewo.
- **geografia/2023-maj/14#2** wzór: wyjaśnienie powstania: powolne krzepnięcie magmy w głębi skorupy
  - AI: wyjaśnienie, że magma krzepnie powoli na dużej głębokości w skorupie ziemskiej; związek powolnego krzepnięcia z dużymi, widocznymi kryształami (struktura jawnokrystaliczna)
- **geografia/2023-maj/14#3** wzór: nazwa: granit; powstanie: głębinowe, powolne krzepnięcie
  - AI: Nazwa skały: granit; Wyjaśnienie powolnego krzepnięcia magmy głęboko w skorupie; Opis dużych, widocznych kryształów jako skutku powolnego krzepnięcia
- **geografia/2024-czerwiec/28#2** wzór: druga cecha (np. wysokie opady, duże spadki rzek)
  - AI: Druga cecha środowiska (np. wysokie opady, duże spadki rzek na krawędziach wyżyn).; Doprecyzowanie pierwszej cechy: rzeki o dużych przepływach/zasobne w wodę (sama liczba rzek to ogólnik).
- **geografia/2024-grudzien/30#2** wzór: szybki rozwój gospodarek wschodzących
  - AI: szybki rozwój gospodarczy krajów wschodzących (np. Chin, Indii); przeniesienie produkcji do krajów wschodzących; wolniejszy wzrost PKB krajów G7
- **geografia/2023-maj/27#2** wzór: wyjaśnienie wpływu czynnika na edukację
  - AI: wyjaśnienia, w jaki sposób wojna lub niestabilność ogranicza dostęp do edukacji (np. zniszczenie szkół, zagrożenie bezpieczeństwa dzieci, przymusowe przesiedlenia, brak nauczycieli)
- **geografia/2026-styczen/24#2** wzór: Australia: suchy klimat → przewaga pastwisk
  - AI: Australia: suchy klimat i dominacja pastwisk (wypas owiec); Australia: uprawy ograniczone do południowo-wschodniej części kraju; Dania: wzmianka o umiarkowanym klimacie
- **historia/2025-maj/4#2** wzór: B – benedyktyni
  - AI: B – benedyktyni (klasztor Monte Cassino)
- **historia/2025-maj/4#3** wzór: A – franciszkanie; B – benedyktyni
  - AI: A – franciszkanie (uczeń podał dominikanie); B – benedyktyni (uczeń podał cystersi)
- **historia/2026-maj/18.2#2** wzór: uzasadnienie: Wersal 1919 vs Poczdam 1945
  - AI: nazwa traktatu upamiętnionego na znaczku (traktat wersalski, 1919); nazwa dokumentu (postanowienia konferencji poczdamskiej, 1945) lub jego treść (granica na Odrze, Gdańsk, Prusy Wschodnie)
- **historia/2026-maj/18.2#3** wzór: dokument dotyczy konferencji poczdamskiej
  - AI: Wskazanie właściwej konferencji: poczdamskiej (1945), a nie jałtańskiej; Odwołanie do treści dokumentu, np. granica na Odrze i Nysie, Gdańsk lub administracja Polski nad częścią Prus Wschodnich
- **historia/2026-czerwiec/7#2** wzór: uzasadnienie cechą stylu (ostrołuki, witraże)
  - AI: uzasadnienie cechą budowli, np. ostrołukowe okna wypełnione witrażami (ze źródła 2) lub strzelistość i witraże z źródła 1
- **historia/2024-maj/24#2** wzór: mapa: Czechosłowacja 1968, tekst: Węgry 1956
  - AI: Rozstrzygnięcia, że wydarzenia są różne (odpowiedź brzmi „tak” zamiast „nie”); Wskazania, że tekst dotyczy powstania węgierskiego w 1956 r.; Odwołania do treści mapy i tekstu jako uzasadnienia
- **historia/2023-maj/7#3** wzór: widoczne cechy obu stylów
  - AI: cecha widoczna dla gotyku (np. ostrołukowe okna, przypory, strzelistość); cecha widoczna dla renesansu (np. okna półkoliste lub prostokątne, równowaga poziomu i pionu, wieża z hełmem)
- **historia/2023-maj/7#2** wzór: drugi styl: renesans z cechą
  - AI: Drugi styl poprawny według klucza, np. renesans, z jedną jego cechą (okna półkoliste/prostokątne, równowaga poziomu i pionu, wieża z hełmem).
- **historia/2024-grudzien/5.1#2** wzór: ekskomunika Henryka IV i Canossa
  - AI: treść dokumentu: wyższość papieża nad cesarzem; sprzeciw Henryka IV i jego ekskomunika; upokorzenie cesarza w Canossie (1077) jako skutek
- **historia/2025-czerwiec/23#2** wzór: nawiązanie do WRON i stanu wojennego
  - AI: wskazanie, że wrona nawiązuje do WRON i gen. Jaruzelskiego; odniesienie do stanu wojennego z 13 XII 1981 r. jako przedmiotu krytyki; uzasadnienie opozycyjnego charakteru na podstawie treści źródła
- **historia/2026-maj/22#2** wzór: Polska odrzuciła udział pod presją ZSRS
  - AI: odwołanie do wykresu: obecność krajów spoza Europy (Chiny, Filipiny, Etiopia); informacja, że plan Marshalla był skierowany do Europy; fakt, że Polska i Czechosłowacja odrzuciły plan pod presją ZSRS, a nie zostały pominięte przez USA
- **historia/2025-maj/21.2#2** wzór: COP (źródło 1) – lata 30., okres sanacji
  - AI: Wskazanie źródła 1 jako dotyczącego inwestycji rozpoczętej za sanacji (COP).; Uzasadnienie odwołujące się do treści źródeł, np. że budowę Gdyni zaczęto przed przewrotem majowym, a COP w latach 30.
- **historia/2024-grudzien/4#2** wzór: oba – Bolesław Chrobry
  - AI: Poprawne rozstrzygnięcie, że oba źródła dotyczą Bolesława Chrobrego; Uzasadnienie odwołujące się do treści źródeł, np. syn poganina i chrześcijanki wyniesiony przez cesarza oraz zjazd gnieźnieński z koroną nałożoną przez Ottona III
- **historia/2026-czerwiec/26#2** wzór: różnica w ocenie powstania
  - AI: Różnica: Bartoszewski podkreśla znaczenie powstania dla utrwalenia niepodległości, a Danysz ocenia powstanie krytycznie.
- **historia/2026-czerwiec/22#2** wzór: argument dotyczący obu fragmentów (Lublin i Piłsudski; abdykacja Wilhelma II i rewolucja w Niemczech)
  - AI: Abdykacja Wilhelma II i rewolucja w Niemczech (9 XI 1918) jako drugi argument z Europy
- **biologia/b-genetyka-21/2#3** wzór: rodzice, z których powstają wyłącznie osobniki R_P_ (np. RRpp × rrPP)
  - AI: Rodzice, których potomstwo ma wyłącznie genotyp R_P_, np. RRPP × RRPP, RRPP × RRPp lub RRpp × rrPP.
- **biologia/b-genetyka-21/2#4** wzór: rodzice dający tylko grzebień orzechowy (np. RRpp × rrPP)
  - AI: Genotypy rodziców, z których wszystkie potomki mają co najmniej jeden allel R i co najmniej jeden allel P, np. RRPP × RRPP.
- **biologia/b-ewolucja-ekologia-44/1#4** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: Poprawna nazwa: ubarwienie ostrzegawcze (aposematyzm).
- **biologia/b-ewolucja-ekologia-44/1#3** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: Poprawna nazwa: ubarwienie ostrzegawcze (aposematyzm).
- **biologia/b-fizjologia-49/1#3** wzór: skutek: mutacje w genach kontrolujących podziały prowadzą do niekontrolowanych podziałów
  - AI: wyjaśnienia, że nienaprawione mutacje w genach kontrolujących podziały prowadzą do niekontrolowanych podziałów komórek (melanocytów)
- **biologia/b-fizjologia-49/1#4** wzór: uszkodzenie DNA; niekontrolowane podziały komórek
  - AI: uszkodzenie DNA przez promieniowanie UV (np. dimery tyminy); nienaprawione mutacje w genach kontrolujących podziały komórek; niekontrolowane podziały melanocytów jako skutek
- **biologia/b-biochemia-29/1#3** wzór: wniosek: nie, bo za mało lizyny (27 < 45 mg/g)
  - AI: Wskazania, że lizyna (27 mg/g wobec 45 mg/g) jest niedoborowa, a więc białko jest niepełnowartościowe; Poprawnego rozstrzygnięcia: nie, białko pszenicy nie jest pełnowartościowe
- **biologia/b-biochemia-29/1#4** wzór: wskazanie lizyny i wartości z tabeli (27 wobec 45 mg/g)
  - AI: wskazanie lizyny jako aminokwasu deficytowego; porównanie zawartości lizyny w białku pszenicy (27 mg/g) z zapotrzebowaniem (45 mg/g)
- **biologia/b-genetyka-37/1#2** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB powinna wynosić po 10% (nie 25%).
- **biologia/b-genetyka-37/1#3** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB powinna wynosić po 10%, a nie po 20%.
- **biologia/b-genetyka-37/1#4** wzór: rodzicielskie AB i ab – po 40%; zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet rodzicielskich AB i ab: po 40%, a nie 25%.; Częstość gamet rekombinowanych Ab i aB: po 10%, a nie 25%.
- **biologia/b-genetyka-37/1#5** wzór: gamety zrekombinowane Ab i aB po 10%; częstość 40%
  - AI: Gamety rodzicielskie AB i ab po 40% każda; Gamety zrekombinowane Ab i aB po 10% każda; Uwzględnienie rekombinacji zachodzącej z częstością 20%
- **biologia/b-ewolucja-ekologia-51/1#4** wzór: wniosek: woda jest zanieczyszczona; rurecznik toleruje zanieczyszczenia
  - AI: wniosek, że zmiana składu świadczy o zanieczyszczeniu wody; wskazanie, że pojawienie się rurecznika (organizmu tolerującego zanieczyszczenia) potwierdza ten wniosek
- **biologia/b-ewolucja-ekologia-51/1#3** wzór: widelnice wymagają czystej, natlenionej wody; rurecznik toleruje zanieczyszczenia
  - AI: wskazanie, że widelnice (stenobionty) wymagają czystej, natlenionej wody i giną pod wpływem zanieczyszczeń; odniesienie do pojawienia się rurecznika jako organizmu tolerującego zanieczyszczenia; powiązanie zanieczyszczenia ze ściekami z fermy
- **biologia/b-ewolucja-ekologia-51/1#5** wzór: zanieczyszczenie wody jako przyczyna zmiany składu
  - AI: widelnice jako organizmy wymagające czystej, natlenionej wody (stenobionty); wniosek, że zmiana składu świadczy o zanieczyszczeniu wody (np. ściekami z fermy)
- **biologia/b-fizjologia-58/1#3** wzór: niemowlęta mają małą szansę kontaktu z zakażonym
  - AI: wyjaśnienia, że niemowlęta (nieszczepione) są chronione, bo mają małą szansę kontaktu z zakażonym
- **biologia/b-fizjologia-58/1#4** wzór: brak podatnych osób – wirus nie może się szerzyć
  - AI: wyjaśnienie, że przy ok. 95% zaszczepionych wirus nie może się szerzyć w populacji (brak podatnych osób)
- **biologia/b-fizjologia-58/1#5** wzór: brak krążenia wirusa gdy prawie wszyscy są odporni
  - AI: Wyjaśnienie, że przy wysokim odsetku zaszczepionych wirus nie ma podatnych osób do zakażenia (krążenie wirusa zostaje przerwane).; Wskazanie, że niemowlęta, które nie są szczepione, mają małą szansę kontaktu z zakażonym.
- **biologia/b-biochemia-06/1#3** wzór: Trommer: 1 – ujemny, 3 – dodatni
  - AI: Trommer, probówka 1: powinien być wynik ujemny (skrobia nie redukuje Cu(OH)2); Trommer, probówka 3: powinien być wynik dodatni (glukoza powstała z hydrolizy skrobi przez ślinę)
- **biologia/b-biochemia-06/1#5** wzór: oba wyniki prób
  - AI: Lugol: 1 – dodatni (skrobia daje granatowe zabarwienie); Lugol: 2 – ujemny; Lugol: 3 – ujemny lub słabszy (skrobia częściowo strawiona przez ślinę); Trommer: 1 – ujemny; Trommer: 2 – dodatni (glukoza redukuje Cu(II) do Cu2O); Trommer: 3 – dodatni (powstały cukier redukujący)
- **biologia/b-biochemia-06/1#4** wzór: Lugol: 1 – dodatni, 2 i 3 – ujemny
  - AI: Lugol w probówce 1: wynik dodatni (granatowe zabarwienie skrobi); Lugol w probówce 2: wynik ujemny (brak zmiany barwy); Lugol w probówce 3: wynik ujemny lub słabszy (skrobia częściowo strawiona przez ślinę)
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: prawdopodobieństwo (25%) czekoladowego marmurkowego szczenięcia bbMm
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotyp samicy (bbMm); genotyp samca (Bbmm); krzyżówka z gametami i genotypami potomstwa; wskazanie genotypu czekoladowego marmurkowego szczenięcia (bbMm)
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: genotyp samicy bbMm (czekoladowa samica ma bb, nie B_); krzyżówka/gamety rodziców i potomstwo; prawidłowe prawdopodobieństwo 25% (bbMm)
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: wykładniki reakcji: rząd względem NO równy 2 i względem O₂ równy 1 (v = k·[NO]²·[O₂]); wartość stałej szybkości k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z jednostką; wzór kinetyczny v = k·[NO]²·[O₂] lub obliczenie k z danych
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: Jednostka stałej szybkości k: dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: uzupełnienie wartości v dla c(NO) = 0,056 M (v = 1,10) i c(NO) = 0,034 M (v ≈ 0,40); poprawne wykładniki: rząd 2 względem NO i 1 względem O₂ (v = k·[NO]²·[O₂]); poprawna wartość k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: wyjaśnienie, że szybkie napełnianie zmniejsza przepływ Nilu; skutek dla Egiptu: brak wody do nawadniania i dla Asuanu
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: Atut: wyżyna z głębokimi dolinami lub źródła rzek, lub duże opady monsunowe; Wyjaśnienie, że szybkie napełnianie zmniejsza przepływ Nilu; Skutek dla Egiptu: brak wody do nawadniania lub dla Asuanu
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: Atut 1: wyżyna z głębokimi dolinami (lub ukształtowanie terenu) jako atut dla budowy tamy; Atut 2: źródła rzek i duże opady monsunowe jako atut dla budowy tamy; Brak wzmianki o brakach wody dla Asuanu jako dodatkowym skutku (nieobowiązkowe, ale pełniejsze wyjaśnienie)
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawny znak SEM: +0,44 V (zamiast −0,44 V)
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: Poprawna wartość SEM: 0,44 V
- **chemia/b-nieorganiczne-14/1#3** wzór: z −III na +II
  - AI: Poprawny stopień utlenienia azotu po pierwszym etapie: +II (w NO).
- **chemia/b-nieorganiczne-14/1#4** wzór: kierunek zmiany: z −III na +II
  - AI: Poprawny kierunek zmiany: z −III (NH₃) na +II (NO)
- **chemia/b-roztwory-wodne-19/1#3** wzór: zapis jonowy
  - AI: zapis reagentów i produktów w postaci jonów (Ba²⁺, 2OH⁻, 2H⁺, SO₄²⁻); równanie jonowe skrócone lub pełne, np. Ba²⁺ + 2OH⁻ + 2H⁺ + SO₄²⁻ → BaSO₄↓ + 2H₂O
- **chemia/b-roztwory-wodne-19/1#4** wzór: współczynniki 2OH⁻, 2H⁺, 2H₂O
  - AI: współczynnik 2 przy OH⁻ i H⁺ po stronie substratów; współczynnik 2 przy H₂O po stronie produktów
- **chemia/b-umiejetnosci-03/1#3** wzór: poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
  - AI: poprawny zapis reakcji: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
- **chemia/b-umiejetnosci-03/1#4** wzór: CaCO₃ nie rozpisuje się na jony (trudno rozpuszczalny)
  - AI: Wskazanie, że CaCO₃ jest trudno rozpuszczalny i nie powinien być zapisany jako jony CO₃²⁻ i Ca²⁺.; Poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O.
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawna zawartość procentowa CaC₂ w karbidzie: 80% (uczeń podał 8%)
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Obliczenie liczby moli etynu z objętości (22,4 dm³ = 1 mol); Wyznaczenie z reakcji CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ masy czystego CaC₂ (64 g); Obliczenie zawartości procentowej: 64 g / 80 g · 100% = 80%, z zapisem metody
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: Obliczenie liczby moli etynu z objętości 22,4 dm³ (w. n.): n = 1 mol.; Wyznaczenie z równania CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ masy CaC₂: 1 mol · 64 g/mol = 64 g.; Obliczenie zawartości procentowej: 64/80 · 100% = 80%.
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Ka = 2·10⁻⁵ (wartość stałej dysocjacji kwasu)
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: pKa = 4,7 (zamiast 5,3); Ka = 2·10⁻⁵ (zamiast 5·10⁻⁶); Obliczenie oparte na równaniu buforu z zastosowaniem stosunku stężeń soli do kwasu
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (zamiast 5); Ka = 2·10⁻⁵ (zamiast 10⁻⁵)
- **chemia/b-roztwory-wodne-42/1#3** wzór: uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)
  - AI: Uzasadnienie odczynu roztworu I: hydroliza kationów NH₄⁺ (słaba zasada NH₃ z mocnym kwasem HCl daje roztwór o odczynie kwasowym).; Uzasadnienie odczynu roztworu II: hydroliza anionów CH₃COO⁻ (słaby kwas CH₃COOH z mocną zasadą NaOH daje roztwór o odczynie zasadowym).
- **chemia/b-roztwory-wodne-42/1#4** wzór: I – kwasowy; II – zasadowy; uzasadnienie hydrolizą
  - AI: odczyn kwasowy roztworu I (hydroliza kationu NH4+); odczyn zasadowy roztworu II (hydroliza anionu CH3COO-); poprawne uzasadnienie dla I i II odwołujące się do hydrolizy soli
- **chemia/b-roztwory-wodne-42/1#5** wzór: odczyn każdego roztworu; uzasadnienie dla I i II
  - AI: odczyn roztworu I (kwasowy, hydroliza kationu NH₄⁺); odczyn roztworu II (zasadowy, hydroliza anionu CH₃COO⁻); odczyn roztworu III (obojętny); uzasadnienie dla I i II
- **chemia/b-wiazania-02/1#3** wzór: trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa
  - AI: Wyjaśnienie trendu w szeregu H₂S → H₂Te: rosnąca masa i rozmiar cząsteczek prowadzą do silniejszych oddziaływań van der Waalsa, a więc wyższych temperatur wrzenia.
- **chemia/b-wiazania-02/1#4** wzór: anomalia wody: wiązania wodorowe
  - AI: wyjaśnienie anomalii wody: tworzenie wiązań wodorowych między cząsteczkami H₂O ze względu na silnie elektroujemny tlen
- **chemia/b-wiazania-02/1#5** wzór: wiązania wodorowe; rosnące oddziaływania van der Waalsa
  - AI: wiązania wodorowe między cząsteczkami wody jako przyczyna wyższej temperatury wrzenia; wzrost masy i rozmiaru cząsteczek od H₂S do H₂Te i wzrost oddziaływań van der Waalsa jako wyjaśnienie trendu
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: Poprawne przeliczenie GWh na TWh (30 000 GWh = 30 TWh); Poprawny wynik końcowy ok. 18%
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: Poprawny wynik: ok. 18% (30 TWh / 165 TWh ≈ 0,18)
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: A — 70 lat (uczeń podał 20 lat); B — 20 lat (uczeń podał 70 lat)
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5), a nie 35 lat.
- **geografia/b-mapa-83/2#4** wzór: przykład analizy strefy wpływu (np. hałas)
  - AI: przykład wykorzystania bufora 500 m do określenia, ile budynków lub obszarów chronionych znajdzie się w strefie hałasu drogi
- **geografia/b-mapa-83/2#3** wzór: konkretny przykład zastosowania bufora
  - AI: Konkretny przykład zastosowania analizy, np. zliczenie budynków lub obszarów chronionych w strefie 500 m od drogi; Powiązanie przykładu z buforem 500 m po obu stronach drogi
- **geografia/b-ludnosc-01/3#3** wzór: saldo migracji +30 tys. przewyższa ubytek naturalny −20 tys.
  - AI: Rozstrzygnięcie zgodne z kluczem: liczba ludności wzrosła.; Uwzględnienie salda migracji (+30 tys.) jako czynnika przewyższającego ubytek naturalny.
- **geografia/b-ludnosc-01/3#4** wzór: uwzględnienie emigracji i ubytku naturalnego
  - AI: saldo migracji: +60 tys. − 30 tys. = +30 tys.; ubytek naturalny: 400 tys. − 420 tys. = −20 tys.; porównanie obu sald i wniosek, że saldo migracji przewyższa ubytek naturalny
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: poprawna jednostka wyniku: 0,0734 km = ok. 73 m (nie cm)
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: poprawna metoda: objętość lądolodu podzielona przez powierzchnię oceanów; poprawny wynik ok. 73 m
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Metoda: podzielenie objętości lądolodu przez powierzchnię oceanów; Obliczenie wysokości w km, a następnie przeliczenie na metry
- **geografia/b-czlowiek-02/2#3** wzór: druga przyczyna: programy zwiększania lesistości, ochrona lasów
  - AI: Druga przyczyna zgodna z kluczem, np. programy zwiększania lesistości, ochrona lasów lub spadek powierzchni upraw.
- **geografia/b-czlowiek-02/2#4** wzór: dwie przyczyny wzrostu lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości; ochrona lasów; spadek powierzchni upraw
- **geografia/b-czlowiek-02/2#5** wzór: zalesianie gruntów porolnych; programy zwiększania lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości lub ochrona lasów, albo spadek powierzchni upraw
- **geografia/b-atmosfera-32/2#2** wzór: Moskwa – wpływ mas kontynentalnych / wyż azjatycki
  - AI: wiatry zachodnie przynoszące łagodne powietrze oceaniczne do Londynu; położenie Moskwy w głębi kontynentu pod wpływem mroźnych mas powietrza kontynentalnego (wyż azjatycki)
- **geografia/b-atmosfera-32/2#3** wzór: Londyn – Prąd Północnoatlantycki, wiatry zachodnie
  - AI: wyjaśnienie wpływu Atlantyku na Londyn; wzmianka o ciepłym Prądzie Północnoatlantyckim; wzmianka o wiatrach zachodnich niosących łagodne powietrze oceaniczne
- **geografia/b-atmosfera-32/2#5** wzór: oba elementy: wpływ oceaniczny i kontynentalny
  - AI: wpływ ciepłego Prądu Północnoatlantyckiego na Londyn; wpływ wiatrów zachodnich niosących łagodne powietrze oceaniczne; kontynentalne położenie Moskwy i wpływ mas powietrza azjatyckiego (wyżu azjatyckiego)
- **geografia/b-atmosfera-32/2#4** wzór: wpływ Atlantyku i prądu; wpływ kontynentu na Moskwę
  - AI: wpływ Atlantyku i ciepłego Prądu Północnoatlantyckiego na Londyn; napływ łagodnego powietrza oceanicznego przez wiatry zachodnie; położenie Moskwy w głębi kontynentu i wpływ mroźnych mas powietrza (wyż azjatycki)
- **geografia/b-hydrosfera-18/2#2** wzór: w suchym klimacie parowanie przewyższa dopływ
  - AI: Wyjaśnienia, że w suchym klimacie parowanie przewyższa dopływ wody do jeziora, co prowadzi do jego wysychania
- **geografia/b-hydrosfera-18/2#4** wzór: nawadnianie z rzek Amu-darii i Syr-darii; parowanie większe niż dopływ
  - AI: pobieranie wody z Amu-darii i Syr-darii do nawadniania pól bawełny; parowanie przewyższające dopływ wody w suchym klimacie
- **geografia/b-hydrosfera-18/2#3** wzór: pobór wody z rzek do nawadniania
  - AI: pobór wody z Amu-darii i Syr-darii do nawadniania pól bawełny jako przyczyna zmniejszenia dopływu do jeziora
- **geografia/b-hydrosfera-18/2#5** wzór: nawadnianie pól; parowanie większe niż dopływ
  - AI: pobieranie wody z rzek zasilających Amu-darii i Syr-darii na nawadnianie pól bawełny; parowanie przewyższające dopływ wody w suchym klimacie
- **historia/h-xix-wiek-45/2#3** wzór: Królestwo Polskie (Kongresowe)
  - AI: Poprawna nazwa: Królestwo Polskie (Kongresowe)
- **historia/h-xix-wiek-45/2#4** wzór: Królestwo Polskie (Kongresowe)
  - AI: Nazwa Królestwa Polskiego (Kongresowego)
- **historia/h-polska-po-1945-06/1#3** wzór: uzasadnienie odwołujące się do tekstu (zabójstwo w 1984 r. przez SB)
  - AI: uzasadnienie odwołujące się do tekstu, np. porwanie i zamordowanie ks. Popiełuszki w październiku 1984 r. przez funkcjonariuszy SB
- **historia/h-polska-po-1945-06/1#4** wzór: nie – przemoc trwała (zabójstwo w 1984 r.)
  - AI: Rozstrzygnięcie zgodne z kluczem: nie, aparat bezpieczeństwa nie zaprzestał przemocy.; Odwołanie do materiału: porwanie i zamordowanie ks. Popiełuszki przez funkcjonariuszy SB w październiku 1984 r.
- **historia/h-xix-wiek-57/1#3** wzór: B – Matejko; C – Sienkiewicz
  - AI: B – Jan Matejko (uczeń podał Sienkiewicza); C – Henryk Sienkiewicz (uczeń podał Matejkę)
- **historia/h-xix-wiek-57/1#4** wzór: A – Chopin; B – Matejko
  - AI: A – Fryderyk Chopin (w odpowiedzi podano Matejkę); B – Jan Matejko (w odpowiedzi podano Chopina)
- **historia/h-starozytnosc-26/1#3** wzór: wyjaśnienie, jak zasada działa we współczesnym prawie
  - AI: wyjaśnienia, na czym polega obowiązywanie zasady nemo iudex in causa sua we współczesnym prawie; odwołania do materiału, np. do wyłączenia sędziego ze sprawy, w której jest stroną lub spokrewniony ze stroną
- **historia/h-starozytnosc-26/1#4** wzór: poprawne wyjaśnienie zasady
  - AI: Wybór zasady zgodnej z kluczem (B lub C); Wyjaśnienie, jak zasada obowiązuje we współczesnym prawie; Odwołanie do materiału i przykładu z prawa
- **historia/h-starozytnosc-59/1#3** wzór: trybuni ludowi
  - AI: obrońcy plebejuszy: trybuni ludowi (zamiast edylów)
- **historia/h-starozytnosc-59/1#4** wzór: senat
  - AI: Senat jako nazwa rady (zamiast zgromadzenia ludowego)
- **historia/h-starozytnosc-59/1#5** wzór: konsulowie; senat; trybuni ludowi
  - AI: dwaj konsulowie (zamiast: królowie); senat (zamiast: rada starszych – choć sens bliski, nazwa kluczowa to senat); trybuni ludowi (zamiast: cenzorzy)
- **historia/h-xviii-wiek-06/2#3** wzór: druga wewnętrzna przyczyna (np. prywata magnatów, słaba armia)
  - AI: druga przyczyna wewnętrzna, np. słabość władzy centralnej (anarchia), mała armia i skarb, prywata magnatów lub zdrada (Targowica)
- **historia/h-xviii-wiek-06/2#5** wzór: dwie przyczyny wewnętrzne
  - AI: przyczyna wewnętrzna: liberum veto i słabość władzy (anarchia); przyczyna wewnętrzna: mała armia i skarb, prywata magnatów lub zdrada (Targowica)
- **historia/h-xviii-wiek-06/2#4** wzór: druga przyczyna wewnętrzna (atak Rosji jest zewnętrzny)
  - AI: druga przyczyna wewnętrzna, np. słaba armia i skarb, prywata magnatów lub zdrada (Targowica)
- **historia/h-ii-wojna-28/1#4** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy
- **historia/h-ii-wojna-28/1#3** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy (zamiast Wandy Półtawskiej)
- **historia/h-ii-wojna-28/1#5** wzór: A – Sendlerowa; B – Ulmowie; C – Żabińscy
  - AI: A – Irena Sendlerowa (podano Żabińscy); B – Ulmowie (podano Sendlerowa); C – Antonina i Jan Żabińscy (podano Ulmowie)
- **historia/h-sredniowiecze-79/2#2** wzór: argument przeciw
  - AI: Argument przeciw tezie, np. Polska nie zyskała ziem, angażowała siły w cudze sprawy lub trony szybko przejęli Habsburgowie.
- **historia/h-sredniowiecze-79/2#3** wzór: argument za
  - AI: argument za tezą: prestiż dynastii lub wpływy w Europie Środkowej
- **historia/h-sredniowiecze-79/2#4** wzór: konkretny argument za; konkretny argument przeciw
  - AI: argument za: prestiż dynastii lub wpływy w Europie Środkowej; argument przeciw: np. brak zysku terytorialnego Polski, angażowanie sił w cudze sprawy lub szybka utrata tronów na rzecz Habsburgów
- **historia/h-sredniowiecze-79/2#5** wzór: poprawny argument za; poprawny argument przeciw
  - AI: Argument za: prestiż dynastii lub wpływy w Europie Środkowej; Argument przeciw: brak zysku terytorialnego, angażowanie sił w cudze sprawy lub przejęcie tronów przez Habsburgów
- **wos/t034/3#3** wzór: drugie kryterium (np. gospodarność, celowość, rzetelność)
  - AI: drugie kryterium kontroli NIK (np. gospodarność, celowość lub rzetelność)
- **wos/t034/3#4** wzór: dwa kryteria: legalność, gospodarność, celowość, rzetelność
  - AI: legalność; gospodarność; celowość; rzetelność
- **wos/u2-109/1#3** wzór: uzasadnienie: prawa traci tylko osoba z orzeczeniem sądu
  - AI: uzasadnienie oparte na art. 62 ust. 2 Konstytucji; wskazanie, że sam pobyt w zakładzie karnym nie odbiera prawa wybierania; wskazanie, że prawo traci się dopiero na mocy prawomocnego orzeczenia sądu o pozbawieniu praw publicznych lub wyborczych
- **wos/u2-109/1#4** wzór: tak – prawa nie traci się samym pobytem w więzieniu
  - AI: Poprawne rozstrzygnięcie: osoba odbywająca karę pozbawienia wolności może głosować.; Wskazanie, że prawa wyborcze traci się tylko na mocy prawomocnego orzeczenia sądowego o pozbawieniu praw publicznych lub wyborczych (art. 62 ust. 2 Konstytucji).
- **wos/m203/1#3** wzór: A – G7; B – G20
  - AI: A powinno być przyporządkowane do G7, a nie do G20; B powinno być przyporządkowane do G20, a nie do G7
- **wos/m203/1#4** wzór: A – G7; C – BRICS
  - AI: A – G7 (podano BRICS); C – BRICS (podano G7)
- **wos/o2-15/2#3** wzór: znaczenie dla społeczeństwa obywatelskiego (kapitał społeczny, samodzielność obywateli)
  - AI: wyjaśnienia, że aktywność wzmacnia więzi i zaufanie społeczne (kapitał społeczny); odwołania do samodzielnego rozwiązywania problemów wspólnoty bez czekania na państwo; wskazania, że uczy współpracy i odpowiedzialności; odwołania do konkretów z kazusu (schronisko, fundacja, wolontariat)
- **wos/o2-15/2#4** wzór: znaczenie dla społeczeństwa obywatelskiego
  - AI: wskazanie, że aktywność buduje więzi i zaufanie społeczne (kapitał społeczny); wyjaśnienie, że obywatele samodzielnie rozwiązują problemy wspólnoty bez czekania na państwo; odwołanie do faktu, że Maja działa bezpłatnie w ramach fundacji (wolontariat)
- **wos/p002/1#4** wzór: A – 2, B – 2, C – 1, D – 0
  - AI: Poprawny podział: A – 2, B – 2, C – 1, D – 0; Obliczenia ilorazów d'Hondta dla każdego komitetu; Wskazanie pięciu najwyższych ilorazów
- **wos/p002/1#5** wzór: obliczenia; podział mandatów
  - AI: obliczenia ilorazów d'Hondta dla poszczególnych komitetów; wybór pięciu najwyższych ilorazów; podział mandatów: A – 2, B – 2, C – 1, D – 0
- **wos/p002/1#3** wzór: obliczenia (ilorazy d’Hondta)
  - AI: Zapisane obliczenia: ilorazy dla każdego komitetu (np. 42 000, 21 000, 14 000, 10 500 dla A itd.); Wskazanie pięciu najwyższych ilorazów jako podstawy podziału
- **wos/t002/2#3** wzór: pozytywny skutek: spadek inflacji
  - AI: Pozytywny skutek reform: szybki spadek inflacji z kilkuset procent (1989–1990) do ok. 35% w 1993 r.
- **wos/t002/2#2** wzór: negatywny skutek: wzrost bezrobocia
  - AI: negatywny skutek reform: gwałtowny wzrost bezrobocia (z 6,5% w 1990 r. do ponad 16% w 1993 r.); przyczyna wzrostu bezrobocia, np. likwidacja nierentownych zakładów i PGR
- **wos/t002/2#4** wzór: pozytywny – spadek inflacji; negatywny – wzrost bezrobocia
  - AI: Pozytywny skutek: szybki spadek inflacji (z kilkuset procent do ok. 35% w 1993 r.) i stabilizacja pieniądza.; Negatywny skutek: gwałtowny wzrost bezrobocia (do ponad 16% w 1993 r.) wskutek likwidacji nierentownych zakładów i PGR.
- **wos/t002/2#5** wzór: spadek inflacji; wzrost bezrobocia
  - AI: skutek pozytywny: szybki spadek inflacji (z 586% w 1990 r. do ok. 35% w 1993 r.) i stabilizacja pieniądza; skutek negatywny: gwałtowny wzrost bezrobocia (z 6,5% w 1990 r. do ponad 16% w 1993 r.) wskutek likwidacji nierentownych zakładów i PGR
- **wos/u002/1#2** wzór: różnica w większości potrzebnej do odwołania rządu
  - AI: Różnica dotycząca wymaganej większości głosów: w Polsce większość ustawowej liczby posłów (231), w Q zwykła większość.
- **wos/u002/1#3** wzór: różnica: konstruktywne wotum nieufności w Polsce
  - AI: Brak drugiej różnicy: w Polsce wniosek musi wskazywać kandydata na Prezesa RM (konstruktywne wotum nieufności), w Q nie trzeba wskazywać następcy.
- **wos/u002/1#4** wzór: dwie różnice: konstruktywność wotum, wymagana większość
  - AI: Różnica w charakterze wotum nieufności: w Polsce wniosek musi wskazywać kandydata na Prezesa RM, w Q nie trzeba wskazywać następcy.; Różnica w wymaganej większości: w Polsce większość ustawowej liczby posłów (231), w Q zwykła większość.; Poprawne wskazanie, że w materiale to parlament, a nie prezydent, odwołuje rząd w Q.
- **wos/u002/1#5** wzór: dwie konkretne różnice w zasadach odwołania rządu
  - AI: różnica w wymaganej większości do odwołania rządu (zwykła większość w Q a większość ustawowa 231 posłów w Polsce); różnica w wymogu wskazania następcy (konstruktywne wotum nieufności w Polsce, brak takiego wymogu w Q)
- **wos/g004/3#3** wzór: działanie z zakresu polityki rodzinnej
  - AI: Działanie państwa z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie, programy mieszkaniowe).
- **wos/g004/3#4** wzór: działanie z zakresu rynku pracy
  - AI: Działanie dotyczące rynku pracy, np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa kobiet i seniorów lub polityka migracyjna.
- **wos/g004/3#5** wzór: działanie dotyczące rynku pracy; działanie dotyczące polityki rodzinnej
  - AI: działanie dotyczące rynku pracy (np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa seniorów lub kobiet, polityka migracyjna); działanie z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie)
- **biologia/2025-czerwiec/22.1#3** wzór: trzy powiązania: milin, orlik i wywilżna → koliberek
  - AI: milin amerykański → koliberek; orlik kanadyjski → koliberek; wywilżna → koliberek
- **biologia/2025-czerwiec/22.1#4** wzór: kierunek zależności pokarmowych (do koliberka, potem do kota)
  - AI: Poprawny kierunek strzałek: milin amerykański, orlik kanadyjski i wywilżna jako zjadane organizmy wskazują na koliberka; Strzałka koliberek → kot domowy (kot zjada koliberka)
- **biologia/2026-czerwiec/5.1#3** wzór: czerwone światło 660 nm, sucha masa siewek soi, zależność od dawki
  - AI: wskazanie naświetlania nasion czerwonym światłem (660 nm); informacja, że wpływ na suchą masę siewek soi zależy od dawki (może zwiększać lub zmniejszać); odniesienie do suchej masy siewek soi
- **biologia/2026-czerwiec/5.1#4** wzór: zależność od dawki – efekt może być dodatni lub ujemny
  - AI: Informacja, że wpływ naświetlania czerwonym światłem (660 nm) zależy od dawki.; Wskazanie, że czerwone światło może zarówno zwiększać, jak i zmniejszać suchą masę siewek soi.; Odniesienie do suchej masy siewek jako mierzonej cechy.
- **biologia/2023-maj/5.4#2** wzór: związek z brakiem PS II (brak fotolizy wody, brak O₂)
  - AI: brak PS II w komórkach pochwy okołowiązkowej nie został powiązany z ograniczeniem fotooddychania; nie wyjaśniono, że bez fotolizy wody nie powstaje tlen konkurujący z CO₂ o RuBisCO
- **biologia/2023-maj/5.4#3** wzór: brak fotolizy wody i tlenu w komórkach pochwy
  - AI: Brak PS II oznacza brak fotolizy wody, więc nie powstaje tlen konkurujący z CO₂ o RuBisCO.; Wyjaśnienia związku z RuBisCO przy stężeniu CO₂ w pochwie (wskazanie, dla którego enzymu jest to istotne).
- **biologia/2023-maj/5.4#4** wzór: oba związki: wysokie stężenie CO₂ w pochwie; brak tlenu z fotolizy
  - AI: Wyjaśnienia, że wstępne wiązanie CO₂ i jego uwalnianie w pochwie okołowiązkowej podnosi tam stężenie CO₂ dla RuBisCO, ograniczając fotooddychanie.; Wyjaśnienia, że brak PS II w komórkach pochwy okołowiązkowej oznacza brak fotolizy wody i brak tlenu konkurującego z CO₂ o RuBisCO.
- **biologia/2026-czerwiec/2.1#2** wzór: funkcja chloroplastu: fotosynteza
  - AI: chloroplast – funkcja: fotosynteza (podano oddychanie komórkowe, co jest błędne)
- **biologia/2026-czerwiec/2.1#3** wzór: funkcje wszystkich trzech struktur
  - AI: wakuola: gromadzenie substancji i utrzymanie turgoru; ściana komórkowa: ochrona komórki i nadawanie kształtu; chloroplast: fotosynteza
- **biologia/2025-maj/14.1#3** wzór: E2 – ligaza łącząca fragmenty DNA
  - AI: E2 to ligaza, a nie helikaza; funkcja E2: łączenie fragmentów DNA wiązaniami fosfodiestrowymi
- **biologia/2025-maj/14.1#4** wzór: E1 – restryktaza (cięcie), E2 – ligaza (łączenie)
  - AI: E1 – restryktaza (enzym tnący DNA w określonych miejscach), a nie helikaza; E2 – ligaza łącząca fragmenty DNA wiązaniami fosfodiestrowymi, a nie restryktaza
- **chemia/2024-czerwiec/31#3** wzór: 1 – F (nie istnieją achiralne cząsteczki lecytyny)
  - AI: Punkt (1): poprawnie powinno być F, bo cząsteczki lecytyny są chiralne (asymetryczny atom węgla w glicerolu).
- **chemia/2024-czerwiec/31#4** wzór: 2 – P (lecytyna jest powierzchniowo czynna)
  - AI: Ocena drugiego zdania: lecytyna jest powierzchniowo czynna, czyli P, a nie F.
- **chemia/2025-czerwiec/14#3** wzór: równanie sumaryczne z O₂ i Cr³⁺
  - AI: udział O₂ jako substratu; produkt Cr³⁺ zamiast Cr²⁺; H₂O jako produkt; poprawny bilans wodoru i ładunków (2Cr + 6H⁺ + O₂ → 2Cr³⁺ + H₂ + 2H₂O)
- **chemia/2026-czerwiec/27#2** wzór: wzór drugiego produktu: anion kwasu karboksylowego
  - AI: Drugi produkt to anion kwasu karboksylowego (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻, a nie amina
- **chemia/2026-czerwiec/27#3** wzór: odczynnik NaOH(aq); wzór anionu kwasu karboksylowego
  - AI: Odczynnik: NaOH(aq) zamiast H₂SO₄(aq); Wzór drugiego produktu: anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻ (zamiast fenolu)
- **chemia/2025-czerwiec/10.1#2** wzór: chlor jest silniejszym utleniaczem niż jod
  - AI: Poprawne uzupełnienie: chlor jest silniejszym utleniaczem niż jod.
- **chemia/2025-czerwiec/10.1#3** wzór: NaI – jodek sodu; chlor jest silniejszym utleniaczem niż jod
  - AI: Wybór soli NaI (jodek sodu) zamiast NaF; Poprawne uzupełnienie: chlor jest silniejszym utleniaczem niż jod; Poprawne uzupełnienie zdania: nie jest silniejszym utleniaczem niż fluor (to błąd w odpowiedzi)
- **geografia/2023-czerwiec/19.1#3** wzór: odpływ z powiatów o wysokim bezrobociu, napływ tam, gdzie jest niskie
  - AI: wskazanie, że z powiatów o wysokim bezrobociu ludzie odpływają; wskazanie, że do powiatów o niskim bezrobociu (np. wokół Warszawy) napływają
- **geografia/2023-czerwiec/19.1#4** wzór: kierunek migracji: z powiatów o wysokim bezrobociu
  - AI: Poprawny kierunek migracji: z powiatów o wysokim bezrobociu odpływ, do powiatów o niskim bezrobociu (np. wokół Warszawy) napływ; Wskazanie, że zróżnicowanie bezrobocia jest czynnikiem wypychającym i przyciągającym
- **geografia/2025-czerwiec/5.1#2** wzór: 1 – P; 2 – F
  - AI: Zdanie 1 (najdłuższy dzień 22 grudnia w punkcie D) jest prawdziwe, a nie fałszywe.; Zdanie 2 (największa prędkość liniowa punktu B) jest fałszywe, a nie prawdziwe.
- **geografia/2025-czerwiec/5.1#3** wzór: 2 – F
  - AI: Poprawna ocena zdania 2 (F zamiast P)
- **geografia/2023-czerwiec/12.2#2** wzór: przemieszczenie okruchów: spadanie (odpadanie) pod wpływem grawitacji
  - AI: Nazwa procesu przemieszczania okruchów grawitacyjnie (odpadanie/obryw) jako przyczyny ich znalezienia się u podnóża
- **geografia/2023-czerwiec/12.2#3** wzór: okruchy spadły grawitacyjnie (odpadanie)
  - AI: drugi proces: grawitacyjne przemieszczanie okruchów (odpadanie) i ich gromadzenie się u podnóża
- **geografia/2023-czerwiec/12.2#4** wzór: wietrzenie fizyczne; odpadanie grawitacyjne okruchów
  - AI: wietrzenie fizyczne skały (np. dobowe wahania temperatury, zamarzanie wody w szczelinach); odpadanie/grawitacyjne przemieszczanie okruchów i ich gromadzenie się u podnóża
- **geografia/2024-maj/4.1#2** wzór: Y – nasyp bocznicy kolejowej do wywozu węgla
  - AI: Y to nasyp, a nie staw osiadania; wskazanie, że po nasypie biegła bocznica kolejowa służąca do wywozu węgla
- **geografia/2024-maj/4.1#3** wzór: X – hałdy; Y – nasyp bocznicy kolejowej
  - AI: X: hałdy, czyli zwałowiska skały płonnej wydobytej razem z węglem; Y: nasyp, po którym biegła bocznica kolejowa do wywozu węgla; wskazanie związku obu obiektów z wydobyciem i transportem węgla
- **geografia/2024-grudzien/15.1#3** wzór: A – 2, kenozoik; B – 3, kenozoik; C – 1, mezozoik
  - AI: A: fotografia 2 i kenozoik; B: fotografia 3 i kenozoik; C: fotografia 1 i mezozoik
- **historia/2025-czerwiec/15#2** wzór: uzasadnienie odwołujące się do źródeł (praca organiczna, przemysł)
  - AI: uzasadnienie odwołujące się do źródeł, np. że praca w przemyśle, handlu i nauce to program pracy organicznej, a nie walki zbrojnej
- **historia/2024-maj/7#2** wzór: uzasadnienie z datami lub wydarzeniami z fragmentów
  - AI: uzasadnienie odwołujące się do treści fragmentów A i B (np. wyprawa Henryka V w 1109 r. w obronie Zbigniewa versus spór Bolesława Śmiałego z biskupem Stanisławem w 1079 r.)
- **historia/2025-czerwiec/15#3** wzór: A – praca w przemyśle (praca organiczna)
  - AI: Wskazanie poprawnej ilustracji A jako nawiązującej do programu.; Odwołanie do źródła 1: praca w przemyśle, handlu i nauce jako budowanie siły gospodarczej.; Odwołanie do źródła 2: regulamin fabryki jako przykład pracy organicznej.
- **historia/2024-maj/7#3** wzór: A – późniejsze (1109 r.); B – 1079 r.
  - AI: Poprawne rozstrzygnięcie: fragment A jest późniejszy.; Uzasadnienie odwołujące się do dat i treści źródeł (1109 r. wobec 1079 r.).
- **historia/2024-grudzien/23#2** wzór: 3 – F
  - AI: Zdanie 3 powinno być ocenione jako F (wydarzenia z fragmentu B nie były następstwem fragmentu A).
- **historia/2024-grudzien/23#3** wzór: 1 – F
  - AI: Zdanie 1 powinno być ocenione jako F, ponieważ interwencja (1968) poprzedziła aksamitną rewolucję (1989).
- **historia/2024-grudzien/23#4** wzór: 1 – F; 2 – P; 3 – F
  - AI: Zdanie 1: poprawna ocena to F (interwencji nie poprzedziła aksamitna rewolucja, lecz ta rewolucja to wydarzenia z 1989 r., późniejsze niż interwencja z 1968 r.); Zdanie 2: poprawna ocena to P (w interwencji w Czechosłowacji uczestniczyły wojska PRL); Zdanie 3: poprawna ocena to F (wydarzenia z fragmentu B nie były następstwem fragmentu A w takim sensie, jak zakłada zdanie)
- **historia/2023-czerwiec/4#2** wzór: Cesarstwo Bizantyjskie (wschodniorzymskie)
  - AI: Nazwa państwa: Cesarstwo Bizantyjskie (wschodniorzymskie)
- **historia/2023-czerwiec/4#3** wzór: Karol Wielki
  - AI: Poprawne imię i przydomek władcy: Karol Wielki
- **historia/2023-czerwiec/4#4** wzór: Karol Wielki; Cesarstwo Bizantyjskie
  - AI: Imię i przydomek władcy: Karol Wielki; Nazwa państwa: Cesarstwo Bizantyjskie (wschodniorzymskie)
- **wos/2023-maj/6.1#3** wzór: 2. P
  - AI: Poprawna ocena stwierdzenia 2 (P), a nie F
- **wos/2023-maj/6.1#4** wzór: 1. P
  - AI: Poprawna ocena stwierdzenia 1: P (większość respondentów w każdym badaniu wskazywała cechę autoidentyfikacji).
- **wos/2023-czerwiec/18.2#2** wzór: przepis 1 – Kodeks wykroczeń
  - AI: Przepis 1 powinien być przyporządkowany do Kodeksu wykroczeń, a nie do Kodeksu karnego.
- **wos/2023-czerwiec/18.2#3** wzór: oba przyporządkowania
  - AI: Przepis 1: Kodeks wykroczeń (podano Kodeks postępowania karnego); Przepis 2: Kodeks postępowania karnego (podano Kodeks wykroczeń)
- **wos/2023-maj/9.1#2** wzór: różnica w koncepcji mandatu: wolny (Senat) – związany (Bundesrat)
  - AI: Koncepcja mandatu: wskazanie, że członkowie Bundesratu mają mandat związany (imperatywny), a senatorowie mandat wolny; Koncepcja mandatu: wskazanie, że członków Bundesratu można odwołać przez rządy krajów, a senatorów wyborcy nie mogą odwołać
- **wos/2023-maj/9.1#3** wzór: mandat wolny senatorów, związany członków Bundesratu
  - AI: Poprawne określenie koncepcji mandatu: senatorowie mają mandat wolny, a członkowie Bundesratu mandat imperatywny (związany).
- **wos/2023-maj/9.1#4** wzór: różnica w sposobie powoływania; różnica w koncepcji mandatu
  - AI: Sposób powoływania członków Bundesratu: powoływani przez rządy krajów związkowych, a senatorzy RP wybierani w wyborach.; Koncepcja mandatu: senatorowie RP mają mandat wolny, a członkowie Bundesratu mandat imperatywny (związany).
- **wos/2026-maj/8.2#2** wzór: okres kadencji: 5 lat
  - AI: okres kadencji: 5 lat (podano 4 lata)
- **wos/2026-maj/8.2#3** wzór: organ jednoosobowy: Rzecznik Praw Obywatelskich
  - AI: 1. jednoosobowy organ: Rzecznik Praw Obywatelskich (KRRiT jest organem kolegialnym)
- **wos/2024-maj/17.4#2** wzór: ETPC – Rada Europy
  - AI: Poprawne wskazanie, że ETPC jest instytucją systemu ochrony praw człowieka Rady Europy, a nie ONZ
- **wos/2026-maj/8.2#4** wzór: Rzecznik Praw Obywatelskich; Sejm; 5 lat
  - AI: 1. Rzecznik Praw Obywatelskich (podano Prezydent); 2. Sejm (podano Senat); 3. 5 lat (podano 6 lat)
- **wos/2024-maj/17.4#3** wzór: wskazanie ETPC (Rada Europy)
  - AI: Wskazania instytucji spoza systemu instytucjonalnego UE wymienionej w materiale (np. Europejski Trybunał Praw Człowieka).; Uzasadnienia, że instytucja ta należy do systemu Rady Europy, a nie UE.
- **wos/2026-maj/16.2#2** wzór: pełna nazwa (polecenie wymaga pełnej nazwy)
  - AI: pełna polska nazwa organizacji: Organizacja Narodów Zjednoczonych
- **wos/2026-maj/16.2#3** wzór: Organizacja Narodów Zjednoczonych
  - AI: Pełna polska nazwa organizacji: Organizacja Narodów Zjednoczonych
- **wos/2026-czerwiec/17.1#2** wzór: reprywatyzacja
  - AI: nazwa rodzaju przekształceń własnościowych zdefiniowanego w tekście 1: reprywatyzacja
- **wos/2024-maj/14.2#2** wzór: Kodeks cywilny
  - AI: Poprawna nazwa: Kodeks cywilny
- **wos/2024-czerwiec/3.2#2** wzór: druga nazwa normy
  - AI: Druga poprawna nazwa rodzaju normy społecznej, np. normy moralne/etyczne lub normy religijne.
- **wos/2026-czerwiec/13.2#2** wzór: uzasadnienie z nazwą organu (NIK)
  - AI: nazwa Najwyższej Izby Kontroli w uzasadnieniu; odwołanie do sposobu powołania Prezesa z przepisu Konstytucji; odwołanie do działań organu opisanych w tekście
- **wos/2024-czerwiec/2.1#2** wzór: koczowniczy tryb życia / przemieszczanie się ze stadami
  - AI: odwołanie do koczowniczego (nomadycznego) trybu życia; związek przemieszczania się z hodowlą zwierząt (wielbłądów i kóz)
- **wos/2024-maj/16.2#2** wzór: tak – rezolucja RB ONZ
  - AI: poprawne rozstrzygnięcie: Tak; uzasadnienie wskazujące na rezolucję Rady Bezpieczeństwa ONZ (S/RES/781)
- **wos/2023-czerwiec/10.2#2** wzór: Szwajcaria należy do Schengen
  - AI: numer państwa (3); poprawne wskazanie, że Szwajcaria nie należy do strefy euro (a należy do strefy Schengen)
- **wos/2023-maj/12.2#2** wzór: wydatki > dochody → deficyt
  - AI: Rozstrzygnięcie: Tak, budżet zakłada deficyt.; Porównanie dochodów z wydatkami na podstawie danych z uchwały.
- **wos/2025-czerwiec/17.1#2** wzór: dolna granica kary < 3 lat → występek
  - AI: Poprawne rozstrzygnięcie: Nie.; Odniesienie do dolnej granicy kary (rok pozbawienia wolności) i do progu 3 lat z art. 7 § 2 k.k.
- **wos/2023-maj/10.1#2** wzór: 2. USA
  - AI: Poprawna nazwa państwa 2: Stany Zjednoczone (USA) zamiast Wielkiej Brytanii
- **wos/2025-czerwiec/3.2#2** wzór: uzasadnienie: mała grupa pierwotna, nacisk na zgodność z normami
  - AI: Odniesienia do wpływu normatywnego, czyli chęci zachowania przychylności i uniknięcia odrzucenia w grupie; Odwołania do tekstu 2: naciski normatywne są skuteczniejsze, gdy pochodzą od osób darzących nas przyjaźnią, miłością i szacunkiem; Wskazania, że rodzina jest grupą małą i pierwotną, co ułatwia skłonienie do zachowania zgodnego z oczekiwaniami grupy