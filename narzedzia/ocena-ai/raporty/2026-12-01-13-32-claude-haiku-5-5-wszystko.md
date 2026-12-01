# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T13:32:12.609Z · tokeny 353390/46390 · koszt 0.22 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 152 | 96.7% | 0.0% | 0.7% | 2.6% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia | 40 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia | 29 | 93.1% | 0.0% | 0.0% | 6.9% | 0 |
| geografia | 28 | 92.9% | 0.0% | 0.0% | 7.1% | 0 |
| historia | 27 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos | 28 | 96.4% | 0.0% | 3.6% | 0.0% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 11 | 90.9% | 0.0% | 0.0% | 9.1% | 0 |
| okresl | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| podaj | 43 | 95.3% | 0.0% | 2.3% | 2.3% | 0 |
| porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| rozstrzygnij | 26 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| uzasadnij | 19 | 94.7% | 0.0% | 0.0% | 5.3% | 0 |
| wyjasnij | 30 | 96.7% | 0.0% | 0.0% | 3.3% | 0 |
| wykaz | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 1 | 108 | 98.1% | 0.0% | 0.9% | 0.9% | 0 |
| 2 | 44 | 93.2% | 0.0% | 0.0% | 6.8% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 11 | 90.9% | 0.0% | 0.0% | 9.1% | 0 |
| inna | 141 | 97.2% | 0.0% | 0.7% | 2.1% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/oblicz | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/okresl | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/podaj | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wyjasnij | 10 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/wykaz | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/oblicz | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| chemia/opisz | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/podaj | 8 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/uzasadnij | 8 | 87.5% | 0.0% | 0.0% | 12.5% | 0 |
| chemia/wyjasnij | 1 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/podaj | 9 | 88.9% | 0.0% | 0.0% | 11.1% | 0 |
| geografia/wyjasnij | 17 | 94.1% | 0.0% | 0.0% | 5.9% | 0 |
| geografia/wykaz | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/podaj | 6 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/porownaj | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/rozstrzygnij | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/uzasadnij | 3 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/wyjasnij | 2 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/podaj | 11 | 90.9% | 0.0% | 9.1% | 0.0% | 0 |
| wos/rozstrzygnij | 12 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/uzasadnij | 5 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| biologia/1pkt | 26 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| biologia/2pkt | 14 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/1pkt | 19 | 94.7% | 0.0% | 0.0% | 5.3% | 0 |
| chemia/2pkt | 10 | 90.0% | 0.0% | 0.0% | 10.0% | 0 |
| geografia/1pkt | 17 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| geografia/2pkt | 11 | 81.8% | 0.0% | 0.0% | 18.2% | 0 |
| historia/1pkt | 18 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| historia/2pkt | 9 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| wos/1pkt | 28 | 96.4% | 0.0% | 3.6% | 0.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 3 | 33.3% | 0.0% | 33.3% | 33.3% | 0 |
| nie | 149 | 98.0% | 0.0% | 0.0% | 2.0% | 0 |

## Rozbieżności
- **chemia/2026-styczen/22.2#1** wzór 1/1, AI 0/1 — „CH₃CH₂COOK — kwas propanowy jest najsłabszy, więc jego anion jest najmocniejszą zasadą (największa Kb) i najsilniej hydrolizuje.”
  - AI: Wskazałeś poprawny roztwór (CH₃CH₂COOK) i poprawnie uzasadniłeś, że jego anion ma największą Kb. Jednak sformułowanie „kwas propanowy jest najsłabszy” jest błędne: najsłabszym kwasem spośród podanych kwasów jest kwas propanowy tylko wobec kwasu octowego, ale kwas benzoesowy jest słabszy od obu... w rzeczywistości kwas benzoesowy (pKa ok. 4,2) jest mocniejszy od octowego i propanowego, więc uzasadnienie zawiera błąd merytoryczny i nie jest pełne (brak wskazania, że anion propanianowy jest najsłabiej stabilizowaną zasadą wobec mocniejszego kwasu benzoesowego).
- **chemia/2019-maj-f2015/35#1** wzór 2/2, AI 1/2 — „n(I₂) = 0,0108 · 0,052 = 5,616 · 10⁻⁴ mol = n(wit. C) w 10 cm³. W 100 cm³: 5,616 · 10⁻³ mol. m = 5,616 · 10⁻³ · 176 ≈ 0,99 g.”
  - AI: Metoda jest poprawna: z objętości i stężenia I₂ wyznaczasz liczbę moli, przeliczasz na 100 cm³ roztworu i mnożysz przez masę molową witaminy C, co daje wynik zgodny z kluczem. Jednak uczeń nie podał jednostki objętości w przeliczeniu (0,0108 dm³ bez wyjaśnienia) oraz nie zapisał stechiometrii reakcji 1:1 wprost, a wynik końcowy zapisany jest bez jednostki g w pierwszym zapisie, choć w ostatnim jest już z g.
- **geografia/2024-grudzien/10#3** wzór 1/2, AI 0/2 — „Wiatr wieje od niżu równikowego do wyżów zwrotnikowych, a odchyla go ruch obrotowy Ziemi.”
  - AI: Uczeń podał kierunek ruchu powietrza odwrotny do poprawnego: wiatr wieje od wyżów zwrotnikowych do niżu równikowego, a nie odwrotnie. Wskazanie ruchu obrotowego Ziemi jako przyczyny odchylenia jest poprawne, ale brak poprawnego uwarunkowania barycznego i błędny kierunek wiatru oznaczają brak wymaganych elementów, więc punktów nie przyznaję.
- **geografia/2023-maj/14#2** wzór 1/2, AI 0/2 — „Granit – skała magmowa.”
  - AI: Nazwa skały jest poprawna, ale uczeń nie wyjaśnił jej powstania, a wymagane było wyjaśnienie. Samo określenie 'skała magmowa' to ogólnik, bez informacji o powolnym krzepnięciu magmy głęboko w skorupie i o dużych kryształach.
- **wos/2026-maj/16.2#2** wzór 0/1, AI 1/1 — „ONZ”
  - AI: Uczeń podał skrót ONZ, który oznacza Organizację Narodów Zjednoczonych. Skrót jest poprawnie rozwinięty i merytorycznie równoważny pełnej nazwie z klucza, więc zadanie zostaje zaliczone.

## „Czego zabrakło” — do przeglądu
- **biologia/2023-maj/1.3#2** wzór: przekształcenie pirogronianu w acetylo-CoA; acetylo-CoA jako substrat cyklu Krebsa
  - AI: wskazanie, że kompleks przekształca pirogronian (produkt glikolizy); wskazanie, że powstaje acetylo-CoA, będący substratem cyklu Krebsa
- **biologia/2023-maj/1.3#3** wzór: błędna lokalizacja cyklu Krebsa (macierz mitochondrium)
  - AI: Kompleks działa w macierzy mitochondrialnej, a nie w cytozolu.; Cykl Krebsa zachodzi w macierzy mitochondrialnej, a nie w jądrze komórkowym.
- **biologia/2023-maj/3.2#3** wzór: powiązanie z zapłodnieniem / utrzymanie stałej liczby chromosomów w pokoleniach
  - AI: wyjaśnienia, że zapłodnienie podwaja liczbę chromosomów; wniosku, że dzięki redukcji w mejozie liczba chromosomów gatunku pozostaje stała w kolejnych pokoleniach
- **biologia/2023-maj/4.2#2** wzór: wyrównanie materiału / wykluczenie wpływu innych czynników
  - AI: uzyskanie roślin możliwie podobnych (np. o zbliżonej zawartości chlorofilu); wykluczenie wpływu innych czynników na wynik doświadczenia
- **biologia/2023-maj/5.1#2** wzór: C – regeneracja RuBP
  - AI: C – poprawnie: regeneracja RuBP (zamiast fosforylacji)
- **biologia/2023-maj/5.1#3** wzór: A – karboksylacja; B – redukcja
  - AI: A – karboksylacja (wiązanie CO₂ z RuBP) zamiast glikolizy; B – redukcja (PGA do aldehydu 3-fosfoglicerynowego) zamiast fotolizy wody
- **biologia/2024-maj/2#2** wzór: funkcja rybonukleazy (rozkład RNA z hybrydy)
  - AI: Funkcja obszaru o aktywności rybonukleazy: hydroliza (rozkład) RNA z hybrydy RNA-DNA, aby powstała druga nić DNA.
- **biologia/2024-maj/2#3** wzór: rybonukleaza rozkłada RNA, a nie syntetyzuje
  - AI: Rybonukleaza rozkłada (hydrolizuje) RNA w hybrydzie RNA-DNA, a nie syntetyzuje RNA wirusa.; Brak wyjaśnienia, że rozkład RNA jest potrzebny do powstania drugiej nici DNA.
- **biologia/2024-maj/2#4** wzór: funkcja polimerazy; funkcja rybonukleazy
  - AI: Polimeraza syntetyzuje DNA na matrycy RNA (a następnie drugą nić DNA na matrycy DNA).; Rybonukleaza hydrolizuje (rozkłada) RNA w hybrydzie RNA-DNA, dzięki czemu powstaje druga nić DNA.
- **biologia/2024-maj/12.1#2** wzór: wydzielanie Cl⁻ i osmotyczny wypływ wody do światła jelita
  - AI: wydzielanie jonów Cl⁻ przez zakażone komórki enterocytów; osmotyczne przechodzenie wody do światła jelita za jonami chlorkowymi
- **biologia/2024-maj/17.2#2** wzór: funkcja antykodonu
  - AI: Funkcja antykodonu: komplementarne wiązanie się z kodonem mRNA, zapewniające wstawienie właściwego aminokwasu.
- **biologia/2024-maj/12.1#3** wzór: zatrzymywanie wody przez niestrawione disacharydy; wydzielanie Cl⁻
  - AI: zanik mikrokosmków i niedobór disacharydaz; niestrawione disacharydy zatrzymujące wodę osmotycznie w świetle jelita; wydzielanie jonów Cl⁻ przez zakażone komórki i osmotyczne przechodzenie wody do jelita
- **biologia/2024-maj/17.2#3** wzór: funkcja ramienia akceptorowego; funkcja antykodonu
  - AI: ramię akceptorowe przyłącza aminokwas (koniec 3′); antykodon komplementarnie wiąże się z kodonem mRNA, zapewniając wstawienie właściwego aminokwasu
- **biologia/2025-maj/1.2#2** wzór: struktura III-rzędowa – jeden łańcuch
  - AI: Rozstrzygnięcia: struktura III-rzędowa.; Poprawnego uzasadnienia: rybonukleaza to jeden łańcuch polipeptydowy, więc mostki są wewnątrzłańcuchowe.
- **biologia/2025-maj/1.2#3** wzór: uzasadnienie (jeden łańcuch polipeptydowy)
  - AI: uzasadnienie, że rybonukleaza jest jednym łańcuchem polipeptydowym; wyjaśnienie, że mostki powstają w obrębie tego samego łańcucha, a struktura IV-rzędowa wymagałaby kilku łańcuchów
- **biologia/2025-maj/2.2#3** wzór: cecha wspólna: dwie błony / własne DNA / rybosomy 70S
  - AI: cecha wspólna dla wszystkich pięciu form plastydów, np. otoczenie dwiema błonami, obecność własnego DNA lub rybosomów 70S
- **biologia/2025-maj/3.2#3** wzór: strefa wydłużania
  - AI: strefa wydłużania (elongacyjna) jako strefa, w której zachodzi wzrost wygięciowy
- **biologia/2024-czerwiec/19.1#2** wzór: p = 0,7; 2pq = 0,42
  - AI: Poprawna wartość p = 0,7 (częstość allelu B, wyliczona jako 1 − 0,3).; Poprawny wynik częstości heterozygot 2pq = 0,42.
- **biologia/2024-czerwiec/14.2#2** wzór: powiązanie z dostępnością wody / oszczędzaniem wody na lądzie
  - AI: wyjaśnienie, że zwierzęta wodne mają dostęp do dużej ilości wody, która rozcieńcza amoniak; informacja, że zwierzęta lądowe muszą oszczędzać wodę; przekształcenie amoniaku w mocznik lub kwas moczowy jako mniej toksyczne, wydalane z małą ilością wody
- **biologia/2025-czerwiec/14.1#2** wzór: HIV niszczy limfocyty T pomocnicze (CD4)
  - AI: HIV niszczy limfocyty T pomocnicze (nie B); osłabiona odporność komórkowa nie utrzymuje prątków w stanie uśpienia
- **biologia/2025-czerwiec/14.1#3** wzór: zniszczenie limfocytów T pomocniczych
  - AI: wskazanie, że HIV niszczy limfocyty T pomocnicze; związek z brakiem kontroli nad prątkami w stanie uśpienia i ich namnażaniem się
- **biologia/2026-maj/15.2#2** wzór: RNA jako materiał genetyczny HCV, synteza cDNA do PCR
  - AI: Informacji, że materiałem genetycznym HCV jest RNA, a PCR namnaża DNA.; Wskazania, że odwrotna transkryptaza syntetyzuje cDNA na matrycy RNA wirusa.
- **chemia/2026-maj/24#2** wzór: projekt 2: –NO₂ kieruje w meta, –Cl w orto/para
  - AI: Wskazanie właściwego projektu 2 (nitrowanie → chlorowanie → redukcja).; Poprawne uzasadnienie: grupa –NO₂ kieruje kolejny podstawnik w położenie meta, a –Cl kieruje w położenie orto/para.
- **chemia/2026-maj/24#3** wzór: uzasadnienie (kierujący wpływ grupy –NO₂)
  - AI: uzasadnienie wyboru projektu 2; wskazanie, że grupa –NO₂ kieruje kolejny podstawnik w położenie meta; informacja, że –Cl kieruje w położenie orto/para, więc w projekcie 1 produktem nie byłby meta
- **chemia/2015-maj-f2015/5.1#2** wzór: hybrydyzacja sp²
  - AI: Hybrydyzacja atomu S: sp² (podano błędnie sp³)
- **chemia/2026-styczen/22.2#2** wzór: CH₃CH₂COOK – największa Kb anionu
  - AI: Poprawny wybór: CH₃CH₂COOK (najwyższe pH).; Poprawne uzasadnienie Kb: grupa etylowa jest elektronodonorowa, więc zwiększa gęstość elektronową na grupie karboksylowej i zasadowość anionu; kwas benzoesowy jest mocniejszy niż kwas propanowy, więc jego anion ma mniejszą Kb.
- **chemia/2016-maj-f2015/24.2#2** wzór: A – kwas propanowy
  - AI: A: kwas propanowy (uczeń podał propanal)
- **chemia/2016-maj-f2015/30#2** wzór: ceglasty osad z Cu(OH)₂
  - AI: opis zachowania aldehydu cynamonowego wobec Cu(OH)₂ na gorąco: powstaje ceglasty osad (Cu₂O)
- **chemia/2016-maj-f2015/30#3** wzór: odbarwienie bromu; ceglasty osad
  - AI: Odbarwienie bromu w reakcji z wiązaniem C=C aldehydu cynamonowego; Ceglasty osad Cu₂O przy redukcji Cu(OH)₂ na gorąco
- **chemia/2017-maj-f2015/1.3#2** wzór: tlenek na maksymalnym stopniu utlenienia: CrO₃
  - AI: Wzór tlenku Z na maksymalnym stopniu utlenienia chromu: CrO₃ (zamiast Cr₂O₃)
- **chemia/2022-grudzien/1.2#2** wzór: O: n=2, l=1; Mn: n=3, l=2
  - AI: X1: poprawna liczba l = 1 (podpowłoka 2p z niesparowanymi elektronami) zamiast l = 0; X3: poprawne n = 3 i l = 2 (podpowłoka 3d) zamiast n = 4, l = 0
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Poprawne rozstrzygnięcie: roztwór nasycony z osadem (w 150 g wody rozpuszcza się tylko 30 g CuSO₄).; Poprawne obliczenie Cp z masy faktycznie rozpuszczonej: 30 g / (150 g + 30 g) · 100% ≈ 16,7%.
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: Masa substancji rozpuszczonej: w 150 g wody rozpuszcza się 30 g CuSO₄ (20 g na 100 g wody), a nie 70 g.; Masa roztworu: 150 g wody + 30 g rozpuszczonej soli = 180 g, a nie 220 g.; Poprawny wynik: Cp = 30/180 · 100% ≈ 16,7%.
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: Wyrażenie na stałą równowagi Kc dla reakcji N₂ + 3H₂ ⇌ 2NH₃; Stężenia równowagowe wyliczone z bilansu reakcji i ze spadku ciśnienia do 75%; Poprawny wynik Kc ≈ 14,8 (dm⁶·mol⁻²)
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: Poprawne wyrażenie na Kc z wykładnikami: Kc = [NH₃]²/([N₂]·[H₂]³); Poprawny wynik Kc ≈ 14,8 (dm⁶·mol⁻²)
- **chemia/2024-maj/27#2** wzór: podstawienie w grupie CH₃ (warunki: światło)
  - AI: Produkt reakcji: bromek benzylowy z podstawieniem atomu Br w grupie CH₃ (BrCH₂–C₆H₄–NH₂), a nie podstawienie w pierścieniu.
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: przeliczenie liczby moli witaminy C na całą próbkę (współczynnik 100/10 = 10); poprawna masa witaminy C w próbce ok. 0,99 g
- **geografia/2026-maj/6.1#2** wzór: naprzemianległe piaskowce i łupki; łupki nasiąknięte wodą jako powierzchnia poślizgu
  - AI: budowa fliszu: naprzemianległe piaskowce i łupki; łupki chłoną wodę i stają się śliską powierzchnią poślizgu; nachylone warstwy zsuwają się po stoku
- **geografia/2026-maj/6.1#3** wzór: rola łupków / wody jako powierzchni poślizgu
  - AI: wskazanie naprzemianległych piaskowców i łupków jako budowy fliszu; wyjaśnienie roli łupków, które chłoną wodę i stają się śliską powierzchnią poślizgu; odniesienie do zsuwania się nachylonych warstw po stoku
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: Obliczenie liczby moli H₂ wydzielonego przez Mg (8 mol Mg daje 8 mol H₂) i Cu, który z HCl nie reaguje.; Wyznaczenie liczby moli Al, który daje 8 mol H₂ (1,5 mol H₂ na 1 mol Al, czyli 16/3 mol Al).; Obliczenie masy Al (ok. 144 g) i masy mieszaniny (384 g) oraz wynik zapisany jako 37,5%.
- **geografia/2025-maj/6#2** wzór: połączenie dwóch lodowców i ich moren bocznych
  - AI: połączenie dwóch lodowców dolinnych; zlanie się moren bocznych w jeden wał niesiony środkiem lodowca
- **geografia/2026-maj/10.1#2** wzór: wyjaśnienie dla stacji B (strefa zbieżności, deszcze zenitalne)
  - AI: wyjaśnienia wysokich opadów na stacji B (w głębi lądu latem dociera strefa zbieżności z deszczami zenitalnymi); nazwy prądu Benguelskiego lub wyjaśnienia mechanizmu chłodzenia powietrza i hamowania parowania
- **geografia/2026-maj/10.1#3** wzór: zimny prąd przy A; deszcze zenitalne przy B
  - AI: Wyjaśnienia roli zimnego prądu Benguelskiego (chłodzenie powietrza, hamowanie parowania) na stacji A; Wskazania strefy zbieżności i deszczów zenitalnych jako przyczyny opadów na stacji B; Poprawnego uzasadnienia różnicy opadów zamiast ogólnej i błędnej zależności od wysokości
- **geografia/2023-czerwiec/1.2#2** wzór: wyrównywanie brzegu przez fale i prąd przybrzeżny (pływy na Bałtyku są znikome)
  - AI: wzmiankę o prądzie przybrzeżnym jako czynniku wyrównującym brzeg od strony morza; poprawne wskazanie, że w zatoce słabe są także prądy (nie tylko fale); błędne przypisanie wyrównywania brzegu pływom
- **geografia/2026-maj/10.3#2** wzór: spadek retencji, szybki odpływ w porze deszczowej
  - AI: wyjaśnienie spadku retencji po wylesieniu; szybki spływ wody w porze deszczowej; niedobór wody w porze suchej, czyli obniżenie niżówek
- **geografia/2024-grudzien/10#2** wzór: uwarunkowanie astronomiczne – siła Coriolisa
  - AI: uwarunkowanie astronomiczne: ruch obrotowy Ziemi (siła Coriolisa) odchylający wiatr na N w prawo, na S w lewo; wyjaśnienia powstania pasatów NE i SE
- **geografia/2024-grudzien/10#3** wzór: kierunek: od wyżu do niżu
  - AI: Poprawne uwarunkowanie baryczne: wiatr wieje od wyżu zwrotnikowego do niżu równikowego (uczeń podał odwrotnie); Uwarunkowanie astronomiczne nie zostało rozwinięte: brak wyjaśnienia, że siła Coriolisa odchyla wiatr na północy w prawo, a na południu w lewo (stąd pasaty NE i SE)
- **geografia/2023-maj/14#2** wzór: wyjaśnienie powstania: powolne krzepnięcie magmy w głębi skorupy
  - AI: wyjaśnienie powstania: powolne krzepnięcie magmy głęboko w skorupie; informacja o dużych, widocznych kryształach (struktura jawnokrystaliczna, skała głębinowa)
- **geografia/2023-maj/14#3** wzór: nazwa: granit; powstanie: głębinowe, powolne krzepnięcie
  - AI: Poprawna nazwa skały: granit; Wyjaśnienie, że magma krzepnie powoli głęboko w skorupie; Informacja, że minerały tworzą duże, widoczne kryształy
- **geografia/2024-czerwiec/28#2** wzór: druga cecha (np. wysokie opady, duże spadki rzek)
  - AI: Brak wyjaśnienia, że rzeki muszą mieć duże przepływy (zasobność w wodę).; Brak drugiej cechy środowiska, np. wysokich opadów lub dużych spadków rzek.
- **geografia/2024-grudzien/30#2** wzór: szybki rozwój gospodarek wschodzących
  - AI: szybki rozwój gospodarczy krajów wschodzących (np. Chin, Indii); przeniesienie produkcji do krajów wschodzących; wolniejszy wzrost PKB krajów G7
- **geografia/2023-maj/27#2** wzór: wyjaśnienie wpływu czynnika na edukację
  - AI: wyjaśnienie, jak wojny i niestabilność ograniczają dostęp do edukacji (np. zniszczenie szkół, przerwy w nauce, zagrożenie bezpieczeństwa uczniów, uchodźstwo)
- **geografia/2026-styczen/24#2** wzór: Australia: suchy klimat → przewaga pastwisk
  - AI: Australia: suchy klimat w większości kraju; Australia: dominują pastwiska (wypas owiec); Australia: uprawy ograniczone do płd.-wsch. części kraju; Dania: wzmianka o umiarkowanym klimacie
- **historia/2025-maj/4#2** wzór: B – benedyktyni
  - AI: B: benedyktyni (zamiast cystersów)
- **historia/2025-maj/4#3** wzór: A – franciszkanie; B – benedyktyni
  - AI: A: franciszkanie (uczeń podał dominikanie); B: benedyktyni (uczeń podał cystersi)
- **historia/2026-maj/18.2#2** wzór: uzasadnienie: Wersal 1919 vs Poczdam 1945
  - AI: wskazanie, że znaczek upamiętnia traktat wersalski (1919); wskazanie, że dokument dotyczy postanowień konferencji poczdamskiej (1945); odwołanie do treści dokumentu, np. granicy na Odrze, Gdańska lub administracji polskiej na części Prus Wschodnich
- **historia/2026-maj/18.2#3** wzór: dokument dotyczy konferencji poczdamskiej
  - AI: Poprawna nazwa konferencji: poczdamska (1945), a nie jałtańska; Odniesienie do treści dokumentu, np. granicy na Odrze i Nysie, Gdańska lub administracji polskiej na Prusach Wschodnich
- **historia/2026-czerwiec/7#2** wzór: uzasadnienie cechą stylu (ostrołuki, witraże)
  - AI: uzasadnienie wyboru cechą stylu gotyckiego (np. witraże, ostrołuki) odwołujące się do tekstu źródłowego
- **historia/2024-maj/24#2** wzór: mapa: Czechosłowacja 1968, tekst: Węgry 1956
  - AI: Rozstrzygnięcie 'Nie' - uczeń napisał 'Tak'.; Wskazanie, że tekst dotyczy powstania węgierskiego (1956), a nie Praskiej Wiosny.; Uzasadnienie odwołujące się do treści mapy i tekstu.
- **historia/2023-maj/7#2** wzór: drugi styl: renesans z cechą
  - AI: Drugi styl musi być renesansem (np. okna półkoliste lub prostokątne, równowaga poziomu i pionu, wieża z hełmem), a nie barokiem
- **historia/2023-maj/7#3** wzór: widoczne cechy obu stylów
  - AI: cecha stylu gotyckiego (np. ostrołukowe okna, przypory, strzelistość); cecha stylu renesansowego (np. półkolisте okna, równowaga poziomu i pionu, wieża z hełmem)
- **historia/2024-grudzien/5.1#2** wzór: ekskomunika Henryka IV i Canossa
  - AI: wskazanie treści dokumentu: wyższość papieża nad cesarzem (Dictatus papae); wskazanie reakcji Henryka IV i jego ekskomuniki; wskazanie skutku: upokorzenie cesarza w Canossie (1077)
- **historia/2025-czerwiec/23#2** wzór: nawiązanie do WRON i stanu wojennego
  - AI: nawiązanie do WRON (Wojskowej Rady Ocalenia Narodowego) i gen. Jaruzelskiego; odniesienie do wprowadzenia stanu wojennego 13 XII 1981 r.; wskazanie, że atak jest skierowany przeciw władzy komunistycznej, co świadczy o opozycyjnym źródle
- **historia/2026-maj/22#2** wzór: Polska odrzuciła udział pod presją ZSRS
  - AI: odwołanie do wykresu: obecność krajów spoza Europy (Chiny, Filipiny, Etiopia); poprawna przyczyna: Polska odrzuciła plan Marshalla pod presją ZSRS, a nie została pominięta przez USA
- **historia/2025-maj/21.2#2** wzór: COP (źródło 1) – lata 30., okres sanacji
  - AI: Wskazanie Źródła 1 jako inwestycji z czasów sanacji (COP); Uzasadnienie odwołujące się do treści źródeł; Poprawna data rozpoczęcia budowy Gdyni (przed 1926 r.)
- **historia/2024-grudzien/4#2** wzór: oba – Bolesław Chrobry
  - AI: Rozstrzygnięcie, że oba źródła dotyczą tego samego władcy (Bolesława Chrobrego); Uzasadnienie oparte na źródłach: syn poganina i chrześcijanki z napisu nagrobnego oraz zjazd gnieźnieński i korona nałożona przez Ottona III
- **historia/2026-czerwiec/26#2** wzór: różnica w ocenie powstania
  - AI: różnica między opiniami Bartoszewskiego i Danysza
- **wos/2024-maj/17.4#2** wzór: ETPC – Rada Europy
  - AI: Wskazania, że ETPC należy do systemu ochrony praw człowieka Rady Europy, a nie do systemu UE; Poprawnej informacji o przynależności organizacyjnej (zamiast błędnego wskazania ONZ)
- **wos/2024-maj/17.4#3** wzór: wskazanie ETPC (Rada Europy)
  - AI: Wskazania instytucji spoza systemu instytucjonalnego UE (np. Europejskiego Trybunału Praw Człowieka).; Uzasadnienia, że działa ona w ramach innej organizacji (np. Rady Europy).
- **wos/2026-maj/16.2#2** wzór: pełna nazwa (polecenie wymaga pełnej nazwy)
  - AI: —
- **wos/2026-maj/16.2#3** wzór: Organizacja Narodów Zjednoczonych
  - AI: Pełna polska nazwa organizacji: Organizacja Narodów Zjednoczonych
- **wos/2026-czerwiec/17.1#2** wzór: reprywatyzacja
  - AI: Poprawna nazwa: reprywatyzacja
- **wos/2024-maj/14.2#2** wzór: Kodeks cywilny
  - AI: Poprawna nazwa kodeksu: Kodeks cywilny
- **wos/2024-czerwiec/3.2#2** wzór: druga nazwa normy
  - AI: Drugi rodzaj normy społecznej, np. normy moralne/etyczne lub religijne.
- **wos/2026-czerwiec/13.2#2** wzór: uzasadnienie z nazwą organu (NIK)
  - AI: Nazwa organu konstytucyjnego (Najwyższa Izba Kontroli) w uzasadnieniu; Odwołanie do przepisu Konstytucji i do treści tekstu źródłowego
- **wos/2024-czerwiec/2.1#2** wzór: koczowniczy tryb życia / przemieszczanie się ze stadami
  - AI: wskazanie koczowniczego trybu życia; odwołanie do przemieszczania się ludzi w związku z hodowlą zwierząt; powiązanie cech z tekstem
- **wos/2024-maj/16.2#2** wzór: tak – rezolucja RB ONZ
  - AI: Poprawne rozstrzygnięcie: tak, operacja była prowadzona na podstawie mandatu ONZ.; Uzasadnienie wskazujące na rezolucję Rady Bezpieczeństwa ONZ.
- **wos/2023-maj/12.2#2** wzór: wydatki > dochody → deficyt
  - AI: Poprawne rozstrzygnięcie: tak, deficyt jest założony.; Odwołanie do danych z dokumentu: planowane wydatki są wyższe niż dochody budżetowe.
- **wos/2023-czerwiec/10.2#2** wzór: Szwajcaria należy do Schengen
  - AI: numer państwa (3) przy nazwie Szwajcaria; poprawne uzasadnienie: Szwajcaria nie należy do strefy euro; usunięcie błędnej informacji, że Szwajcaria nie należy do strefy Schengen
- **wos/2025-czerwiec/17.1#2** wzór: dolna granica kary < 3 lat → występek
  - AI: Rozstrzygnięcie 'Nie' zamiast 'Tak'; Odniesienie do dolnej granicy kary (rok) i porównanie z progiem 3 lat
- **wos/2023-maj/10.1#2** wzór: 2. USA
  - AI: Stany Zjednoczone (USA) jako drugie państwo – zamiast tego podano Wielką Brytanię
- **wos/2025-czerwiec/3.2#2** wzór: uzasadnienie: mała grupa pierwotna, nacisk na zgodność z normami
  - AI: wskazanie, że rodzina jest grupą małą i pierwotną; wyjaśnienie, że w takiej grupie łatwiej skłonić jednostkę do zachowania zgodnego z oczekiwaniami grupy; odwołanie do obu tekstów