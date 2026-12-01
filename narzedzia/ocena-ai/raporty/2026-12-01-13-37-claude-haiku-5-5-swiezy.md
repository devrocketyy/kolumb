# Test oceny AI — claude-haiku-5-5 (effort low), część swiezy

2026-12-01T13:37:58.112Z · tokeny 178855/25213 · koszt 0.11 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 77 | 97.4% | 0.0% | 0.0% | 2.6% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 13 | 92.3% | 0.0% | 0.0% | 7.7% | 0 |
| geografia | 16 | 93.8% | 0.0% | 0.0% | 6.3% | 0 |
| historia | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos | 15 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| okresl | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| podaj | 33 | 97.0% | 0.0% | 0.0% | 3.0% | 0 |
| rozstrzygnij | 21 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wyjasnij | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 11 | 90.9% | 0.0% | 0.0% | 9.1% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 35 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| 2 | 42 | 95.2% | 0.0% | 0.0% | 4.8% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| inna | 77 | 97.4% | 0.0% | 0.0% | 2.6% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/okresl | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wykaz | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/podaj | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| chemia/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/podaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/rozstrzygnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wyjasnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 7 | 85.7% | 0.0% | 0.0% | 14.3% | 0 |
| historia/podaj | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/rozstrzygnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/wyjasnij | 4 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/2pkt | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 6 | 83.3% | 0.0% | 0.0% | 16.7% | 0 |
| geografia/1pkt | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| historia/1pkt | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/1pkt | 7 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/2pkt | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| nie | 76 | 97.4% | 0.0% | 0.0% | 2.6% | 0 |

## Rozbieżności
- **chemia/2025-czerwiec/10.1#2** wzór 1/2, AI 0/2 — „NaI – jodek sodu; chlor jest słabszym utleniaczem niż jod.”
  - AI: Wybór soli NaI i jej nazwa (jodek sodu) są poprawne, ale stwierdzenie, że chlor jest słabszym utleniaczem niż jod, jest błędne; chlor jest silniejszym utleniaczem. Brak zatem punktu za uzupełnienie zdania, a z kluczem nie jest zgodna także część dotycząca porównania.
- **geografia/2024-maj/4.1#2** wzór 1/2, AI 0/2 — „X to hałdy skały płonnej, a Y to staw osiadania.”
  - AI: Obiekt X został poprawnie rozpoznany jako hałdę skały płonnej, ale Y określono jako staw osiadania, co jest błędne – klucz wskazuje nasyp z bocznicą kolejową do wywozu węgla. Brak także wykazania związku obu obiektów z wydobyciem węgla przez tę część odpowiedzi.

## „Czego zabrakło” — do przeglądu
- **biologia/2025-czerwiec/22.1#3** wzór: trzy powiązania: milin, orlik i wywilżna → koliberek
  - AI: milin amerykański → koliberek; orlik kanadyjski → koliberek; wywilżna → koliberek
- **biologia/2026-czerwiec/5.1#3** wzór: czerwone światło 660 nm, sucha masa siewek soi, zależność od dawki
  - AI: wskazanie czerwonego światła (660 nm) jako czynnika naświetlania nasion; odniesienie do suchej masy siewek soi; informacja, że efekt zależy od dawki i może być wzrostem lub spadkiem masy
- **biologia/2025-czerwiec/22.1#4** wzór: kierunek zależności pokarmowych (do koliberka, potem do kota)
  - AI: Poprawny kierunek przepływu energii: milin amerykański, orlik kanadyjski i wywilżna jako pokarm koliberka (strzałki od roślin do koliberka).; Poprawne połączenie koliberka z kotem domowym: strzałka od koliberka do kota domowego.
- **biologia/2026-czerwiec/5.1#4** wzór: zależność od dawki – efekt może być dodatni lub ujemny
  - AI: Informacja, że wpływ światła czerwonego zależy od dawki (może zwiększać lub zmniejszać suchą masę siewek soi).
- **biologia/2023-maj/5.4#2** wzór: związek z brakiem PS II (brak fotolizy wody, brak O₂)
  - AI: Brak wyjaśnienia, że w komórkach pochwy okołowiązkowej nie ma PS II, więc nie zachodzi fotoliza wody.; Brak wniosku, że bez tlenu z fotolizy mniej O₂ konkuruje z CO₂ o RuBisCO.
- **biologia/2023-maj/5.4#3** wzór: brak fotolizy wody i tlenu w komórkach pochwy
  - AI: w punkcie 1: uwolnienie CO₂ z kwasów C4 w pochwie okołowiązkowej i jego wysokie stężenie dla RuBisCO; w punkcie 2: brak fotolizy wody, a przez to brak powstawania O₂, który konkurowałby z CO₂ o RuBisCO; w punkcie 2: błędne twierdzenie, że w pochwie nie zachodzi cykl Calvina
- **biologia/2023-maj/5.4#4** wzór: oba związki: wysokie stężenie CO₂ w pochwie; brak tlenu z fotolizy
  - AI: wyjaśnienie, że dwuetapowe wiązanie CO₂ (PEP-karboksylaza, potem cykl Calvina w pochwie okołowiązkowej) podnosi stężenie CO₂ wokół RuBisCO; wyjaśnienie, że brak PS II w komórkach pochwy okołowiązkowej oznacza brak fotolizy wody i brak powstawania tlenu, który konkurowałby z CO₂ o RuBisCO; wskazanie, że w efekcie ogranicza się fotooddychanie
- **biologia/2026-czerwiec/2.1#2** wzór: funkcja chloroplastu: fotosynteza
  - AI: chloroplast – funkcja: fotosynteza (uczeń podał oddychanie komórkowe, które zachodzi w mitochondriach)
- **biologia/2026-czerwiec/2.1#3** wzór: funkcje wszystkich trzech struktur
  - AI: Wakuola: gromadzenie substancji i utrzymanie turgoru (podano syntezę białek, błędnie); Ściana komórkowa: ochrona i nadawanie kształtu (podano ruch komórki, błędnie); Chloroplast: fotosynteza (podano oddychanie, błędnie)
- **biologia/2025-maj/14.1#3** wzór: E2 – ligaza łącząca fragmenty DNA
  - AI: E2 – ligaza (zamiast helikazy); funkcja ligazy: łączenie fragmentów DNA wiązaniami fosfodiestrowymi
- **biologia/2025-maj/14.1#4** wzór: E1 – restryktaza (cięcie), E2 – ligaza (łączenie)
  - AI: E1 – restryktaza (enzym tnący DNA w określonych miejscach), a nie helikaza; E2 – ligaza (łączy fragmenty DNA wiązaniami fosfodiestrowymi), a nie restryktaza
- **chemia/2024-czerwiec/31#3** wzór: 1 – F (nie istnieją achiralne cząsteczki lecytyny)
  - AI: Poprawna odpowiedź dla (1) to F – cząsteczki lecytyny są chiralne, nie achiralne.
- **chemia/2025-czerwiec/14#3** wzór: równanie sumaryczne z O₂ i Cr³⁺
  - AI: udział tlenu O₂ jako substratu; produkt Cr³⁺ zamiast Cr²⁺; woda jako produkt (2H₂O); bilans 2 moli chromu i 6 H⁺
- **chemia/2024-czerwiec/31#4** wzór: 2 – P (lecytyna jest powierzchniowo czynna)
  - AI: Ocena punktu 2 jako P: lecytyna jest powierzchniowo czynna.
- **chemia/2026-czerwiec/27#2** wzór: wzór drugiego produktu: anion kwasu karboksylowego
  - AI: Wzór drugiego produktu: powinien być anion kwasu karboksylowego (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻, a nie amina.
- **chemia/2026-czerwiec/27#3** wzór: odczynnik NaOH(aq); wzór anionu kwasu karboksylowego
  - AI: odczynnik: NaOH(aq) zamiast H₂SO₄(aq); wzór drugiego produktu: anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻ (zamiast fenolu)
- **chemia/2025-czerwiec/10.1#2** wzór: chlor jest silniejszym utleniaczem niż jod
  - AI: Poprawne uzupełnienie: chlor jest silniejszym utleniaczem niż jod (uczeń napisał 'słabszym').
- **chemia/2025-czerwiec/10.1#3** wzór: NaI – jodek sodu; chlor jest silniejszym utleniaczem niż jod
  - AI: Poprawna sól: NaI (jodek sodu) zamiast NaF; Poprawne porównanie: chlor jest silniejszym utleniaczem niż jod (jod, nie fluor)
- **geografia/2023-czerwiec/19.1#4** wzór: kierunek migracji: z powiatów o wysokim bezrobociu
  - AI: Poprawny kierunek migracji: odpływ z powiatów o wysokim bezrobociu, napływ do powiatów o niskim bezrobociu (np. wokół Warszawy).
- **geografia/2023-czerwiec/19.1#3** wzór: odpływ z powiatów o wysokim bezrobociu, napływ tam, gdzie jest niskie
  - AI: wskazanie, że z powiatów o wysokim bezrobociu ludzie odpływają; wskazanie, że do powiatów o niskim bezrobociu (np. wokół Warszawy) napływają; powiązanie zróżnicowania bezrobocia z kierunkiem migracji
- **geografia/2025-czerwiec/5.1#2** wzór: 1 – P; 2 – F
  - AI: Zdanie 1 powinno być ocenione jako prawdziwe (P).; Zdanie 2 powinno być ocenione jako fałszywe (F).
- **geografia/2025-czerwiec/5.1#3** wzór: 2 – F
  - AI: Zdanie 2 powinno być ocenione jako F (prędkość liniowa punktu B nie jest największa; największą prędkość liniową mają punkty na równiku, a punkt B leży poza równikiem).
- **geografia/2023-czerwiec/12.2#2** wzór: przemieszczenie okruchów: spadanie (odpadanie) pod wpływem grawitacji
  - AI: proces grawitacyjnego przemieszczania/odpadania okruchów ze zbocza; wyjaśnienie, dlaczego wietrzenie fizyczne rozkrusza skałę (np. dobowe wahania temperatury, zamarzanie wody w szczelinach)
- **geografia/2023-czerwiec/12.2#3** wzór: okruchy spadły grawitacyjnie (odpadanie)
  - AI: Proces grawitacyjnego odpadania/spadania okruchów skalnych; Zgromadzenie okruchów u podnóża jako efekt drugiego procesu
- **geografia/2023-czerwiec/12.2#4** wzór: wietrzenie fizyczne; odpadanie grawitacyjne okruchów
  - AI: wietrzenie fizyczne skały (np. dobowe wahania temperatury, zamarzanie wody w szczelinach); odpadanie grawitacyjne okruchów i gromadzenie ich u podnóża
- **geografia/2024-maj/4.1#2** wzór: Y – nasyp bocznicy kolejowej do wywozu węgla
  - AI: Y to nasyp, a nie staw osiadania; brak informacji, że po nasypie biegła bocznica kolejowa służąca do wywozu węgla
- **geografia/2024-maj/4.1#3** wzór: X – hałdy; Y – nasyp bocznicy kolejowej
  - AI: X: hałdy (zwałowisko skały płonnej wydobytej razem z węglem); Y: nasyp, po którym biegła bocznica kolejowa do wywozu węgla
- **historia/2025-czerwiec/15#2** wzór: uzasadnienie odwołujące się do źródeł (praca organiczna, przemysł)
  - AI: uzasadnienie wyboru ilustracji A odwołujące się do treści źródła 1 (np. hasła pracy organicznej, rozwoju przemysłu i budowania siły gospodarczej)
- **geografia/2024-grudzien/15.1#3** wzór: A – 2, kenozoik; B – 3, kenozoik; C – 1, mezozoik
  - AI: A – fotografia 2, wiek kenozoik; B – fotografia 3, wiek kenozoik; C – fotografia 1, wiek mezozoik
- **historia/2025-czerwiec/15#3** wzór: A – praca w przemyśle (praca organiczna)
  - AI: Wskazanie ilustracji A jako nawiązującej do programu ze źródła 1; Uzasadnienie odwołujące się do treści źródła 1 (np. pracy u podstaw, rozwoju gospodarczego, przemysłu)
- **historia/2024-maj/7#2** wzór: uzasadnienie z datami lub wydarzeniami z fragmentów
  - AI: uzasadnienie odwołujące się do treści fragmentów (np. wyprawa Henryka V z 1109 r. w obronie Zbigniewa vs. spór Bolesława Śmiałego z biskupem Stanisławem z 1079 r.)
- **historia/2024-maj/7#3** wzór: A – późniejsze (1109 r.); B – 1079 r.
  - AI: Wskazanie fragmentu A jako późniejszego; Uzasadnienie oparte na datach wydarzeń zawartych w źródłach (1109 i 1079)
- **historia/2024-grudzien/23#2** wzór: 3 – F
  - AI: Poprawna ocena zdania 3 (F) – zdanie 3 jest fałszywe.
- **historia/2024-grudzien/23#3** wzór: 1 – F
  - AI: Poprawna ocena zdania 1 (F): aksamitna rewolucja to wydarzenia z 1989 r., późniejsze niż interwencja w Czechosłowacji w 1968 r.
- **historia/2024-grudzien/23#4** wzór: 1 – F; 2 – P; 3 – F
  - AI: Poprawna ocena zdania 1: F (interwencja w 1968 r. nie została poprzedzona aksamitną rewolucją, która miała miejsce w 1989 r.); Poprawna ocena zdania 2: P (w interwencji uczestniczyły wojska PRL); Poprawna ocena zdania 3: F (fragmenty A i B nie pozostają w relacji przyczyna–skutek w takim sensie, jak podano)
- **historia/2023-czerwiec/4#2** wzór: Cesarstwo Bizantyjskie (wschodniorzymskie)
  - AI: Nazwa państwa: Cesarstwo Bizantyjskie (wschodniorzymskie) – podano Święte Cesarstwo Rzymskie
- **historia/2023-czerwiec/4#3** wzór: Karol Wielki
  - AI: Imię i przydomek władcy: Karol Wielki (uczeń podał Otton I)
- **historia/2023-czerwiec/4#4** wzór: Karol Wielki; Cesarstwo Bizantyjskie
  - AI: Karol Wielki (uczeń podał Karol Młot); Cesarstwo Bizantyjskie (uczeń podał państwo Franków)
- **wos/2023-maj/6.1#3** wzór: 2. P
  - AI: Poprawna ocena stwierdzenia 2 (P, a nie F)
- **wos/2023-maj/6.1#4** wzór: 1. P
  - AI: Poprawna odpowiedź na stwierdzenie 1: P (większość respondentów w każdym badaniu wskazywała autoidentyfikację).
- **wos/2023-czerwiec/18.2#2** wzór: przepis 1 – Kodeks wykroczeń
  - AI: Przepis 1 powinien być przyporządkowany do Kodeksu wykroczeń, a nie do Kodeksu karnego.
- **wos/2023-czerwiec/18.2#3** wzór: oba przyporządkowania
  - AI: Przepis 1: Kodeks wykroczeń (podano Kodeks postępowania karnego); Przepis 2: Kodeks postępowania karnego (podano Kodeks wykroczeń)
- **wos/2023-maj/9.1#2** wzór: różnica w koncepcji mandatu: wolny (Senat) – związany (Bundesrat)
  - AI: Różnica w koncepcji mandatu (np. mandat wolny senatorów wobec mandatu związanego/imperatywnego członków Bundesratu); Różnica w możliwości odwołania członków (senatorów nie można odwołać przez wyborców, a członkowie Bundesratu mogą być odwołani przez rządy krajów)
- **wos/2023-maj/9.1#4** wzór: różnica w sposobie powoływania; różnica w koncepcji mandatu
  - AI: Sposób powoływania członków Bundesratu: delegowani przez rządy krajów związkowych, a nie wybierani w wyborach.; Koncepcja mandatu w Bundesracie: mandat związany (imperatywny), a nie wolny.; Poprawne wskazanie różnic między Senatem RP a Bundesratem.
- **wos/2023-maj/9.1#3** wzór: mandat wolny senatorów, związany członków Bundesratu
  - AI: Poprawne określenie koncepcji mandatu: senatorowie mają mandat wolny, a członkowie Bundesratu mandat imperatywny (związany).
- **wos/2026-maj/8.2#2** wzór: okres kadencji: 5 lat
  - AI: Okres kadencji RPO to 5 lat (podano 4 lata).
- **wos/2026-maj/8.2#4** wzór: Rzecznik Praw Obywatelskich; Sejm; 5 lat
  - AI: 1. Rzecznik Praw Obywatelskich (uczeń podał Prezydenta); 2. Sejm (uczeń podał Senat); 3. 5 lat (uczeń podał 6 lat)
- **wos/2026-maj/8.2#3** wzór: organ jednoosobowy: Rzecznik Praw Obywatelskich
  - AI: Nazwa jednoosobowego organu: Rzecznik Praw Obywatelskich (zamiast KRRiT); Okres kadencji 5 lat dotyczy RPO, a nie KRRiT (kadencja KRRiT wynosi 6 lat)