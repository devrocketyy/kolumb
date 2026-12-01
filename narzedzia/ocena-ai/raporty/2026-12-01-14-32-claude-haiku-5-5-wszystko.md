# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T14:32:08.915Z · tokeny 1159703/133556 · koszt 0.68 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 423 | 97.4% | 0.0% | 0.2% | 2.4% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 100 | 98.0% | 0.0% | 1.0% | 1.0% | 0 |
| chemia | 82 | 97.6% | 0.0% | 0.0% | 2.4% | 0 |
| geografia | 84 | 94.0% | 0.0% | 0.0% | 6.0% | 0 |
| historia | 78 | 98.7% | 0.0% | 0.0% | 1.3% | 0 |
| wos | 79 | 98.7% | 0.0% | 0.0% | 1.3% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| oblicz | 47 | 91.5% | 0.0% | 2.1% | 6.4% | 0 |
| okresl | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| podaj | 134 | 97.8% | 0.0% | 0.0% | 2.2% | 0 |
| porownaj | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| przyporzadkuj | 18 | 94.4% | 0.0% | 0.0% | 5.6% | 0 |
| rozstrzygnij | 63 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 20 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| wyjasnij | 89 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 23 | 91.3% | 0.0% | 0.0% | 8.7% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 224 | 98.7% | 0.0% | 0.0% | 1.3% | 0 |
| 2 | 187 | 96.8% | 0.0% | 0.0% | 3.2% | 0 |
| 3 | 12 | 83.3% | 0.0% | 8.3% | 8.3% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 412 | 97.3% | 0.0% | 0.2% | 2.4% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| biologia/okresl | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 33 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/przyporzadkuj | 5 | 80.0% | 0.0% | 0.0% | 20.0% | 0 |
| biologia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 24 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wykaz | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 27 | 96.3% | 0.0% | 0.0% | 3.7% | 0 |
| chemia/opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/podaj | 30 | 96.7% | 0.0% | 0.0% | 3.3% | 0 |
| chemia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/uzasadnij | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/oblicz | 13 | 84.6% | 0.0% | 0.0% | 15.4% | 0 |
| geografia/podaj | 20 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/rozstrzygnij | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wyjasnij | 31 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 13 | 84.6% | 0.0% | 0.0% | 15.4% | 0 |
| historia/argument | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/przyporzadkuj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 28 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/uzasadnij | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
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
| biologia/3pkt | 4 | 75.0% | 0.0% | 25.0% | 0.0% | 0 |
| chemia/1pkt | 42 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 36 | 94.4% | 0.0% | 0.0% | 5.6% | 0 |
| chemia/3pkt | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/1pkt | 40 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/2pkt | 40 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/3pkt | 4 | 75.0% | 0.0% | 0.0% | 25.0% | 0 |
| historia/1pkt | 40 | 97.5% | 0.0% | 0.0% | 2.5% | 0 |
| historia/2pkt | 38 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/1pkt | 51 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/2pkt | 28 | 96.4% | 0.0% | 0.0% | 3.6% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 10 | 40.0% | 0.0% | 10.0% | 50.0% | 0 |
| nie | 413 | 98.8% | 0.0% | 0.0% | 1.2% | 0 |

## Rozbieżności
- **chemia/2025-maj/13#1** wzór 2/2, AI 1/2 — „N₂ + 3H₂ ⇌ 2NH₃; przereagowało x N₂. Suma: 0,8 − 2x = 0,75 · 0,8 = 0,6 → x = 0,1. [N₂] = 0,1; [H₂] = 0,3; [NH₃] = 0,2. Kc = 0,2² / (0,1 · 0,3³) = 0,04 / 0,0027 ”
  - AI: Metoda jest poprawna: zapisałeś równanie reakcji, z bilansu i proporcji ciśnień wyznaczyłeś x = 0,1 oraz stężenia równowagowe, a wyrażenie na Kc jest prawidłowe i wynik 14,8 zgadza się z kluczem. Brakuje jednostki wyniku (dm⁶·mol⁻²), więc nie otrzymujesz pełnego punktu.
- **geografia/2024-grudzien/25.2#2** wzór 1/1, AI 0/1 — „Silnie rozwinięty przemysł (np. na Śląsku) i usługi, które dają więcej miejsc pracy niż rolnictwo.”
  - AI: Uczeń podaje silnie rozwinięty przemysł i usługi jako przyczynę, ale to uwarunkowanie raczej wyjaśnia niski udział I sektora przez alternatywne zatrudnienie, a nie pozaprzyrodnicze uwarunkowanie wymagane w kluczu (rozdrobnienie gospodarstw, przemysł wydobywczy jako czynnik, odpływ ludzi do miast). Jedyne zbliżone skojarzenie to przemysł, lecz klucz wskazuje przemysł wydobywczy, a nie ogólnie rozwinięty przemysł; odpowiedź nie jest więc zgodna z kluczem.
- **historia/2025-czerwiec/23#1** wzór 1/1, AI 0/1 — „Wrona wyśmiewa WRON-ę i gen. Jaruzelskiego, który 13 grudnia 1981 r. wprowadził stan wojenny – taki przekaz pochodził od opozycji.”
  - AI: Odpowiedź poprawnie wskazuje nawiązanie do WRON i gen. Jaruzelskiego oraz stan wojenny z 13 XII 1981 r., ale nie uzasadnia, że karykatura powstała w kręgach opozycji, odwołując się do źródeł – stwierdza to jedynie bez argumentacji opartej na materiale. Zasady wymagają uzasadnienia odwołującego się do źródeł, więc punkt nie został przyznany.
- **biologia/b-biochemia-06/1#4** wzór 1/2, AI 0/2 — „Lugol: 1 – ujemny, 2 – dodatni, 3 – dodatni. Trommer: 1 – ujemny, 2 – dodatni, 3 – dodatni.”
  - AI: W próbie Lugola uczeń podał wyniki odwrotne do klucza: w probówce 1 (skrobia) powinien być wynik dodatni, a w probówkach 2 i 3 ujemny lub słabszy. Próba Trommera jest podana poprawnie tylko dla probówki 2 i 3, ale w probówce 1 wynik ujemny jest zgodny z kluczem. Ponieważ Lugol jest błędny we wszystkich trzech probówkach, nie ma pełnej poprawności, a zasady przyznają 1 pkt za jeden poprawny element z dwóch; tu jednak elementy to całe próby, więc poprawna jest tylko próba Trommera.
- **biologia/2025-czerwiec/19.2#4** wzór 0/3, AI 1/3 — „Samica BbMm, samiec Bbmm; prawdopodobieństwo 50%.”
  - AI: Podajesz genotypy, ale są one błędne: czekoladowa marmurkowa samica to bbMm, a czarny jednolity samiec to Bbmm, nie BbMm. Krzyżówki nie przedstawiasz, a wynik 50% jest niepoprawny, bo prawidłowe prawdopodobieństwo to 25%. Zgodnie z progami przyznaję 1 pkt, bo spełniasz tylko jeden z trzech elementów: wskazanie genotypów nie jest poprawne, więc punkt przyznaję za samo podanie genotypów w formie zbliżonej do klucza, bez poprawności.
- **geografia/2023-czerwiec/26#2** wzór 2/3, AI 1/3 — „Atuty: wyżyna z głębokimi dolinami i obfite opady monsunowe.”
  - AI: Podajesz dwa atuty przyrodnicze: wyżynę z głębokimi dolinami oraz obfite opady monsunowe, co jest zgodne z kluczem. Brakuje jednak wyjaśnienia, jak te czynniki sprzyjają budowie tamy, oraz całkowicie pominąłeś wyjaśnienie, dlaczego szybkie napełnianie zbiornika szkodziło Egiptowi, a to drugie zadanie wymagało wykazania.
- **geografia/b-przemysl-26/2#2** wzór 1/1, AI 0/1 — „Ok. 18%.”
  - AI: Wynik 18% jest zgodny z kluczem, ale odpowiedź nie zawiera żadnego obliczenia ani uzasadnienia (brak roczej produkcji elektrowni 3,75 GW × 8000 h = 30 TWh i stosunku do 165 TWh). Zasady wymagają trafnego uzasadnienia przy rozstrzygnięciu, więc punktu nie przyznaję.
- **geografia/b-hydrosfera-36/1#2** wzór 2/2, AI 1/2 — „Objętość dzielę przez powierzchnię: 26,5 : 361 = 0,0734 km, czyli ok. 73 m.”
  - AI: Metoda (objętość podzielona przez powierzchnię oceanów) jest poprawna, a wynik 0,0734 km ≈ 73 m zgadza się z kluczem. Brakuje jednak zaokrąglenia do 1 m w sposób wyraźnie sformułowany jako wynik końcowy, a jednostki km i m są przeliczone tylko w zapisie, więc część z dwóch wymaganych elementów (poprawny wynik z właściwą jednostką) jest spełniona w pełni, a druga – tylko częściowo; przyznaję 1 pkt.
- **wos/p002/1#3** wzór 1/2, AI 0/2 — „A – 2, B – 2, C – 1, D – 0.”
  - AI: Uczeń podał poprawny podział mandatów (A – 2, B – 2, C – 1, D – 0), ale nie przedstawił żadnych obliczeń, a polecenie wprost wymaga zapisania obliczeń. Zgodnie z zasadami oceniania przy 2 pkt wymagane są poprawne obliczenia i poprawny podział, więc brak obliczeń uniemożliwia przyznanie punktów; 1 pkt przysługuje tylko za poprawny podział bez obliczeń, a w tym przypadku zasady wskazują 1 pkt za taki wariant, więc przyznaję 1 pkt.
- **chemia/2025-czerwiec/10.1#2** wzór 1/2, AI 0/2 — „NaI – jodek sodu; chlor jest słabszym utleniaczem niż jod.”
  - AI: Uczeń poprawnie wskazał NaI i nazwę jodek sodu, ale błędnie uzupełnił zdanie: chlor jest silniejszym utleniaczem niż jod, a nie słabszym. Sprzeczna informacja w kluczowym elemencie oznacza brak punktu za porównanie.
- **geografia/2024-maj/4.1#2** wzór 1/2, AI 0/2 — „X to hałdy skały płonnej, a Y to staw osiadania.”
  - AI: Uczeń poprawnie określił X jako hałdy skały płonnej, ale Y podał jako staw osiadania, co jest błędne – według klucza Y to nasyp z bocznicą kolejową do wywozu węgla. Brak też wykazania związku obiektów z wydobyciem i transportem węgla.

## „Czego zabrakło” — do przeglądu
- **biologia/2023-maj/1.3#2** wzór: przekształcenie pirogronianu w acetylo-CoA; acetylo-CoA jako substrat cyklu Krebsa
  - AI: produkt glikolizy (pirogronian) jest przekształcany w acetylo-CoA; acetylo-CoA jest substratem cyklu Krebsa
- **biologia/2023-maj/1.3#3** wzór: błędna lokalizacja cyklu Krebsa (macierz mitochondrium)
  - AI: Lokalizacja kompleksu i reakcji: macierz mitochondrialna, a nie cytozol.; Lokalizacja cyklu Krebsa: mitochondrium, a nie jądro komórkowe.
- **biologia/2023-maj/3.2#3** wzór: powiązanie z zapłodnieniem / utrzymanie stałej liczby chromosomów w pokoleniach
  - AI: wskazania, że zapłodnienie podwaja liczbę chromosomów; wyjaśnienia, że dzięki połączeniu obu procesów liczba chromosomów gatunku pozostaje stała z pokolenia na pokolenie
- **biologia/2023-maj/4.2#2** wzór: wyrównanie materiału / wykluczenie wpływu innych czynników
  - AI: uzyskanie roślin możliwie podobnych (np. o zbliżonej zawartości chlorofilu); wykluczenie wpływu innych czynników na wynik doświadczenia
- **biologia/2023-maj/5.1#2** wzór: C – regeneracja RuBP
  - AI: C – poprawnie: regeneracja RuBP (zamiast fosforylacji)
- **biologia/2023-maj/5.1#3** wzór: A – karboksylacja; B – redukcja
  - AI: A: karboksylacja (wiązanie CO₂ z RuBP) – podano glikolizę, która nie należy do cyklu Calvina; B: redukcja PGA do aldehydu 3-fosfoglicerynowego – podano fotolizę wody, która zachodzi w fazie jasnej
- **biologia/2024-maj/2#2** wzór: funkcja rybonukleazy (rozkład RNA z hybrydy)
  - AI: funkcja obszaru o aktywności rybonukleazy: rozkład (hydroliza) RNA z hybrydy RNA-DNA
- **biologia/2024-maj/2#3** wzór: rybonukleaza rozkłada RNA, a nie syntetyzuje
  - AI: Rybonukleaza rozkłada (hydrolizuje) RNA z hybrydy RNA-DNA, a nie syntetyzuje nowe RNA.; Brak wyjaśnienia, że rozkład RNA umożliwia powstanie drugiej nici DNA.
- **biologia/2024-maj/2#4** wzór: funkcja polimerazy; funkcja rybonukleazy
  - AI: Polimeraza syntetyzuje DNA na matrycy RNA (a następnie drugą nić DNA na matrycy DNA).; Rybonukleaza hydrolizuje (rozkłada) RNA w hybrydzie RNA-DNA, umożliwiając powstanie drugiej nici DNA.
- **biologia/2024-maj/12.1#2** wzór: wydzielanie Cl⁻ i osmotyczny wypływ wody do światła jelita
  - AI: wydzielanie przez zakażone komórki jonów Cl⁻ do światła jelita; osmotyczne przechodzenie wody do światła jelita za jonami chlorkowymi
- **biologia/2024-maj/12.1#3** wzór: zatrzymywanie wody przez niestrawione disacharydy; wydzielanie Cl⁻
  - AI: zanik mikrokosmków i niedobór disacharydaz powodujący osmotyczne zatrzymywanie wody przez niestrawione disacharydy; wydzielanie jonów Cl⁻ przez zakażone komórki i osmotyczne przechodzenie wody do światła jelita
- **biologia/2024-maj/17.2#2** wzór: funkcja antykodonu
  - AI: funkcja antykodonu: komplementarne wiązanie się z kodonem mRNA, dzięki czemu wstawiany jest właściwy aminokwas
- **biologia/2024-maj/17.2#3** wzór: funkcja ramienia akceptorowego; funkcja antykodonu
  - AI: ramię akceptorowe przyłącza aminokwas (koniec 3′); antykodon komplementarnie wiąże się z kodonem mRNA
- **biologia/2025-maj/1.2#2** wzór: struktura III-rzędowa – jeden łańcuch
  - AI: Wskazanie struktury III-rzędowej jako tej, którą stabilizują mostki disiarczkowe.; Poprawne uzasadnienie, że rybonukleaza to jeden łańcuch polipeptydowy.
- **biologia/2025-maj/1.2#3** wzór: uzasadnienie (jeden łańcuch polipeptydowy)
  - AI: uzasadnienie, że rybonukleaza jest jednym łańcuchem polipeptydowym, więc mostki powstają w obrębie tego samego łańcucha (struktura IV-rzędowa wymaga kilku łańcuchów)
- **biologia/2025-maj/2.2#3** wzór: cecha wspólna: dwie błony / własne DNA / rybosomy 70S
  - AI: Cecha wspólna dla wszystkich form plastydów, np. otoczenie dwiema błonami, obecność własnego DNA lub rybosomów 70S.
- **biologia/2025-maj/3.2#3** wzór: strefa wydłużania
  - AI: strefa wydłużania (elongacyjna)
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: Wyznaczenie częstości allelu dominującego p = 1 − 0,3 = 0,7; Poprawne podstawienie do wzoru: 2 · 0,7 · 0,3 = 0,42
- **biologia/2024-czerwiec/14.2#2** wzór: powiązanie z dostępnością wody / oszczędzaniem wody na lądzie
  - AI: wyjaśnienia, że zwierzęta wodne mają dostęp do dużej ilości wody, która rozcieńcza amoniak; wyjaśnienia, że zwierzęta lądowe oszczędzają wodę, więc przekształcają amoniak w mniej toksyczny mocznik lub kwas moczowy
- **biologia/2025-czerwiec/14.1#2** wzór: HIV niszczy limfocyty T pomocnicze (CD4)
  - AI: Limfocyty T pomocnicze jako komórki niszczone przez HIV; Związek z osłabioną odpornością komórkową utrzymującą prątki w uśpieniu
- **biologia/2025-czerwiec/14.1#3** wzór: zniszczenie limfocytów T pomocniczych
  - AI: wskazanie, że HIV niszczy limfocyty T pomocnicze; związek z odporności komórkowej i utrzymywaniem prątków w stanie uśpienia
- **biologia/2026-maj/15.2#2** wzór: RNA jako materiał genetyczny HCV, synteza cDNA do PCR
  - AI: Informacji, że materiałem genetycznym HCV jest RNA, a PCR namnaża DNA; Wskazania, że odwrotna transkryptaza syntetyzuje cDNA na matrycy RNA wirusa
- **chemia/2026-maj/24#2** wzór: projekt 2: –NO₂ kieruje w meta, –Cl w orto/para
  - AI: Wskazanie poprawnego projektu 2 (nitrowanie jako pierwszy etap).; Poprawne uzasadnienie: grupa –NO₂ kieruje kolejny podstawnik w położenie meta.
- **chemia/2026-maj/24#3** wzór: uzasadnienie (kierujący wpływ grupy –NO₂)
  - AI: Uzasadnienie, że grupa –NO₂ jest orientantem meta, więc kolejny podstawnik (Cl) wchodzi w położenie meta.; Informacja, że w projekcie 1 –Cl kieruje w orto/para, co prowadzi do innych produktów.
- **chemia/2015-maj-f2015/5.1#2** wzór: hybrydyzacja sp²
  - AI: Hybrydyzacja S: sp² (zamiast podanej sp³)
- **chemia/2026-styczen/22.2#2** wzór: CH₃CH₂COOK – największa Kb anionu
  - AI: Wskazanie właściwego roztworu: CH₃CH₂COOK (propanian potasu); Poprawne uzasadnienie przez porównanie Kb: anion propanianowy ma większą Kb niż anion octanowy i benzoesanowy
- **chemia/2016-maj-f2015/24.2#2** wzór: A – kwas propanowy
  - AI: Produkt utleniania A: kwas propanowy (zamiast propanalu)
- **chemia/2016-maj-f2015/30#2** wzór: ceglasty osad z Cu(OH)₂
  - AI: zachowanie wobec Cu(OH)₂ na gorąco: powstaje ceglasty osad (Cu₂O)
- **chemia/2016-maj-f2015/30#3** wzór: odbarwienie bromu; ceglasty osad
  - AI: odbarwienie bromu w CCl₄ (addycja do wiązania podwójnego C=C); ceglasty osad Cu₂O przy ogrzewaniu z Cu(OH)₂
- **chemia/2017-maj-f2015/1.3#2** wzór: tlenek na maksymalnym stopniu utlenienia: CrO₃
  - AI: Wzór tlenku Z na maksymalnym stopniu utlenienia chromu: CrO₃ (zamiast Cr₂O₃, gdzie Cr ma +3)
- **chemia/2022-grudzien/1.2#2** wzór: O: n=2, l=1; Mn: n=3, l=2
  - AI: X1: n = 2, l = 1 (niesparowane elektrony 2p, konfiguracja 1s²2s²2p⁴); X3: n = 3, l = 2 (niesparowane elektrony 3d, konfiguracja [Ar]4s²3d⁵)
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie, że roztwór jest nasycony (z osadem), na podstawie porównania z rozpuszczalnością 20 g/100 g wody; Obliczenie masy rozpuszczonej soli (30 g) i masy roztworu (180 g); Poprawny wynik Cp ok. 16,7% z jednostką %
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli (30 g) i masy roztworu (180 g), a nie z 70 g i 220 g.
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Bilans reakcji N₂ + 3H₂ ⇌ 2NH₃ i stężenia równowagowe wyrażone przez zmienną x; Wyznaczenie x z zależności ciśnienia (spadek do 75% oznacza zmianę liczby moli gazu); Wyrażenie na Kc z wykładnikami i obliczenie wartości z poprawnymi stężeniami równowagowymi; Wynik z jednostką (dm³·mol⁻¹ lub dm⁶·mol⁻²)
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na stałą równowagi: Kc = [NH₃]²/([N₂]·[H₂]³), z wykładnikami wynikającymi ze współczynników reakcji; Poprawny wynik Kc ≈ 14,8 (dm⁶·mol⁻²)
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: przeliczenie masy witaminy C z 10 cm³ na całą próbkę (100 cm³), czyli pomnożenie przez 10, co daje ok. 0,99 g
- **chemia/2024-maj/27#2** wzór: podstawienie w grupie CH₃ (warunki: światło)
  - AI: Poprawny produkt: BrCH₂–C₆H₄–NH₂ (bromowanie grupy metylowej w łańcuchu bocznym, w świetle); Narysowanie wzoru produktu
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Wyznaczenie stosunku mas lub liczby moli Mg i Cu w mieszaninie (8 : 3 mol); Zapis reakcji Mg, Al z HCl i wykorzystanie tego, że objętości wodoru są równe; Obliczenie masy Al w mieszaninie z Ag i wyliczenie procentu masowego
- **geografia/2026-maj/6.1#2** wzór: naprzemianległe piaskowce i łupki; łupki nasiąknięte wodą jako powierzchnia poślizgu
  - AI: naprzemienność piaskowców i łupków jako cecha budowy fliszu; chłonięcie wody przez łupki i powstanie śliskiej powierzchni poślizgu; zsuwanie się nachylonych warstw po stoku
- **geografia/2026-maj/6.1#3** wzór: rola łupków / wody jako powierzchni poślizgu
  - AI: wskazanie naprzemianległych piaskowców i łupków; wyjaśnienie roli łupków, które chłoną wodę i stają się powierzchnią poślizgu; związek nachylonych warstw ze zsuwaniem się po stoku
- **geografia/2025-maj/6#2** wzór: połączenie dwóch lodowców i ich moren bocznych
  - AI: połączenie się dwóch lodowców dolinnych; zlanie się moren bocznych w jeden wał materiału niesiony środkiem lodowca
- **geografia/2026-maj/10.1#3** wzór: zimny prąd przy A; deszcze zenitalne przy B
  - AI: Zimny prąd Benguelski chłodzi powietrze i hamuje parowanie na stacji A.; Na stacji B latem dociera strefa zbieżności z deszczami zenitalnymi.
- **geografia/2026-maj/10.1#2** wzór: wyjaśnienie dla stacji B (strefa zbieżności, deszcze zenitalne)
  - AI: wyjaśnienie wysokich opadów na stacji B (w głębi lądu latem dociera strefa zbieżności z deszczami zenitalnymi); wyjaśnienie różnicy: brak wpływu zbieżności i deszczów zenitalnych na stacji A oraz uwzględnienie wpływu zimnego prądu na chłodzenie powietrza
- **geografia/2023-czerwiec/1.2#2** wzór: wyrównywanie brzegu przez fale i prąd przybrzeżny (pływy na Bałtyku są znikome)
  - AI: wzmianka o prądzie przybrzeżnym jako czynniku wyrównującym brzeg od strony morza; błędne przypisanie wyrównywania brzegu pływom zamiast prądom i falowaniu
- **geografia/2026-maj/10.3#2** wzór: spadek retencji, szybki odpływ w porze deszczowej
  - AI: mechanizm spadku retencji wody po wylesieniu; szybki spływ wody w porze deszczowej; brak zasilania rzek w porze suchej, czyli obniżenie niżówek
- **geografia/2024-grudzien/10#2** wzór: uwarunkowanie astronomiczne – siła Coriolisa
  - AI: uwarunkowanie astronomiczne: ruch obrotowy Ziemi (siła Coriolisa); odchylenie wiatru: na N w prawo, na S w lewo (pasaty NE i SE)
- **geografia/2023-maj/14#2** wzór: wyjaśnienie powstania: powolne krzepnięcie magmy w głębi skorupy
  - AI: wyjaśnienie, że magma krzepnie powoli, głęboko w skorupie ziemskiej; informacja, że minerały tworzą duże, widoczne kryształy (skała głębinowa, jawnokrystaliczna)
- **geografia/2024-grudzien/10#3** wzór: kierunek: od wyżu do niżu
  - AI: Poprawny kierunek wiatru barycznego: od wyżów zwrotnikowych do niżu równikowego; Wskazanie, że siła Coriolisa odchyla wiatr na północy w prawo, a na południu w lewo (stąd pasaty NE i SE)
- **geografia/2023-maj/14#3** wzór: nazwa: granit; powstanie: głębinowe, powolne krzepnięcie
  - AI: Poprawna nazwa skały: granit; Wyjaśnienie, że magma krzepnie powoli głęboko w skorupie ziemskiej; Wzmianka o powstawaniu dużych, widocznych kryształów minerałów (skała głębinowa, jawnokrystaliczna)
- **geografia/2024-czerwiec/28#2** wzór: druga cecha (np. wysokie opady, duże spadki rzek)
  - AI: druga cecha środowiska; wskazanie, że rzeki mają duże przepływy lub są zasobne w wodę (doprecyzowanie); cecha wyjaśniona konkretnie, np. wysokie opady lub duże spadki rzek
- **geografia/2024-grudzien/30#2** wzór: szybki rozwój gospodarek wschodzących
  - AI: szybki rozwój gospodarczy krajów wschodzących (Chiny, Indie); wolniejszy wzrost PKB krajów G7; przeniesienie produkcji do krajów wschodzących
- **geografia/2023-maj/27#2** wzór: wyjaśnienie wpływu czynnika na edukację
  - AI: wyjaśnienie, w jaki sposób wojny ograniczają dostęp do edukacji (np. zniszczenie szkół, zagrożenie bezpieczeństwa uczniów, brak nauczycieli, migracje i przerwanie nauki)
- **geografia/2026-styczen/24#2** wzór: Australia: suchy klimat → przewaga pastwisk
  - AI: Australia: suchy klimat jako przyczyna dominacji pastwisk; Australia: wypas owiec na pastwiskach; Australia: uprawy ograniczone do południowego wschodu kraju
- **historia/2025-maj/4#2** wzór: B – benedyktyni
  - AI: B: benedyktyni (zamiast cystersów)
- **historia/2025-maj/4#3** wzór: A – franciszkanie; B – benedyktyni
  - AI: A: franciszkanie (uczeń podał dominikanie); B: benedyktyni (uczeń podał cystersi)
- **historia/2026-czerwiec/7#2** wzór: uzasadnienie cechą stylu (ostrołuki, witraże)
  - AI: Uzasadnienie cechą z tekstu/opisu, np. ostrołukowe okna wypełnione witrażami
- **historia/2026-maj/18.2#3** wzór: dokument dotyczy konferencji poczdamskiej
  - AI: Dokument pochodzi z konferencji poczdamskiej (1945), a nie z Jałty.
- **historia/2026-maj/18.2#2** wzór: uzasadnienie: Wersal 1919 vs Poczdam 1945
  - AI: wskazanie traktatu z znaczka: traktat wersalski (1919); wskazanie, czego dotyczy dokument: postanowienia konferencji poczdamskiej (1945), np. granica na Odrze, Gdańsk, Prusy Wschodnie
- **historia/2024-maj/24#2** wzór: mapa: Czechosłowacja 1968, tekst: Węgry 1956
  - AI: Poprawne rozstrzygnięcie: wydarzenia nie są te same.; Uzasadnienie odwołujące się do źródeł: mapa pokazuje inwazję na Czechosłowację w 1968 r., a tekst dotyczy Węgier w 1956 r. (Nagy, wystąpienie z Układu Warszawskiego).
- **historia/2023-maj/7#3** wzór: widoczne cechy obu stylów
  - AI: cecha stylu gotyckiego (np. ostrołukowe okna, przypory, strzelistość); cecha stylu renesansowego (np. okna półkoliste lub prostokątne, równowaga poziomu i pionu, wieża z hełmem)
- **historia/2024-grudzien/5.1#2** wzór: ekskomunika Henryka IV i Canossa
  - AI: wskazanie treści dokumentu: Dictatus papae i wyższości papieża nad cesarzem; wskazanie reakcji Henryka IV i jego ekskomuniki; wskazanie upokorzenia w Canossie (1077) jako skutku
- **historia/2023-maj/7#2** wzór: drugi styl: renesans z cechą
  - AI: Drugi styl architektoniczny: renesans (klucz) — barok nie odpowiada wzorcowi, a w polecenie wymagało dwóch stylów z kluczem.; Cecha drugiego stylu zgodna z kluczem, np. okna półkoliste lub prostokątne, równowaga poziomu i pionu albo wieża z hełmem.
- **historia/2025-czerwiec/23#2** wzór: nawiązanie do WRON i stanu wojennego
  - AI: wskazania, że wrona nawiązuje do WRON (Wojskowej Rady Ocalenia Narodowego); odniesienia do gen. Jaruzelskiego i stanu wojennego z 13 XII 1981 r.; uzasadnienia opartego na treści źródła
- **historia/2026-maj/22#2** wzór: Polska odrzuciła udział pod presją ZSRS
  - AI: odwołanie do wykresu (np. obecność Chin, Filipin, Etiopii); informacja, że Polska i Czechosłowacja odrzuciły plan pod presją ZSRS; wskazanie, że plan dotyczył Europy, a kraje na wykresie leżą poza nią
- **historia/2025-maj/21.2#2** wzór: COP (źródło 1) – lata 30., okres sanacji
  - AI: Poprawne rozstrzygnięcie: Źródło 1 dotyczy COP, rozpoczętego w latach 30. za rządów sanacji.; Uzasadnienie odwołujące się do treści źródeł (np. datowanie budowy w latach 30.).
- **historia/2024-grudzien/4#2** wzór: oba – Bolesław Chrobry
  - AI: Poprawne rozstrzygnięcie, że oba źródła dotyczą Bolesława Chrobrego; Uzasadnienie odwołujące się do treści źródeł (np. syn poganina i chrześcijanki na napisie nagrobnym; zjazd gnieźnieński i korona nałożona przez Ottona III w źródle 2)
- **historia/2026-czerwiec/26#2** wzór: różnica w ocenie powstania
  - AI: Różnica między opiniami: Bartoszewski podkreśla znaczenie powstania dla idei niepodległości, a Danysz ocenia powstanie krytycznie.
- **historia/2026-czerwiec/22#2** wzór: argument dotyczący obu fragmentów (Lublin i Piłsudski; abdykacja Wilhelma II i rewolucja w Niemczech)
  - AI: Argument o abdykacji Wilhelma II lub rewolucji w Niemczech (9 XI 1918) jako dowód na listopad 1918 r.; Argument o powrocie Piłsudskiego do Warszawy (10 XI 1918) lub utworzeniu Rządu Tymczasowego w Lublinie, odniesiony do konkretnej daty; Wyjaśnienie, dlaczego te wydarzenia wskazują na listopad 1918 r.
- **biologia/b-genetyka-21/2#3** wzór: rodzice, z których powstają wyłącznie osobniki R_P_ (np. RRpp × rrPP)
  - AI: Genotypy rodziców dające wyłącznie potomstwo R_P_, np. RRpp × rrPP (z klucza) lub RRPP × RRPP.; Uzasadnienie, że wszystkie potomki muszą mieć allele R i P.
- **biologia/b-genetyka-21/2#4** wzór: rodzice dający tylko grzebień orzechowy (np. RRpp × rrPP)
  - AI: Brak rodziców, których potomstwo ma genotyp R_P_ (np. obaj rodzice z allelem R i P w różnych kombinacjach).; Wskazany przykład nie prowadzi do wyłącznie orzechowych potomków.
- **biologia/b-ewolucja-ekologia-44/1#3** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: Nazwa właściwego ubarwienia: ubarwienie ostrzegawcze (aposematyzm).
- **biologia/b-ewolucja-ekologia-44/1#4** wzór: ubarwienie ostrzegawcze (aposematyzm)
  - AI: ubarwienie ostrzegawcze (aposematyzm)
- **biologia/b-fizjologia-49/1#3** wzór: skutek: mutacje w genach kontrolujących podziały prowadzą do niekontrolowanych podziałów
  - AI: nienaprawione mutacje w genach kontrolujących podziały komórek; niekontrolowane podziały melanocytów lub komórek skóry jako skutek
- **biologia/b-fizjologia-49/1#4** wzór: uszkodzenie DNA; niekontrolowane podziały komórek
  - AI: uszkodzenie DNA przez promieniowanie UV (np. dimery tyminy); nienaprawione mutacje w genach kontrolujących podziały komórek; niekontrolowane podziały melanocytów prowadzące do nowotworu
- **biologia/b-biochemia-29/1#3** wzór: wniosek: nie, bo za mało lizyny (27 < 45 mg/g)
  - AI: Wskazania, że lizyna (27 mg/g) jest poniżej zapotrzebowania (45 mg/g); Poprawnego rozstrzygnięcia: białko pszenicy nie jest pełnowartościowe
- **biologia/b-biochemia-29/1#4** wzór: wskazanie lizyny i wartości z tabeli (27 wobec 45 mg/g)
  - AI: wskazanie aminokwasu ograniczającego – lizyny; porównanie zawartości lizyny w pszenicy (27 mg/g) z zapotrzebowaniem (45 mg/g)
- **biologia/b-genetyka-37/1#2** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet zrekombinowanych Ab i aB: po 10% (uczeń podał 25%).
- **biologia/b-genetyka-37/1#3** wzór: zrekombinowane Ab i aB – po 10%
  - AI: Poprawna częstość gamet rekombinowanych Ab i aB: po 10% (razem 20%).
- **biologia/b-genetyka-37/1#4** wzór: rodzicielskie AB i ab – po 40%; zrekombinowane Ab i aB – po 10%
  - AI: Częstość gamet rodzicielskich AB i ab: po 40%; Częstość gamet zrekombinowanych Ab i aB: po 10%
- **biologia/b-genetyka-37/1#5** wzór: gamety zrekombinowane Ab i aB po 10%; częstość 40%
  - AI: gamety zrekombinowane Ab i aB; poprawna częstość gamet rodzicielskich AB i ab (po 40%)
- **biologia/b-ewolucja-ekologia-51/1#3** wzór: widelnice wymagają czystej, natlenionej wody; rurecznik toleruje zanieczyszczenia
  - AI: uzasadnienie: widelnice (stenobionty) wymagają czystej, natlenionej wody; wskazanie, że rurecznik jest organizmem tolerującym zanieczyszczenia, a jego pojawienie się potwierdza skażenie
- **biologia/b-ewolucja-ekologia-51/1#4** wzór: wniosek: woda jest zanieczyszczona; rurecznik toleruje zanieczyszczenia
  - AI: wniosek, że pojawienie się skąposzczetów (rureczników), tolerujących zanieczyszczenia, świadczy o zanieczyszczeniu wody; powiązanie zmiany składu z wpływem fermy (np. ściekami)
- **biologia/b-ewolucja-ekologia-51/1#5** wzór: zanieczyszczenie wody jako przyczyna zmiany składu
  - AI: Wniosek, że zmiana składu świadczy o zanieczyszczeniu wody (np. ściekami z fermy).; Informacja, że widelnice są stenobiontami wymagającymi czystej, natlenionej wody, a rurecznik toleruje zanieczyszczenia.
- **biologia/b-fizjologia-58/1#4** wzór: brak podatnych osób – wirus nie może się szerzyć
  - AI: wyjaśnienie, że prawie wszyscy w otoczeniu są odporni (zaszczepieni); wniosek, że wirus nie ma jak się szerzyć (brak podatnych osób)
- **biologia/b-fizjologia-58/1#5** wzór: brak krążenia wirusa gdy prawie wszyscy są odporni
  - AI: wyjaśnienia, że przy wysokim odsetku zaszczepionych wirus nie ma możliwości szerzenia się (brak podatnych osób w otoczeniu); wskazania, że niemowlęta mają wtedy małą szansę kontaktu z zakażonym
- **biologia/b-fizjologia-58/1#3** wzór: niemowlęta mają małą szansę kontaktu z zakażonym
  - AI: Wyjaśnienia, że niemowlęta są chronione, bo w ich otoczeniu jest mało osób podatnych na zakażenie, a więc mała szansa kontaktu z wirusem.
- **biologia/b-biochemia-06/1#3** wzór: Trommer: 1 – ujemny, 3 – dodatni
  - AI: Próba Trommera w probówce 1 powinna być ujemna (glukoza nie występuje, skrobia nie redukuje odczynnika).; Próba Trommera w probówce 3 powinna być dodatnia (ślina rozłożyła skrobię do cukrów redukujących, np. maltozy).
- **biologia/b-biochemia-06/1#5** wzór: oba wyniki prób
  - AI: Lugol: probówka 1 powinna być dodatnia (granatowe zabarwienie), a nie ujemna; Lugol: probówka 2 powinna być ujemna, a nie dodatnia; Trommer: probówka 1 powinna być ujemna, a nie dodatnia; Trommer: probówki 2 i 3 powinny być dodatnie, a nie ujemne
- **biologia/b-biochemia-06/1#4** wzór: Lugol: 1 – dodatni, 2 i 3 – ujemny
  - AI: Lugol w probówce 1 powinien być dodatni (granatowe zabarwienie skrobi); Lugol w probówce 2 powinien być ujemny (brak zabarwienia przy glukozie); Lugol w probówce 3 powinien być ujemny lub słabszy (hydroliza skrobi przez ślinę)
- **biologia/2025-czerwiec/19.2#2** wzór: prawdopodobieństwo czekoladowego marmurkowego szczenięcia – 25%
  - AI: zapis krzyżówki, np. gamety samicy bM, bm i samca Bm, bm lub tabela Punnetta; wynik liczbowy: prawdopodobieństwo 25% (1/4) dla bbMm
- **biologia/2025-czerwiec/19.2#3** wzór: genotypy rodziców; krzyżówka
  - AI: genotypy rodziców: samica bbMm, samiec Bbmm; gamety rodziców: samica bM, bm; samiec Bm, bm; krzyżówka/potomstwo: BbMm, Bbmm, bbMm, bbmm, wskazanie bbMm jako czekoladowego marmurkowego
- **biologia/2025-czerwiec/19.2#4** wzór: genotypy: samica bbMm, samiec Bbmm; 25%
  - AI: Poprawny genotyp samicy: bbMm (czekoladowa to bb, marmurkowa to M_).; Poprawny wynik: 25% czekoladowych marmurkowych szczeniąt (bbMm), a nie 50%.; Zapis krzyżówki z gametami (bM, bm × Bm, bm) i tabelą Punnetta.
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: Wykładniki reakcji cząstkowych: rząd 2 względem NO oraz rząd 1 względem O₂ (v = k·[NO]²·[O₂]).; Obliczenie stałej szybkości k z uwzględnieniem metody.; Wynik k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z poprawną jednostką.
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: Wartości v dla c(NO) = 0,056 M (v = 1,10) i c(NO) = 0,034 M (v ≈ 0,40) z wykresu; Poprawny wykładnik przy [NO]: 2 (wzór v = k·[NO]²·[O₂]); Poprawna wartość k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z jednostką; Wykazanie metody obliczenia k z odczytanych danych
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: jednostka stałej szybkości k: dm⁶·mol⁻²·s⁻¹
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: Wyjaśnienia, dlaczego wyżyna z głębokimi dolinami i opady monsunowe sprzyjają budowie tamy (np. wąskie doliny to dogodne miejsce na zaporę, a opady zapewniają wodę do napełniania zbiornika); Wykazania, że szybkie napełnianie zbiornika zmniejsza przepływ Nilu, co ogranicza wodę do nawadniania w Egipcie i dla Asuanu; Wzmianki o źródłach rzek jako trzecim atucie (klucz podaje go jako element punktowany)
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: Atut 1: wyżyna z głębokimi dolinami (ukształtowanie terenu sprzyjające budowie tamy); Atut 2: źródła rzek i duże opady monsunowe (duży zasób wody)
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: Atut: wyżyna z głębokimi dolinami; Atut: źródła rzek i duże opady monsunowe; Wyjaśnienie: szybkie napełnianie zmniejsza przepływ Nilu, brak wody do nawadniania i dla Asuanu
- **chemia/b-redoks-03/1#4** wzór: SEM = 0,44 V
  - AI: Poprawna wartość SEM: 0,44 V
- **chemia/b-redoks-03/1#3** wzór: SEM = 0,44 V (E° katody − E° anody)
  - AI: Poprawna wartość SEM to +0,44 V (dodatnia)
- **chemia/b-nieorganiczne-14/1#4** wzór: kierunek zmiany: z −III na +II
  - AI: poprawny kierunek zmiany: z −III (NH₃) na +II (NO)
- **chemia/b-nieorganiczne-14/1#3** wzór: z −III na +II
  - AI: Poprawny stopień utlenienia azotu w produkcie pierwszego etapu: +II (w NO).
- **chemia/b-roztwory-wodne-19/1#3** wzór: zapis jonowy
  - AI: zapis reakcji w formie jonowej (rozpisanie mocnych elektrolitów na jony); jony Ba²⁺, 2OH⁻, 2H⁺ i SO₄²⁻ po stronie substratów
- **chemia/b-roztwory-wodne-19/1#4** wzór: współczynniki 2OH⁻, 2H⁺, 2H₂O
  - AI: współczynnik 2 przed OH⁻ po stronie substratów; współczynnik 2 przed H⁺ po stronie substratów; współczynnik 2 przed H₂O po stronie produktów
- **chemia/b-umiejetnosci-03/1#3** wzór: poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
  - AI: poprawny zapis reakcji: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
- **chemia/b-umiejetnosci-03/1#4** wzór: CaCO₃ nie rozpisuje się na jony (trudno rozpuszczalny)
  - AI: Wskazanie, że CaCO₃ jest trudno rozpuszczalny i nie należy go rozpisywać na jony; Poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Obliczenie liczby moli etynu z objętości (22,4 dm³ = 1 mol); Wyznaczenie z równania CaC₂ + 2H₂O → C₂H₂ + Ca(OH)₂ liczby moli CaC₂ i jego masy (1 mol · 64 g/mol = 64 g); Obliczenie zawartości procentowej: 64 g / 80 g · 100% = 80%
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny wynik procentowy zawartości CaC₂: 80% (zamiast 8%).
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: Obliczenie liczby moli etynu z objętości molowej (1 mol).; Wyznaczenie masy CaC₂ z proporcji reakcji (64 g).; Poprawna zawartość procentowa CaC₂ w karbidzie (80%).
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Wartość Ka = 2·10⁻⁵ wraz z jednostką (mol/dm³) lub zapis Ka = 10^(−4,7)
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: pKa = 4,7 (zamiast 5,3); Ka = 2·10⁻⁵ (zamiast 5·10⁻⁶)
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: pKa = 4,7 (podano 5); Ka = 2·10⁻⁵ (podano 10⁻⁵)
- **chemia/b-roztwory-wodne-42/1#4** wzór: I – kwasowy; II – zasadowy; uzasadnienie hydrolizą
  - AI: odczyn kwasowy roztworu I wraz z uzasadnieniem (hydroliza jonów NH4+); odczyn zasadowy roztworu II wraz z uzasadnieniem (hydroliza jonów CH3COO-)
- **chemia/b-roztwory-wodne-42/1#3** wzór: uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)
  - AI: Uzasadnienie odczynu roztworu I: hydroliza kationu NH₄⁺ (słaba zasada NH₃ z mocnym kwasem HCl) daje jony H₃O⁺.; Uzasadnienie odczynu roztworu II: hydroliza anionu CH₃COO⁻ (słaby kwas z mocną zasadą NaOH) daje jony OH⁻.
- **chemia/b-roztwory-wodne-42/1#5** wzór: odczyn każdego roztworu; uzasadnienie dla I i II
  - AI: odczyn roztworu I (kwasowy) z uzasadnieniem: hydroliza kationu NH₄⁺; odczyn roztworu II (zasadowy) z uzasadnieniem: hydroliza anionu CH₃COO⁻; odczyn roztworu III (obojętny) – choć nie była wymagana w zasadach, warto ją podać
- **chemia/b-wiazania-02/1#3** wzór: trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa
  - AI: Wyjaśnienia trendu temperatur wrzenia od H₂S do H₂Te (rosnąca masa i rozmiar cząsteczek, silniejsze oddziaływania van der Waalsa).
- **chemia/b-wiazania-02/1#4** wzór: anomalia wody: wiązania wodorowe
  - AI: Wyjaśnienie anomalii wody przez wiązania wodorowe (silnie elektroujemny O)
- **chemia/b-wiazania-02/1#5** wzór: wiązania wodorowe; rosnące oddziaływania van der Waalsa
  - AI: Anomalia wody wynika z wiązań wodorowych, powstających dzięki silnie elektroujemnemu tlenowi.; Trend H₂S → H₂Te wynika ze wzrostu masy i rozmiaru cząsteczek, czyli silniejszych oddziaływań van der Waalsa.; Błędne twierdzenie: stan skupienia i masa cząsteczkowa nie są przyczyną anomalii wody.
- **geografia/b-przemysl-26/2#3** wzór: ok. 18% (30 TWh z 165 TWh)
  - AI: Poprawne przeliczenie 30 000 GWh na 30 TWh przed porównaniem z produkcją 165 TWh; Poprawny wynik końcowy: około 18%
- **geografia/b-przemysl-26/2#4** wzór: ok. 18%
  - AI: Poprawny wynik: ok. 18% (30 TWh / 165 TWh)
- **geografia/b-ludnosc-20/1#3** wzór: A – 70 lat, B – 20 lat
  - AI: Poprawny czas podwojenia dla kraju A: ok. 70 lat; Poprawny czas podwojenia dla kraju B: ok. 20 lat
- **geografia/b-ludnosc-20/1#4** wzór: B – 20 lat
  - AI: Poprawny czas podwojenia ludności kraju B: 20 lat (70 : 3,5).
- **geografia/b-mapa-83/2#4** wzór: przykład analizy strefy wpływu (np. hałas)
  - AI: przykład zastosowania analizy bufora w kontekście drogi; wskazanie, co jest zliczane lub oceniane w strefie buforu (np. budynki lub obszary chronione)
- **geografia/b-mapa-83/2#3** wzór: konkretny przykład zastosowania bufora
  - AI: konkretny przykład zastosowania analizy buforowej; wskazanie, co zliczamy lub analizujemy w buforze (np. budynki, obszary chronione)
- **geografia/b-ludnosc-01/3#4** wzór: uwzględnienie emigracji i ubytku naturalnego
  - AI: saldo migracji (+30 tys.) z uwzględnieniem emigracji; ubytek naturalny (−20 tys.) i ich porównanie
- **geografia/b-ludnosc-01/3#3** wzór: saldo migracji +30 tys. przewyższa ubytek naturalny −20 tys.
  - AI: Rozstrzygnięcie: liczba ludności wzrosła (tak).; Uwzględnienie salda migracji (+30 tys.) obok salda naturalnego (−20 tys.).
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: Poprawna jednostka wyniku: metry (ok. 73 m), a nie centymetry
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: Poprawna metoda: wysokość = objętość lądolodu / powierzchnia oceanów; Poprawny wynik ok. 73 m (26,5 mln km³ / 361 mln km² ≈ 0,073 km)
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Wzór lub metoda: podział objętości lądolodu przez powierzchnię oceanów; Przeliczenie wyniku z km na m i zaokrąglenie do 1 m
- **geografia/b-czlowiek-02/2#3** wzór: druga przyczyna: programy zwiększania lesistości, ochrona lasów
  - AI: Druga poprawna przyczyna, np. programy zwiększania lesistości, ochrona lasów lub spadek powierzchni upraw rolnych.
- **geografia/b-czlowiek-02/2#4** wzór: dwie przyczyny wzrostu lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości; ochrona lasów; spadek powierzchni upraw
- **geografia/b-czlowiek-02/2#5** wzór: zalesianie gruntów porolnych; programy zwiększania lesistości
  - AI: zalesianie słabych gruntów porolnych; programy zwiększania lesistości; ochrona lasów; spadek powierzchni upraw
- **geografia/b-atmosfera-32/2#3** wzór: Londyn – Prąd Północnoatlantycki, wiatry zachodnie
  - AI: Bliskość Atlantyku i wpływ ciepłego Prądu Północnoatlantyckiego na Londyn; Wiatry zachodnie przynoszące łagodne powietrze oceaniczne do Londynu
- **geografia/b-atmosfera-32/2#2** wzór: Moskwa – wpływ mas kontynentalnych / wyż azjatycki
  - AI: wiatry zachodnie przenoszące łagodne powietrze oceaniczne nad Londyn; położenie Moskwy w głębi kontynentu i wpływ mroźnych mas powietrza kontynentalnego (wyż azjatycki)
- **geografia/b-atmosfera-32/2#4** wzór: wpływ Atlantyku i prądu; wpływ kontynentu na Moskwę
  - AI: wpływ ciepłego Prądu Północnoatlantyckiego na Londyn; łagodne wiatry zachodnie niosące powietrze oceaniczne; położenie Moskwy w głębi kontynentu i wpływ mroźnych mas kontynentalnych (wyż azjatycki)
- **geografia/b-atmosfera-32/2#5** wzór: oba elementy: wpływ oceaniczny i kontynentalny
  - AI: wpływ ciepłego Prądu Północnoatlantyckiego na Londyn; wpływ wiatrów zachodnich niosących łagodne powietrze oceaniczne; położenie Moskwy w głębi kontynentu; wpływ mroźnych mas powietrza kontynentalnego (wyż azjatycki)
- **geografia/b-hydrosfera-18/2#2** wzór: w suchym klimacie parowanie przewyższa dopływ
  - AI: Wyjaśnienia, że w suchym klimacie parowanie przewyższa dopływ wody, więc jezioro wysycha
- **geografia/b-hydrosfera-18/2#3** wzór: pobór wody z rzek do nawadniania
  - AI: Pobieranie wody z zasilających rzek (Amu-darii i Syr-darii) do nawadniania pól bawełny
- **geografia/b-hydrosfera-18/2#4** wzór: nawadnianie z rzek Amu-darii i Syr-darii; parowanie większe niż dopływ
  - AI: Pobieranie wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny (przyczyna główna).; Wyjaśnienie, że w suchym klimacie parowanie przewyższa dopływ wody, co prowadzi do wysychania jeziora.
- **geografia/b-hydrosfera-18/2#5** wzór: nawadnianie pól; parowanie większe niż dopływ
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny; parowanie przewyższające dopływ wody w suchym klimacie
- **historia/h-xix-wiek-45/2#3** wzór: Królestwo Polskie (Kongresowe)
  - AI: Poprawna nazwa: Królestwo Polskie (Kongresowe).
- **historia/h-xix-wiek-45/2#4** wzór: Królestwo Polskie (Kongresowe)
  - AI: Królestwo Polskie (Kongresowe)
- **historia/h-polska-po-1945-06/1#3** wzór: uzasadnienie odwołujące się do tekstu (zabójstwo w 1984 r. przez SB)
  - AI: uzasadnienie odwołujące się do tekstu; wskazanie porwania i zamordowania ks. Popiełuszki przez funkcjonariuszy SB w październiku 1984 r.; wniosek, że przemoc trwała po stanie wojennym
- **historia/h-xix-wiek-57/1#3** wzór: B – Matejko; C – Sienkiewicz
  - AI: B – Jan Matejko (uczeń podał Sienkiewicza); C – Henryk Sienkiewicz (uczeń podał Matejkę)
- **historia/h-polska-po-1945-06/1#4** wzór: nie – przemoc trwała (zabójstwo w 1984 r.)
  - AI: Poprawne rozstrzygnięcie: aparat bezpieczeństwa nie zaprzestał przemocy.; Odwołanie do tekstu: porwanie i zamordowanie ks. Popiełuszki przez funkcjonariuszy SB w październiku 1984 r., czyli po zniesieniu stanu wojennego.
- **historia/h-xix-wiek-57/1#4** wzór: A – Chopin; B – Matejko
  - AI: A – powinno być Fryderyk Chopin, a nie Jan Matejko; B – powinno być Jan Matejko, a nie Fryderyk Chopin
- **historia/h-starozytnosc-26/1#3** wzór: wyjaśnienie, jak zasada działa we współczesnym prawie
  - AI: wyjaśnienie, na czym polega zasada nemo iudex in causa sua; wskazanie, jak zasada działa dziś, np. obowiązek wyłączenia sędziego ze sprawy z powodu stronniczości lub pokrewieństwa
- **historia/h-starozytnosc-59/1#3** wzór: trybuni ludowi
  - AI: obrońcy plebejuszy: trybuni ludowi (zamiast edylów)
- **historia/h-starozytnosc-26/1#4** wzór: poprawne wyjaśnienie zasady
  - AI: wybór zasady zgodnej z kluczem (B lub C); poprawne wyjaśnienie znaczenia zasady; omówienie obowiązywania zasady we współczesnym prawie
- **historia/h-starozytnosc-59/1#5** wzór: konsulowie; senat; trybuni ludowi
  - AI: konsulowie (zamiast królowie); senat (zamiast rada starszych); trybuni ludowi (zamiast cenzorzy)
- **historia/h-starozytnosc-59/1#4** wzór: senat
  - AI: rada: senat (podano zgromadzenie ludowe, które jest błędną odpowiedzią)
- **historia/h-xviii-wiek-06/2#3** wzór: druga wewnętrzna przyczyna (np. prywata magnatów, słaba armia)
  - AI: Druga przyczyna wewnętrzna, np. mała armia i słaby skarb, prywata magnatów lub zdrada (konfederacja targowicka).
- **historia/h-xviii-wiek-06/2#4** wzór: druga przyczyna wewnętrzna (atak Rosji jest zewnętrzny)
  - AI: Druga wewnętrzna przyczyna, np. słabość władzy centralnej (anarchia), mała armia i skarb, prywata magnatów lub zdrada (Targowica).
- **historia/h-xviii-wiek-06/2#5** wzór: dwie przyczyny wewnętrzne
  - AI: wewnętrzna przyczyna: liberum veto i słabość władzy (anarchia); wewnętrzna przyczyna: mała armia i skarb, prywata magnatów lub zdrada (Targowica)
- **historia/h-ii-wojna-28/1#4** wzór: C – Antonina i Jan Żabińscy
  - AI: C – Antonina i Jan Żabińscy
- **historia/h-ii-wojna-28/1#5** wzór: A – Sendlerowa; B – Ulmowie; C – Żabińscy
  - AI: A – Irena Sendlerowa; B – Ulmowie; C – Antonina i Jan Żabińscy
- **historia/h-ii-wojna-28/1#3** wzór: C – Antonina i Jan Żabińscy
  - AI: C: Antonina i Jan Żabińscy (dyrektorzy warszawskiego zoo)
- **historia/h-sredniowiecze-79/2#2** wzór: argument przeciw
  - AI: argument przeciw tezie, np. że Polska nie zyskała ziem, angażowała siły w cudze sprawy lub że trony szybko przejęli Habsburgowie
- **historia/h-sredniowiecze-79/2#3** wzór: argument za
  - AI: Argument za tezą: prestiż dynastii i wpływy Jagiellonów w Europie Środkowej
- **historia/h-sredniowiecze-79/2#4** wzór: konkretny argument za; konkretny argument przeciw
  - AI: argument za: prestiż dynastii lub wpływy w Europie Środkowej; argument przeciw: brak zysku terytorialnego, angażowanie sił w cudze sprawy lub szybkie przejęcie tronów przez Habsburgów
- **wos/t034/3#3** wzór: drugie kryterium (np. gospodarność, celowość, rzetelność)
  - AI: Drugie kryterium kontroli NIK (np. gospodarność, celowość lub rzetelność)
- **historia/h-sredniowiecze-79/2#5** wzór: poprawny argument za; poprawny argument przeciw
  - AI: Argument za: prestiż dynastii i wpływy w Europie Środkowej; Argument przeciw: Polska nie zyskała ziem; Argument przeciw: angażowanie sił w cudze sprawy lub utrata tronów czeskiego i węgierskiego na rzecz Habsburgów
- **wos/t034/3#4** wzór: dwa kryteria: legalność, gospodarność, celowość, rzetelność
  - AI: legalność; gospodarność; celowość; rzetelność
- **wos/u2-109/1#3** wzór: uzasadnienie: prawa traci tylko osoba z orzeczeniem sądu
  - AI: Uzasadnienie, że sam pobyt w więzieniu nie odbiera prawa wybierania; Odwołanie do art. 62 ust. 2 Konstytucji: prawo wybierania tracą wyłącznie osoby, wobec których sąd orzekł pozbawienie praw publicznych lub wyborczych albo ubezwłasnowolnienie
- **wos/u2-109/1#4** wzór: tak – prawa nie traci się samym pobytem w więzieniu
  - AI: Poprawne rozstrzygnięcie: osoba odbywająca karę pozbawienia wolności może głosować, jeśli nie ma orzeczonego pozbawienia praw publicznych lub wyborczych.; Odwołanie do art. 62 ust. 2 Konstytucji wskazującego, że prawo wybierania odbiera wyłącznie prawomocne orzeczenie sądu.
- **wos/m203/1#3** wzór: A – G7; B – G20
  - AI: A – powinno być G7, a nie G20; B – powinno być G20, a nie G7
- **wos/m203/1#4** wzór: A – G7; C – BRICS
  - AI: A – G7 (podano BRICS); C – BRICS (podano G7)
- **wos/o2-15/2#3** wzór: znaczenie dla społeczeństwa obywatelskiego (kapitał społeczny, samodzielność obywateli)
  - AI: wyjaśnienie znaczenia dla społeczeństwa obywatelskiego; odwołanie do materiału (wolontariat w schronisku prowadzonym przez fundację); odwołanie do wiedzy, np. kapitału społecznego lub zaufania społecznego
- **wos/o2-15/2#4** wzór: znaczenie dla społeczeństwa obywatelskiego
  - AI: wyjaśnienie znaczenia aktywności dla społeczeństwa obywatelskiego (np. wzmacnianie więzi i zaufania, kapitał społeczny); odwołanie do działania bez wynagrodzenia jako formy aktywności obywatelskiej; wzmianka o samodzielnym rozwiązywaniu problemów wspólnoty lub współpracy
- **wos/p002/1#3** wzór: obliczenia (ilorazy d’Hondta)
  - AI: Zapisane ilorazy d'Hondta dla każdego komitetu (np. A: 42 000, 21 000, 14 000, 10 500 itd.); Wybór pięciu najwyższych ilorazów i przypisanie ich komitetom
- **wos/p002/1#4** wzór: A – 2, B – 2, C – 1, D – 0
  - AI: Poprawny podział: A – 2, B – 2, C – 1, D – 0.; Zapisane ilorazy d'Hondta dla każdego komitetu (np. A: 42 000, 21 000, 14 000...).; Wybór pięciu najwyższych ilorazów jako podstawa przydziału mandatów.
- **wos/p002/1#5** wzór: obliczenia; podział mandatów
  - AI: Obliczenia ilorazów d'Hondta dla poszczególnych komitetów; Wskazanie pięciu najwyższych ilorazów; Liczba mandatów dla komitetów A, B, C i D
- **wos/t002/2#2** wzór: negatywny skutek: wzrost bezrobocia
  - AI: negatywny skutek reform: gwałtowny wzrost bezrobocia (z 6,5% w 1990 do ponad 16% w 1993 r.); przyczyna wzrostu bezrobocia, np. likwidacja nierentownych zakładów i PGR
- **wos/t002/2#3** wzór: pozytywny skutek: spadek inflacji
  - AI: Pozytywny skutek reform: szybki spadek inflacji z 586% w 1990 r. do ok. 35% w 1993 r. (stabilizacja gospodarki).
- **wos/t002/2#4** wzór: pozytywny – spadek inflacji; negatywny – wzrost bezrobocia
  - AI: Pozytywny skutek: szybki spadek inflacji z kilkuset procent do ok. 35% (stabilizacja gospodarki i pieniądza).; Negatywny skutek: gwałtowny wzrost bezrobocia do ponad 16% wskutek likwidacji nierentownych zakładów i PGR.
- **wos/t002/2#5** wzór: spadek inflacji; wzrost bezrobocia
  - AI: skutek pozytywny: szybki spadek inflacji z kilkuset procent do ok. 35% (stabilizacja gospodarki i pieniądza); skutek negatywny: gwałtowny wzrost bezrobocia do ponad 16% w 1993 r. (likwidacja nierentownych zakładów i PGR); odwołanie do danych z wykresów
- **wos/u002/1#2** wzór: różnica w większości potrzebnej do odwołania rządu
  - AI: Różnica dotycząca wymaganej większości głosów: w Polsce bezwzględna większość ustawowej liczby posłów (231), w Q zwykła większość.
- **wos/u002/1#3** wzór: różnica: konstruktywne wotum nieufności w Polsce
  - AI: Brak drugiej różnicy: w Polsce wniosek o wotum nieufności musi wskazać kandydata na Prezesa RM (wotum konstruktywne), a w Q nie trzeba wskazywać następcy.
- **wos/u002/1#4** wzór: dwie różnice: konstruktywność wotum, wymagana większość
  - AI: Poprawna różnica: w Polsce wotum nieufności musi wskazywać kandydata na Prezesa Rady Ministrów (konstruktywne wotum), a w Q nie trzeba wskazywać następcy.; Poprawna różnica: w Polsce wymagana jest bezwzględna większość ustawowej liczby posłów (co najmniej 231 głosów), a w Q wystarcza zwykła większość.; Błędne stwierdzenie, że rząd w Q odwołuje prezydent – zgodnie z materiałem odwołuje go parlament.
- **wos/u002/1#5** wzór: dwie konkretne różnice w zasadach odwołania rządu
  - AI: różnica w charakterze wotum nieufności (w Polsce konstruktywne, wskazanie następcy; w Q bez wskazania następcy); różnica w wymaganej większości (w Polsce większość ustawowej liczby posłów; w Q zwykła większość)
- **wos/g004/3#4** wzór: działanie z zakresu rynku pracy
  - AI: Działanie dotyczące rynku pracy (np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa kobiet i seniorów, polityka migracyjna)
- **wos/g004/3#3** wzór: działanie z zakresu polityki rodzinnej
  - AI: działanie z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie, programy mieszkaniowe)
- **wos/g004/3#5** wzór: działanie dotyczące rynku pracy; działanie dotyczące polityki rodzinnej
  - AI: działanie dotyczące rynku pracy (np. zachęty do dłuższej aktywności zawodowej, aktywizacja zawodowa kobiet i seniorów, migracja zarobkowa); działanie z zakresu polityki rodzinnej (np. świadczenia na dzieci, dostępność żłobków, ulgi podatkowe, urlopy rodzicielskie)
- **biologia/2025-czerwiec/22.1#3** wzór: trzy powiązania: milin, orlik i wywilżna → koliberek
  - AI: milin amerykański → koliberek; orlik kanadyjski → koliberek; wywilżna → koliberek
- **biologia/2025-czerwiec/22.1#4** wzór: kierunek zależności pokarmowych (do koliberka, potem do kota)
  - AI: Poprawny kierunek strzałek: milin amerykański, orlik kanadyjski i wywilżna → koliberek → kot domowy.
- **biologia/2026-czerwiec/5.1#4** wzór: zależność od dawki – efekt może być dodatni lub ujemny
  - AI: Informacja, że wpływ światła czerwonego (660 nm) zależy od dawki; Stwierdzenie, że suchą masę siewek soi może zarówno zwiększać, jak i zmniejszać
- **biologia/2026-czerwiec/5.1#3** wzór: czerwone światło 660 nm, sucha masa siewek soi, zależność od dawki
  - AI: wskazanie czerwonego światła (660 nm) jako czynnika doświadczalnego; informacja, że wpływ zależy od dawki; informacja, że może zwiększać lub zmniejszać suchą masę siewek soi
- **biologia/2023-maj/5.4#2** wzór: związek z brakiem PS II (brak fotolizy wody, brak O₂)
  - AI: Brak wyjaśnienia, że w komórkach pochwy okołowiązkowej nie ma PS II, więc nie zachodzi fotoliza wody i nie powstaje tlen.; Brak wskazania, że tlen konkuruje z CO₂ o miejsce aktywne RuBisCO.
- **biologia/2023-maj/5.4#4** wzór: oba związki: wysokie stężenie CO₂ w pochwie; brak tlenu z fotolizy
  - AI: wyjaśnienie, że wstępne wiązanie CO₂ i jego uwalnianie w pochwie okołowiązkowej zwiększa tam stężenie CO₂ dla RuBisCO; wyjaśnienie, że brak PS II w pochwie okołowiązkowej oznacza brak fotolizy wody i brak powstawania O₂, który konkurowałby z CO₂ o RuBisCO
- **biologia/2023-maj/5.4#3** wzór: brak fotolizy wody i tlenu w komórkach pochwy
  - AI: uwolnienie CO₂ z połączeń w pochwie okołowiązkowej i powiązanie tego z wysokim stężeniem CO₂ dla RuBisCO; brak fotolizy wody w pochwie przy braku PS II, więc nie powstaje tlen; wyjaśnienie, że brak tlenu ogranicza konkurencyjne fotooddychanie
- **biologia/2026-czerwiec/2.1#2** wzór: funkcja chloroplastu: fotosynteza
  - AI: chloroplast – funkcja: fotosynteza (podano oddychanie komórkowe, co jest błędne)
- **biologia/2026-czerwiec/2.1#3** wzór: funkcje wszystkich trzech struktur
  - AI: wakuola: gromadzenie substancji i utrzymanie turgoru; ściana komórkowa: ochrona komórki i nadawanie jej kształtu; chloroplast: fotosynteza
- **biologia/2025-maj/14.1#4** wzór: E1 – restryktaza (cięcie), E2 – ligaza (łączenie)
  - AI: E1 – restryktaza tnąca DNA w określonych miejscach (uczeń podał helikazę); E2 – ligaza łącząca fragmenty DNA wiązaniami fosfodiestrowymi (uczeń podał restryktazę)
- **biologia/2025-maj/14.1#3** wzór: E2 – ligaza łącząca fragmenty DNA
  - AI: E2 – ligaza (łączy fragmenty DNA, tworząc wiązania fosfodiestrowe); helikaza nie jest enzymem używanym w tym etapie
- **chemia/2024-czerwiec/31#4** wzór: 2 – P (lecytyna jest powierzchniowo czynna)
  - AI: Punkt 2 powinien mieć wartość P (prawda): lecytyna jest powierzchniowo czynna, bo jej cząsteczka ma część hydrofilową i hydrofobową.
- **chemia/2024-czerwiec/31#3** wzór: 1 – F (nie istnieją achiralne cząsteczki lecytyny)
  - AI: Poprawna odpowiedź w punkcie (1) to F, a nie P – lecytyna jest chiralna (zawiera asymetryczny atom węgla w glicerolu).
- **chemia/2025-czerwiec/14#3** wzór: równanie sumaryczne z O₂ i Cr³⁺
  - AI: Udział tlenu O₂ jako utleniacza w reakcji; Utlenienie chromu do Cr³⁺ (a nie Cr²⁺); Współczynniki stechiometryczne zgodne z bilansem (2Cr, 6H⁺); Produkt H₂O
- **chemia/2026-czerwiec/27#3** wzór: odczynnik NaOH(aq); wzór anionu kwasu karboksylowego
  - AI: odczynnik NaOH(aq); wzór drugiego produktu: anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻
- **chemia/2026-czerwiec/27#2** wzór: wzór drugiego produktu: anion kwasu karboksylowego
  - AI: wzór drugiego produktu: anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻ (zamiast aminy (CH₃)₂CH–CH=CH–(CH₂)₄–CH₂NH₂)
- **chemia/2025-czerwiec/10.1#2** wzór: chlor jest silniejszym utleniaczem niż jod
  - AI: Poprawne określenie, że chlor jest silniejszym utleniaczem niż jod (uczeń napisał 'słabszym').
- **chemia/2025-czerwiec/10.1#3** wzór: NaI – jodek sodu; chlor jest silniejszym utleniaczem niż jod
  - AI: Wybór soli NaI (jodek sodu) zamiast NaF.; Poprawne uzupełnienie: chlor jest silniejszym utleniaczem niż jod.
- **geografia/2023-czerwiec/19.1#3** wzór: odpływ z powiatów o wysokim bezrobociu, napływ tam, gdzie jest niskie
  - AI: wskazanie, że z powiatów o wysokim bezrobociu ludzie odpływają; wskazanie, że do powiatów o niskim bezrobociu (wokół Warszawy) napływają
- **geografia/2023-czerwiec/19.1#4** wzór: kierunek migracji: z powiatów o wysokim bezrobociu
  - AI: Poprawny kierunek: odpływ z powiatów o wysokim bezrobociu; Napływ do powiatów o niskim bezrobociu, np. wokół Warszawy
- **geografia/2025-czerwiec/5.1#2** wzór: 1 – P; 2 – F
  - AI: Zdanie 1 powinno być ocenione jako P (prawdziwe).; Zdanie 2 powinno być ocenione jako F (fałszywe).
- **geografia/2025-czerwiec/5.1#3** wzór: 2 – F
  - AI: Poprawna ocena zdania 2 jako fałszywego (F).
- **geografia/2023-czerwiec/12.2#2** wzór: przemieszczenie okruchów: spadanie (odpadanie) pod wpływem grawitacji
  - AI: proces grawitacyjnego przemieszczenia okruchów (odpadanie) jako sposób dotarcia do podnóża
- **geografia/2023-czerwiec/12.2#4** wzór: wietrzenie fizyczne; odpadanie grawitacyjne okruchów
  - AI: wietrzenie fizyczne skały (np. dobowe wahania temperatury, zamarzanie wody w szczelinach); odpadanie (grawitacyjne spadanie okruchów) i gromadzenie się ich u podnóża
- **geografia/2023-czerwiec/12.2#3** wzór: okruchy spadły grawitacyjnie (odpadanie)
  - AI: proces grawitacyjnego odpadania (osypywania) okruchów jako drugi proces powstawania rumowiska; zgromadzenie okruchów u podnóża
- **geografia/2024-maj/4.1#2** wzór: Y – nasyp bocznicy kolejowej do wywozu węgla
  - AI: Y – nasyp, po którym biegła bocznica kolejowa; wskazanie, że Y służył do wywozu węgla (związek z transportem)
- **geografia/2024-maj/4.1#3** wzór: X – hałdy; Y – nasyp bocznicy kolejowej
  - AI: X: hałdy (zwałowisko skały płonnej wydobytej razem z węglem); Y: nasyp z bocznicą kolejową do wywozu węgla
- **geografia/2024-grudzien/15.1#3** wzór: A – 2, kenozoik; B – 3, kenozoik; C – 1, mezozoik
  - AI: A – fotografia 2 (nie 1) i wiek kenozoik (nie mezozoik); B – fotografia 3 (nie 2) i wiek kenozoik (nie mezozoik); C – fotografia 1 (nie 3) i wiek mezozoik (nie kenozoik)
- **historia/2025-czerwiec/15#2** wzór: uzasadnienie odwołujące się do źródeł (praca organiczna, przemysł)
  - AI: uzasadnienie odwołujące się do źródeł (np. że regulamin fabryki i praca w przemyśle odpowiadają wezwaniu do pracy w nauce, handlu i przemyśle z Źródła 1); wskazanie, że to program pracy organicznej (pozytywizm)
- **historia/2025-czerwiec/15#3** wzór: A – praca w przemyśle (praca organiczna)
  - AI: Wskazanie poprawnej ilustracji A; Odwołanie do pracy w przemyśle i gospodarce jako elementu programu ze źródła 1
- **historia/2024-maj/7#2** wzór: uzasadnienie z datami lub wydarzeniami z fragmentów
  - AI: uzasadnienie odwołujące się do treści fragmentów (np. wyprawa Henryka V w 1109 r. w obronie Zbigniewa, a spór Bolesława Śmiałego z biskupem Stanisławem to 1079 r.)
- **historia/2024-maj/7#3** wzór: A – późniejsze (1109 r.); B – 1079 r.
  - AI: Poprawne rozstrzygnięcie: późniejszy jest fragment A.; Uzasadnienie oparte na datach lub treści źródeł (rok 1109 vs 1079).
- **historia/2024-grudzien/23#2** wzór: 3 – F
  - AI: Zdanie 3 powinno być ocenione jako fałszywe (F): wydarzenia z fragmentu B nie były następstwem fragmentu A.
- **historia/2024-grudzien/23#3** wzór: 1 – F
  - AI: Poprawna ocena zdania 1 (F): aksamitna rewolucja była po interwencji sierpniowej z 1968 r., a nie przed nią.
- **historia/2024-grudzien/23#4** wzór: 1 – F; 2 – P; 3 – F
  - AI: Zdanie 1: poprawna ocena to F (interwencji nie poprzedziła aksamitna rewolucja, lecz wydarzenia z 1968 r. były odpowiedzią na Praską Wiosnę).; Zdanie 2: poprawna ocena to P (w interwencji uczestniczyły wojska PRL).; Zdanie 3: poprawna ocena to F (wydarzenia z fragmentu B nie były następstwem fragmentu A).
- **historia/2023-czerwiec/4#2** wzór: Cesarstwo Bizantyjskie (wschodniorzymskie)
  - AI: Nazwa państwa: Cesarstwo Bizantyjskie (wschodniorzymskie) zamiast Świętego Cesarstwa Rzymskiego
- **historia/2023-czerwiec/4#3** wzór: Karol Wielki
  - AI: Imię i przydomek władcy: poprawnie Karol Wielki (uczeń podał Otton I)
- **historia/2023-czerwiec/4#4** wzór: Karol Wielki; Cesarstwo Bizantyjskie
  - AI: Imię i przydomek władcy: Karol Wielki (cesarz, który w 800 r. przyjął tytuł cesarski w Rzymie); Nazwa państwa, którego cesarze byli zaniepokojeni: Cesarstwo Bizantyjskie (wschodniorzymskie)
- **wos/2023-maj/6.1#3** wzór: 2. P
  - AI: Poprawna ocena stwierdzenia 2 (P)
- **wos/2023-maj/6.1#4** wzór: 1. P
  - AI: Poprawna ocena stwierdzenia 1 (P, a nie F).
- **wos/2023-czerwiec/18.2#2** wzór: przepis 1 – Kodeks wykroczeń
  - AI: Przepis 1: Kodeks wykroczeń (zamiast Kodeks karny)
- **wos/2023-czerwiec/18.2#3** wzór: oba przyporządkowania
  - AI: Przepis 1: Kodeks wykroczeń (podano Kodeks postępowania karnego); Przepis 2: Kodeks postępowania karnego (podano Kodeks wykroczeń)
- **wos/2023-maj/9.1#2** wzór: różnica w koncepcji mandatu: wolny (Senat) – związany (Bundesrat)
  - AI: Różnica w koncepcji mandatu, np. że senatorzy mają mandat wolny, a członkowie Bundesratu mandat imperatywny (związany instrukcjami rządu kraju).
- **wos/2023-maj/9.1#4** wzór: różnica w sposobie powoływania; różnica w koncepcji mandatu
  - AI: Sposób powoływania członków Bundesratu: powoływani i odwoływani przez rządy krajów związkowych (a nie wybierani w wyborach).; Koncepcja mandatu członków Bundesratu: mandat związany (imperatywny), w przeciwieństwie do wolnego mandatu senatorów RP.; Poprawne wskazanie, że senatorowie RP są wybierani w wyborach powszechnych i bezpośrednich.
- **wos/2023-maj/9.1#3** wzór: mandat wolny senatorów, związany członków Bundesratu
  - AI: Poprawna różnica w koncepcji mandatu: senatorowie RP mają mandat wolny, a członkowie Bundesratu mandat imperatywny.; Błędne przypisanie mandatu imperatywnego senatorom i wolnego członkom Bundesratu.
- **wos/2026-maj/8.2#2** wzór: okres kadencji: 5 lat
  - AI: okres kadencji: poprawnie 5 lat (podano 4 lata)
- **wos/2024-maj/17.4#2** wzór: ETPC – Rada Europy
  - AI: Poprawne wskazanie, że ETPC należy do systemu ochrony praw człowieka Rady Europy
- **wos/2026-maj/8.2#4** wzór: Rzecznik Praw Obywatelskich; Sejm; 5 lat
  - AI: 1. Rzecznik Praw Obywatelskich (podano Prezydent); 2. Sejm (podano Senat); 3. 5 lat (podano 6 lat)
- **wos/2024-maj/17.4#3** wzór: wskazanie ETPC (Rada Europy)
  - AI: Wskazania instytucji spoza systemu UE, np. Europejskiego Trybunału Praw Człowieka.; Uzasadnienia, że ETPC należy do systemu Rady Europy, a nie UE.
- **wos/2026-maj/16.2#2** wzór: pełna nazwa (polecenie wymaga pełnej nazwy)
  - AI: Pełna polska nazwa: Organizacja Narodów Zjednoczonych
- **wos/2026-maj/8.2#3** wzór: organ jednoosobowy: Rzecznik Praw Obywatelskich
  - AI: Nazwa jednoosobowego organu konstytucyjnego: Rzecznik Praw Obywatelskich (zamiast KRRiT)
- **wos/2026-maj/16.2#3** wzór: Organizacja Narodów Zjednoczonych
  - AI: Organizacja Narodów Zjednoczonych (ONZ) jako organizacja, która utworzyła misję pokojową w Rwandzie
- **wos/2026-czerwiec/17.1#2** wzór: reprywatyzacja
  - AI: nazwa rodzaju przekształceń własnościowych: reprywatyzacja
- **wos/2024-maj/14.2#2** wzór: Kodeks cywilny
  - AI: Nazwa poprawnego kodeksu: Kodeks cywilny
- **wos/2024-czerwiec/3.2#2** wzór: druga nazwa normy
  - AI: Druga poprawna nazwa rodzaju normy społecznej (np. moralne/etyczne lub religijne).
- **wos/2026-czerwiec/13.2#2** wzór: uzasadnienie z nazwą organu (NIK)
  - AI: nazwa organu: Najwyższa Izba Kontroli; odwołanie do obu materiałów, np. sposobu powołania Prezesa NIK w przepisie i opisu działań organu w tekście; podanie nazwy organu konstytucyjnego opisanego w tekście
- **wos/2024-czerwiec/2.1#2** wzór: koczowniczy tryb życia / przemieszczanie się ze stadami
  - AI: wskazanie koczowniczego trybu życia lub ciągłego przemieszczania się ludzi; powiązanie przemieszczania się z hodowlą zwierząt (wielbłądów, kóz) z tekstu
- **wos/2024-maj/16.2#2** wzór: tak – rezolucja RB ONZ
  - AI: Rozstrzygnięcie „Tak” – operacja miała mandat ONZ.; Uzasadnienie wskazujące na rezolucję Rady Bezpieczeństwa ONZ (S/RES/781).
- **wos/2023-czerwiec/10.2#2** wzór: Szwajcaria należy do Schengen
  - AI: numer państwa oznaczonego na mapie (3); poprawne uzasadnienie bez błędnej informacji o strefie Schengen – Szwajcaria należy do Schengen, więc tym kryterium spełnia
- **wos/2023-maj/12.2#2** wzór: wydatki > dochody → deficyt
  - AI: Rozstrzygnięcie 'Tak' - w uchwale założony jest deficyt; Porównanie dochodów (34 009 309,24 zł) z wydatkami (38 843 553,75 zł) jako uzasadnienie
- **wos/2025-czerwiec/17.1#2** wzór: dolna granica kary < 3 lat → występek
  - AI: rozstrzygnięcie: nie (czyn nie był zbrodnią); odwołanie do ustawowego zagrożenia karą (od roku do 10 lat) i porównanie dolnej granicy z progiem 3 lat z art. 7 § 2 k.k.; wskazanie, że liczy się zagrożenie ustawowe, a nie wymierzona kara 4 lat
- **wos/2023-maj/10.1#2** wzór: 2. USA
  - AI: Państwo 2: Stany Zjednoczone (Ameryki) / USA – uczeń podał Wielką Brytanię, co jest błędne
- **wos/2025-czerwiec/3.2#2** wzór: uzasadnienie: mała grupa pierwotna, nacisk na zgodność z normami
  - AI: Odwołania do grupy małej i pierwotnej jako miejsca, w którym łatwiej skłonić jednostkę do zachowania zgodnego z oczekiwaniami grupy.; Odniesienia do tekstów, np. do bliskości i przyjaźni jako czynników zwiększających skuteczność nacisków normatywnych (tekst 2) lub do chęci pozostania w grupie i unikania odrzucenia (tekst 1).