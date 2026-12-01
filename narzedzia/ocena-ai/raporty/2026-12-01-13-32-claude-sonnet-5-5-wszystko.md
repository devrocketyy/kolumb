# Test oceny AI — claude-sonnet-5-5 (effort low), część wszystko

2026-12-01T13:32:20.581Z · tokeny 353390/37112 · koszt 3.99 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 152 | 98.0% | 0.0% | 1.3% | 0.7% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 40 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 29 | 96.6% | 0.0% | 3.4% | 0.0% | 0 |
| geografia | 28 | 96.4% | 0.0% | 0.0% | 3.6% | 0 |
| historia | 27 | 96.3% | 0.0% | 3.7% | 0.0% | 0 |
| wos | 28 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 11 | 90.9% | 0.0% | 9.1% | 0.0% | 0 |
| okresl | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| podaj | 43 | 95.3% | 0.0% | 2.3% | 2.3% | 0 |
| porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| rozstrzygnij | 26 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wyjasnij | 30 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wykaz | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 108 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| 2 | 44 | 93.2% | 0.0% | 4.5% | 2.3% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| inna | 141 | 97.9% | 0.0% | 1.4% | 0.7% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/okresl | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wykaz | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 9 | 88.9% | 0.0% | 11.1% | 0.0% | 0 |
| chemia/opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/podaj | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/uzasadnij | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/podaj | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| geografia/wyjasnij | 17 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/wykaz | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 6 | 83.3% | 0.0% | 16.7% | 0.0% | 0 |
| historia/porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/wyjasnij | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/rozstrzygnij | 12 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/uzasadnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 26 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/2pkt | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 19 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/2pkt | 10 | 90.0% | 0.0% | 10.0% | 0.0% | 0 |
| geografia/1pkt | 17 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 11 | 90.9% | 0.0% | 0.0% | 9.1% | 0 |
| historia/1pkt | 18 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 9 | 88.9% | 0.0% | 11.1% | 0.0% | 0 |
| wos/1pkt | 28 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 7 | 85.7% | 0.0% | 14.3% | 0.0% | 0 |
| nie | 145 | 98.6% | 0.0% | 0.7% | 0.7% | 0 |

## Rozbieżności
- **chemia/2025-maj/13#2** wzór 0/2, AI 1/2 — „x = 0,1, więc [N₂] = 0,1, [H₂] = 0,3, [NH₃] = 0,2. Kc = 0,2 / (0,1 · 0,3) = 6,67.”
  - AI: Stężenia równowagowe są poprawne: ciśnienie spadło do 75%, więc x=0,1, [N₂]=0,1, [H₂]=0,3, [NH₃]=0,2. Wyrażenie na Kc jest jednak błędne, bo pominięto wykładniki ([NH₃]² i [H₂]³), przez co wynik 6,67 jest zły (powinno być ok. 14,8). Za bilans przyznaję 1 pkt, za Kc 0 pkt.
- **geografia/2024-grudzien/10#3** wzór 1/2, AI 0/2 — „Wiatr wieje od niżu równikowego do wyżów zwrotnikowych, a odchyla go ruch obrotowy Ziemi.”
  - AI: Uwarunkowanie baryczne jest błędne – kierunek wiatru jest odwrócony (pasat wieje od wyżów zwrotnikowych do niżu równikowego). Astronomiczne podano tylko ogólnie (ruch obrotowy Ziemi) bez odchylenia w prawo na półkuli północnej i w lewo na południowej, więc nie ma poprawnego elementu.
- **historia/2023-maj/7#3** wzór 0/2, AI 1/2 — „Gotyk i renesans, bo kościół jest stary i ładny.”
  - AI: Uczeń poprawnie wskazał oba style (gotyk i renesans), ale nie podał żadnej widocznej cechy żadnego z nich; uzasadnienie „stary i ładny” to ogólnik. Klucz nie określa jasno, czy samo nazwanie stylów daje punkt, więc przyznano 1 pkt jako jeden poprawny element.

## „Czego zabrakło” — do przeglądu
- **biologia/2023-maj/1.3#2** wzór: przekształcenie pirogronianu w acetylo-CoA; acetylo-CoA jako substrat cyklu Krebsa
  - AI: pirogronian jako produkt glikolizy jest substratem kompleksu; powstawanie acetylo-CoA w reakcji katalizowanej przez kompleks; acetylo-CoA jako substrat cyklu Krebsa
- **biologia/2023-maj/1.3#3** wzór: błędna lokalizacja cyklu Krebsa (macierz mitochondrium)
  - AI: błędna lokalizacja: kompleks dehydrogenazy pirogronianowej działa w macierzy mitochondrium, nie w cytozolu; błędna lokalizacja cyklu Krebsa: zachodzi w mitochondrium, nie w jądrze komórkowym
- **biologia/2023-maj/3.2#3** wzór: powiązanie z zapłodnieniem / utrzymanie stałej liczby chromosomów w pokoleniach
  - AI: wskazanie, że zapłodnienie przywraca (podwaja) liczbę chromosomów; wniosek, że liczba chromosomów gatunku pozostaje stała z pokolenia na pokolenie
- **biologia/2023-maj/4.2#2** wzór: wyrównanie materiału / wykluczenie wpływu innych czynników
  - AI: uzyskanie roślin możliwie podobnych (np. o zbliżonej zawartości chlorofilu); wykluczenie wpływu innych czynników na wynik doświadczenia
- **biologia/2023-maj/5.1#2** wzór: C – regeneracja RuBP
  - AI: C – regeneracja (RuBP), a nie fosforylacja
- **biologia/2023-maj/5.1#3** wzór: A – karboksylacja; B – redukcja
  - AI: A – karboksylacja (wiązanie CO₂ z RuBP); B – redukcja (PGA do aldehydu 3-fosfoglicerynowego)
- **biologia/2024-maj/2#2** wzór: funkcja rybonukleazy (rozkład RNA z hybrydy)
  - AI: Funkcja rybonukleazy: rozkład (hydroliza) nici RNA w hybrydzie RNA-DNA, umożliwiający syntezę drugiej nici DNA.
- **biologia/2024-maj/2#4** wzór: funkcja polimerazy; funkcja rybonukleazy
  - AI: Polimeraza – synteza DNA na matrycy RNA (i drugiej nici na matrycy DNA); Rybonukleaza – hydroliza/rozkład RNA z hybrydy RNA-DNA, umożliwiający syntezę drugiej nici DNA
- **biologia/2024-maj/2#3** wzór: rybonukleaza rozkłada RNA, a nie syntetyzuje
  - AI: Rybonukleaza rozkłada (hydrolizuje) RNA w hybrydzie RNA-DNA, umożliwiając syntezę drugiej nici DNA
- **biologia/2024-maj/12.1#2** wzór: wydzielanie Cl⁻ i osmotyczny wypływ wody do światła jelita
  - AI: wydzielanie jonów Cl⁻ przez zakażone komórki do światła jelita; osmotyczne przechodzenie wody za jonami do treści jelitowej; (opcjonalnie) wskazanie przyczyny niedoboru disacharydaz – zanik mikrokosmków
- **biologia/2024-maj/12.1#3** wzór: zatrzymywanie wody przez niestrawione disacharydy; wydzielanie Cl⁻
  - AI: zanik mikrokosmków → niedobór disacharydaz, niestrawione disacharydy w świetle jelita osmotycznie zatrzymują wodę; wydzielanie jonów Cl⁻ przez zakażone komórki, za którymi osmotycznie przechodzi woda do światła jelita
- **biologia/2024-maj/17.2#2** wzór: funkcja antykodonu
  - AI: Funkcja antykodonu: komplementarne wiązanie z kodonem mRNA, co zapewnia wstawienie właściwego aminokwasu
- **biologia/2024-maj/17.2#3** wzór: funkcja ramienia akceptorowego; funkcja antykodonu
  - AI: funkcja ramienia akceptorowego: przyłączanie aminokwasu (koniec 3′); funkcja antykodonu: komplementarne wiązanie z kodonem mRNA i wstawienie właściwego aminokwasu
- **biologia/2025-maj/1.2#2** wzór: struktura III-rzędowa – jeden łańcuch
  - AI: Poprawne rozstrzygnięcie: struktura III-rzędowa; Uzasadnienie: rybonukleaza to jeden łańcuch polipeptydowy, mostki powstają w obrębie tego samego łańcucha
- **biologia/2025-maj/1.2#3** wzór: uzasadnienie (jeden łańcuch polipeptydowy)
  - AI: uzasadnienie: rybonukleaza składa się z jednego łańcucha polipeptydowego; mostki powstają w obrębie jednego łańcucha, a struktura IV-rzędowa wymaga kilku łańcuchów
- **biologia/2025-maj/2.2#3** wzór: cecha wspólna: dwie błony / własne DNA / rybosomy 70S
  - AI: Cecha wspólna dla wszystkich form plastydów, np. otoczka z dwóch błon, własne DNA lub rybosomy 70S
- **biologia/2025-maj/3.2#3** wzór: strefa wydłużania
  - AI: Poprawna nazwa strefy: strefa wydłużania (elongacyjna)
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: Obliczenie częstości allelu dominującego: p = 1 − 0,3 = 0,7; Poprawny wynik końcowy: 2 · 0,7 · 0,3 = 0,42
- **biologia/2024-czerwiec/14.2#2** wzór: powiązanie z dostępnością wody / oszczędzaniem wody na lądzie
  - AI: zwierzęta wodne mają dużo wody do rozcieńczenia amoniaku; zwierzęta lądowe muszą oszczędzać wodę; mocznik i kwas moczowy są mniej toksyczne i wydalane z małą ilością wody
- **biologia/2025-czerwiec/14.1#2** wzór: HIV niszczy limfocyty T pomocnicze (CD4)
  - AI: wskazanie, że HIV niszczy limfocyty T pomocnicze (CD4+), a nie limfocyty B; odniesienie do osłabienia odporności komórkowej, która utrzymuje prątki w uśpieniu
- **biologia/2025-czerwiec/14.1#3** wzór: zniszczenie limfocytów T pomocniczych
  - AI: HIV niszczy limfocyty T pomocnicze (CD4+); osłabiona odporność komórkowa nie utrzymuje prątków w stanie uśpienia; prątki zaczynają się namnażać / następuje reaktywacja gruźlicy
- **biologia/2026-maj/15.2#2** wzór: RNA jako materiał genetyczny HCV, synteza cDNA do PCR
  - AI: informacja, że materiałem genetycznym HCV jest RNA, a PCR namnaża DNA; stwierdzenie, że odwrotna transkryptaza syntetyzuje cDNA na matrycy RNA; błędne twierdzenie, że odwrotna transkryptaza namnaża RNA
- **chemia/2026-maj/24#2** wzór: projekt 2: –NO₂ kieruje w meta, –Cl w orto/para
  - AI: Wskazanie projektu 2; Uzasadnienie: grupa –NO₂ kieruje kolejny podstawnik w położenie meta; Informacja, że –Cl kieruje w położenie orto/para
- **chemia/2026-maj/24#3** wzór: uzasadnienie (kierujący wpływ grupy –NO₂)
  - AI: uzasadnienie: grupa –NO₂ jest podstawnikiem II rzędu i kieruje kolejny podstawnik (Cl) w położenie meta; ewentualnie wskazanie, że –Cl kieruje w orto/para, więc projekt 1 nie daje produktu meta
- **chemia/2015-maj-f2015/5.1#2** wzór: hybrydyzacja sp²
  - AI: poprawna hybrydyzacja S: sp² (podano sp³)
- **chemia/2026-styczen/22.2#2** wzór: CH₃CH₂COOK – największa Kb anionu
  - AI: Poprawny wybór soli: CH₃CH₂COOK; Uzasadnienie, że anion propanianowy ma największą Kb (najsłabszy kwas, najsilniejsza sprzężona zasada)
- **chemia/2016-maj-f2015/24.2#2** wzór: A – kwas propanowy
  - AI: A – kwas propanowy (uczeń podał błędnie propanal)
- **chemia/2016-maj-f2015/30#2** wzór: ceglasty osad z Cu(OH)₂
  - AI: powstaje ceglasty osad (Cu₂O) po ogrzaniu z Cu(OH)₂
- **chemia/2016-maj-f2015/30#3** wzór: odbarwienie bromu; ceglasty osad
  - AI: odbarwienie bromu (addycja do wiązania C=C); ceglasty osad Cu₂O (reakcja grupy aldehydowej)
- **chemia/2017-maj-f2015/1.3#2** wzór: tlenek na maksymalnym stopniu utlenienia: CrO₃
  - AI: Wzór tlenku Z na maksymalnym stopniu utlenienia: CrO₃ (zamiast Cr₂O₃)
- **chemia/2022-grudzien/1.2#2** wzór: O: n=2, l=1; Mn: n=3, l=2
  - AI: X1: l = 1 (podano l = 0); X3: n = 3, l = 2 (podano n = 4, l = 0)
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Obliczenie Cp z masy faktycznie rozpuszczonej soli (30 g w 150 g wody, czyli 180 g roztworu), czyli ok. 16,7%; Pominięcie nierozpuszczonego osadu (40 g) w masie roztworu
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: rozstrzygnięcie: roztwór nasycony z osadem; obliczenie Cp z masy faktycznie rozpuszczonej substancji (30 g) i masy roztworu (180 g); poprawny wynik ok. 16,7%
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: poprawne wyrażenie Kc = [NH₃]²/([N₂]·[H₂]³); poprawny wynik Kc ≈ 14,8
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: bilans stężeń równowagowych N₂, H₂ i NH₃ z uwzględnieniem spadku ciśnienia do 75%; poprawne wyrażenie na Kc: [NH₃]²/([N₂]·[H₂]³); poprawny wynik Kc ≈ 14,8 z uwzględnieniem jednostki
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: uwzględnienie, że miareczkowano 10 cm³ z 100 cm³ roztworu (mnożenie przez 10); poprawny wynik końcowy ok. 0,99 g
- **chemia/2024-maj/27#2** wzór: podstawienie w grupie CH₃ (warunki: światło)
  - AI: poprawny produkt: BrCH₂–C₆H₄–NH₂ (podstawienie w grupie CH₃, a nie w pierścieniu); brak narysowanego wzoru produktu
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: równania reakcji Mg i Al z HCl; obliczenie masy mieszaniny Mg+Cu (8 mol Mg, 3 mol Cu) i liczby moli H2; bilans wodoru dla mieszaniny Al+Ag i wyznaczenie masy Al; obliczenie procentu Al w mieszaninie Al+Ag
- **geografia/2026-maj/6.1#2** wzór: naprzemianległe piaskowce i łupki; łupki nasiąknięte wodą jako powierzchnia poślizgu
  - AI: opis budowy fliszu jako naprzemianległych warstw piaskowców i łupków; wskazanie, że łupki nasiąkają wodą i tworzą śliską powierzchnię poślizgu; nachylenie warstw sprzyjające zsuwaniu się po stoku
- **geografia/2026-maj/6.1#3** wzór: rola łupków / wody jako powierzchni poślizgu
  - AI: wskazanie naprzemianległych warstw piaskowców i łupków; wyjaśnienie, że łupki nasiąkają wodą i tworzą śliską powierzchnię poślizgu; wzmianka o nachyleniu warstw i zsuwaniu się po stoku
- **geografia/2025-maj/6#2** wzór: połączenie dwóch lodowców i ich moren bocznych
  - AI: połączenie się (zlanie) dwóch lodowców dolinnych; zlanie się moren bocznych obu lodowców w jeden wał pośrodku połączonego lodowca
- **geografia/2026-maj/10.1#2** wzór: wyjaśnienie dla stacji B (strefa zbieżności, deszcze zenitalne)
  - AI: Wyjaśnienie większych opadów na stacji B: położenie w głębi lądu, latem docierająca strefa zbieżności (deszcze zenitalne); Mechanizm działania prądu na stacji A: chłodzenie powietrza i hamowanie parowania (nieobowiązkowe, ale doprecyzowuje odpowiedź)
- **geografia/2026-maj/10.1#3** wzór: zimny prąd przy A; deszcze zenitalne przy B
  - AI: Wpływ zimnego prądu Benguelskiego na stację A (chłodzenie powietrza, hamowanie parowania, mało opadów); Wyjaśnienie opadów na stacji B (strefa zbieżności, deszcze zenitalne latem); Błędne twierdzenie, że na wybrzeżu pada dużo, a wraz z wysokością opady maleją
- **geografia/2023-czerwiec/1.2#2** wzór: wyrównywanie brzegu przez fale i prąd przybrzeżny (pływy na Bałtyku są znikome)
  - AI: wskazanie, że od strony otwartego morza brzeg wyrównują fale i prąd przybrzeżny (a nie pływy); wskazanie, że w zatoce prądy przybrzeżne są słabe
- **geografia/2026-maj/10.3#2** wzór: spadek retencji, szybki odpływ w porze deszczowej
  - AI: spadek retencji w dorzeczu po wylesieniu; szybki spływ wody w porze deszczowej; brak wody w rzekach w porze suchej, czyli niższe niżówki
- **geografia/2024-grudzien/10#2** wzór: uwarunkowanie astronomiczne – siła Coriolisa
  - AI: uwarunkowanie astronomiczne: ruch obrotowy Ziemi / siła Coriolisa; odchylenie wiatru w prawo na półkuli północnej i w lewo na południowej (pasat NE i SE)
- **geografia/2024-grudzien/10#3** wzór: kierunek: od wyżu do niżu
  - AI: poprawny kierunek wiatru: od wyżów zwrotnikowych do niżu równikowego; wskazanie odchylenia: w prawo na półkuli północnej, w lewo na południowej (siła Coriolisa); powiązanie z pasatem NE i SE
- **geografia/2023-maj/14#2** wzór: wyjaśnienie powstania: powolne krzepnięcie magmy w głębi skorupy
  - AI: magma krzepnie powoli głęboko w skorupie ziemskiej (skała głębinowa); wyjaśnienie, że powolne stygnięcie daje duże, widoczne kryształy (struktura jawnokrystaliczna)
- **geografia/2023-maj/14#3** wzór: nazwa: granit; powstanie: głębinowe, powolne krzepnięcie
  - AI: poprawna nazwa skały: granit; krzepnięcie magmy głęboko w skorupie ziemskiej (skała głębinowa); powolne stygnięcie i duże, widoczne kryształy (struktura jawnokrystaliczna)
- **geografia/2024-czerwiec/28#2** wzór: druga cecha (np. wysokie opady, duże spadki rzek)
  - AI: druga cecha środowiska (np. wysokie opady lub duże spadki rzek na krawędziach wyżyn); doprecyzowanie, że rzeki są zasobne w wodę i mają duże przepływy
- **geografia/2024-grudzien/30#2** wzór: szybki rozwój gospodarek wschodzących
  - AI: szybki wzrost gospodarczy krajów wschodzących (Chiny, Indie); przeniesienie produkcji do krajów wschodzących; wolniejszy wzrost PKB w krajach G7
- **geografia/2023-maj/27#2** wzór: wyjaśnienie wpływu czynnika na edukację
  - AI: wyjaśnienie, w jaki sposób wojny i niestabilność ograniczają edukację (np. niszczenie szkół, ucieczka ludności, brak nauczycieli, zagrożenie dla uczniów)
- **geografia/2026-styczen/24#2** wzór: Australia: suchy klimat → przewaga pastwisk
  - AI: Australia: suchy klimat w większości kraju, dominacja pastwisk (wypas owiec), uprawy ograniczone do południowego wschodu
- **historia/2025-maj/4#2** wzór: B – benedyktyni
  - AI: B – benedyktyni (Monte Cassino, VI w.), a nie cystersi
- **historia/2025-maj/4#3** wzór: A – franciszkanie; B – benedyktyni
  - AI: A – franciszkanie (podałeś dominikanów); B – benedyktyni (podałeś cystersów)
- **historia/2026-maj/18.2#2** wzór: uzasadnienie: Wersal 1919 vs Poczdam 1945
  - AI: wskazanie, że znaczek upamiętnia traktat wersalski (1919); wskazanie, że dokument to postanowienia konferencji poczdamskiej (1945) lub odwołanie do jego treści (granica na Odrze, Gdańsk, Prusy Wschodnie)
- **historia/2026-maj/18.2#3** wzór: dokument dotyczy konferencji poczdamskiej
  - AI: Błędne wskazanie konferencji w Jałcie zamiast konferencji poczdamskiej (1945); Brak odwołania do treści dokumentu (granica na Odrze, Gdańsk, część Prus Wschodnich pod administracją Polski)
- **historia/2026-czerwiec/7#2** wzór: uzasadnienie cechą stylu (ostrołuki, witraże)
  - AI: uzasadnienie cechą stylu gotyckiego, np. ostrołukowe okna/sklepienia lub witraże; wskazanie stylu (gotyk)
- **historia/2024-maj/24#2** wzór: mapa: Czechosłowacja 1968, tekst: Węgry 1956
  - AI: Poprawne rozstrzygnięcie: nie, to różne wydarzenia; Wskazanie, że mapa dotyczy inwazji Układu Warszawskiego na Czechosłowację (1968); Wskazanie, że tekst dotyczy powstania węgierskiego (1956), np. Nagy i wystąpienie z Układu Warszawskiego
- **historia/2023-maj/7#2** wzór: drugi styl: renesans z cechą
  - AI: Drugi styl zgodny z kluczem: renesans (kościół w zadaniu), z cechą np. półkoliste/prostokątne okna, równowaga poziomu i pionu, wieża z hełmem
- **historia/2023-maj/7#3** wzór: widoczne cechy obu stylów
  - AI: cecha gotyku, np. ostrołukowe okna, przypory lub strzelistość; cecha renesansu, np. okna półkoliste/prostokątne, równowaga poziomu i pionu lub wieża z hełmem
- **historia/2024-grudzien/5.1#2** wzór: ekskomunika Henryka IV i Canossa
  - AI: wskazanie, że Dictatus papae ogłosił wyższość władzy papieskiej nad cesarską; wskazanie sprzeciwu Henryka IV i ekskomuniki; powiązanie z wydarzeniem ze źródła 2 – pokutą Henryka IV w Canossie (1077)
- **historia/2025-czerwiec/23#2** wzór: nawiązanie do WRON i stanu wojennego
  - AI: nawiązanie wrony do WRON (Wojskowej Rady Ocalenia Narodowego); wskazanie gen. Jaruzelskiego i wprowadzenia stanu wojennego 13 XII 1981 r. jako obiektu kpiny; poprawny kierunek krytyki – wymierzona w władze komunistyczne, nie w Solidarność
- **historia/2025-maj/21.2#2** wzór: COP (źródło 1) – lata 30., okres sanacji
  - AI: Poprawne wskazanie Źródła 1 (COP); Uzasadnienie: COP rozpoczęto w latach 30., czyli po 1926 r. (za rządów sanacji); Odrzucenie Gdyni: jej budowę zaczęto przed 1926 r.
- **historia/2024-grudzien/4#2** wzór: oba – Bolesław Chrobry
  - AI: poprawne rozstrzygnięcie: tak, oba źródła dotyczą Bolesława Chrobrego; wskazanie w źródle 1 cech: syn poganina i chrześcijanki, wyniesiony przez cesarza; wskazanie w źródle 2 zjazdu gnieźnieńskiego i koronacji Bolesława przez Ottona III
- **historia/2026-maj/22#2** wzór: Polska odrzuciła udział pod presją ZSRS
  - AI: Polska (i Czechosłowacja) odrzuciły plan pod presją ZSRS, a nie dlatego, że nie zostały zaproszone; odwołanie do krajów spoza Europy na wykresie (Chiny, Filipiny, Etiopia); informacja, że plan Marshalla był skierowany do Europy
- **historia/2026-czerwiec/26#2** wzór: różnica w ocenie powstania
  - AI: Różnica: Bartoszewski podkreśla znaczenie powstania dla niepodległości, Danysz ocenia je bardziej krytycznie.
- **wos/2024-maj/17.4#2** wzór: ETPC – Rada Europy
  - AI: Wskazanie, że ETPC należy do systemu ochrony praw człowieka Rady Europy (nie ONZ)
- **wos/2024-maj/17.4#3** wzór: wskazanie ETPC (Rada Europy)
  - AI: Wskazanie poprawnej instytucji spoza UE (Europejski Trybunał Praw Człowieka); Uzasadnienie, że ETPC należy do systemu Rady Europy; Błędne twierdzenie o TSUE jako instytucji spoza UE
- **wos/2026-maj/16.2#2** wzór: pełna nazwa (polecenie wymaga pełnej nazwy)
  - AI: pełna nazwa: Organizacja Narodów Zjednoczonych (zamiast skrótu ONZ)
- **wos/2026-maj/16.2#3** wzór: Organizacja Narodów Zjednoczonych
  - AI: Poprawna nazwa organizacji: Organizacja Narodów Zjednoczonych
- **wos/2026-czerwiec/17.1#2** wzór: reprywatyzacja
  - AI: Poprawna nazwa: reprywatyzacja (zwrot lub rekompensata dla dawnych właścicieli mienia przejętego przez państwo)
- **wos/2024-maj/14.2#2** wzór: Kodeks cywilny
  - AI: Poprawna nazwa kodeksu: Kodeks cywilny
- **wos/2024-czerwiec/3.2#2** wzór: druga nazwa normy
  - AI: druga nazwa rodzaju norm społecznych (np. moralne/etyczne lub religijne)
- **wos/2026-czerwiec/13.2#2** wzór: uzasadnienie z nazwą organu (NIK)
  - AI: nazwa organu: Najwyższa Izba Kontroli; odwołanie do przepisu Konstytucji (sposób powołania Prezesa NIK); odwołanie do tekstu opisującego działania NIK
- **wos/2024-czerwiec/2.1#2** wzór: koczowniczy tryb życia / przemieszczanie się ze stadami
  - AI: wskazanie koczowniczego/wędrownego trybu życia; powiązanie przemieszczania się z hodowlą zwierząt lub innym elementem z tekstu
- **wos/2024-maj/16.2#2** wzór: tak – rezolucja RB ONZ
  - AI: Poprawne rozstrzygnięcie: Tak, operacja miała mandat ONZ; Uzasadnienie odwołujące się do rezolucji Rady Bezpieczeństwa ONZ
- **wos/2023-czerwiec/10.2#2** wzór: Szwajcaria należy do Schengen
  - AI: numer państwa (3); usunięcie błędnego twierdzenia, że Szwajcaria nie należy do strefy Schengen
- **wos/2023-maj/12.2#2** wzór: wydatki > dochody → deficyt
  - AI: Poprawne rozstrzygnięcie: Tak, deficyt jest założony; Uzasadnienie: planowane wydatki są wyższe niż dochody budżetowe
- **wos/2025-czerwiec/17.1#2** wzór: dolna granica kary < 3 lat → występek
  - AI: poprawne rozstrzygnięcie: Nie; odniesienie do dolnej granicy kary za to przestępstwo (rok); porównanie z progiem zbrodni (co najmniej 3 lata pozbawienia wolności)
- **wos/2023-maj/10.1#2** wzór: 2. USA
  - AI: Państwo 2: Stany Zjednoczone (USA) – podano błędnie Wielką Brytanię
- **wos/2025-czerwiec/3.2#2** wzór: uzasadnienie: mała grupa pierwotna, nacisk na zgodność z normami
  - AI: uzasadnienie odwołujące się do cech rodziny jako grupy małej i pierwotnej; odniesienie do obu tekstów; wyjaśnienie, że wpływ normatywny polega na skłanianiu do zachowania zgodnego z oczekiwaniami grupy