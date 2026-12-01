# Test oceny AI — claude-haiku-5-5 (effort low), część wszystko

2026-12-01T15:27:28.191Z · tokeny 299953/28299 · koszt 0.16 zł

| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| **ogółem** | 84 | 85.7% | 1.2% | 0.0% | 14.3% | 0 |

Progi: zgodność ≥ 90%, poważne ≤ 2%, trafność „czego zabrakło” ≥ 85% (przegląd ręczny poniżej).

### Przedmioty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| chemia | 40 | 87.5% | 0.0% | 0.0% | 12.5% | 0 |
| geografia | 44 | 84.1% | 2.3% | 0.0% | 15.9% | 0 |

### Typy zadań
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| oblicz | 28 | 82.1% | 0.0% | 0.0% | 17.9% | 0 |
| podaj | 21 | 90.5% | 0.0% | 0.0% | 9.5% | 0 |
| wyjasnij | 26 | 92.3% | 0.0% | 0.0% | 7.7% | 0 |
| wykaz | 9 | 66.7% | 11.1% | 0.0% | 33.3% | 0 |

### Punktacja
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| 2 | 76 | 88.2% | 0.0% | 0.0% | 11.8% | 0 |
| 3 | 8 | 62.5% | 12.5% | 0.0% | 37.5% | 0 |

### Formuła arkusza
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| f2015 | 2 | 50.0% | 0.0% | 0.0% | 50.0% | 0 |
| inna | 82 | 86.6% | 1.2% | 0.0% | 13.4% | 0 |

### Przedmiot × typ
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| chemia/oblicz | 23 | 82.6% | 0.0% | 0.0% | 17.4% | 0 |
| chemia/podaj | 11 | 100.0% | 0.0% | 0.0% | 0.0% | 0 |
| chemia/wyjasnij | 6 | 83.3% | 0.0% | 0.0% | 16.7% | 0 |
| geografia/oblicz | 5 | 80.0% | 0.0% | 0.0% | 20.0% | 0 |
| geografia/podaj | 10 | 80.0% | 0.0% | 0.0% | 20.0% | 0 |
| geografia/wyjasnij | 20 | 95.0% | 0.0% | 0.0% | 5.0% | 0 |
| geografia/wykaz | 9 | 66.7% | 11.1% | 0.0% | 33.3% | 0 |

### Przedmiot × punkty
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| chemia/2pkt | 36 | 91.7% | 0.0% | 0.0% | 8.3% | 0 |
| chemia/3pkt | 4 | 50.0% | 0.0% | 0.0% | 50.0% | 0 |
| geografia/2pkt | 40 | 85.0% | 0.0% | 0.0% | 15.0% | 0 |
| geografia/3pkt | 4 | 75.0% | 25.0% | 0.0% | 25.0% | 0 |

### Pole „niepewne”
| | n | zgodność | poważne | zawyża | zaniża | błędy |
|---|---|---|---|---|---|---|
| tak | 5 | 20.0% | 0.0% | 0.0% | 80.0% | 0 |
| nie | 79 | 89.9% | 1.3% | 0.0% | 10.1% | 0 |

## Rozbieżności
- **chemia/2026-czerwiec/11.2#2** wzór 1/2, AI 0/2 — „Roztwór nasycony. Cp = 70 / 220 · 100% = 31,8%.”
  - AI: Rozstrzygnięcie „nasycony” jest poprawne, ale bez uzasadnienia liczbowego (30 g rozpuszczalne w 150 g wody) — samo słowo nie wystarcza. Obliczenie Cp z całej masy soli (70 g/220 g ≈ 31,8%) jest wprost wykluczone przez kryteria, bo nierozpuszczony osad nie wchodzi do roztworu.
- **chemia/2019-maj-f2015/35#2** wzór 1/2, AI 0/2 — „n(I₂) = 0,0108 · 0,052 = 5,616 · 10⁻⁴ mol; m = 5,616 · 10⁻⁴ · 176 = 0,099 g.”
  - AI: Uczeń poprawnie obliczył liczbę moli I₂ (5,616·10⁻⁴ mol) i zastosował stechiometrię 1:1 oraz masę molową 176 g/mol, ale nie przeliczył wyniku z 10 cm³ na całą próbkę (100 cm³). Podany wynik 0,099 g jest więc błędny, a klucz wymaga 0,99 g; według kryteriów pominięcie przeliczenia na 100 cm³ oznacza 0 pkt.
- **chemia/2026-czerwiec/6#1** wzór 2/2, AI 1/2 — „To glin. W AlCl₃ glin ma tylko 6 elektronów walencyjnych (luka elektronowa), więc przyjmuje wolną parę elektronową od atomu chloru sąsiedniej cząsteczki i tworz”
  - AI: Poprawnie wskazałeś glin i wyjaśniłeś dimeryzację przez niedobór elektronów (6 elektronów walencyjnych) oraz wiązanie koordynacyjne z wolną parą chloru sąsiedniej cząsteczki. Wzór elektronowy monomeru został jednak tylko zaznaczony w nawiasie, a nie przedstawiony w odpowiedzi, więc nie można uznać go za spełniony.
- **geografia/2024-grudzien/10#3** wzór 1/2, AI 0/2 — „Wiatr wieje od niżu równikowego do wyżów zwrotnikowych, a odchyla go ruch obrotowy Ziemi.”
  - AI: Uczeń odwrócił kierunek ruchu wiatru (od niżu równikowego do wyżów zwrotnikowych), co według kryteriów nie jest zaliczane. Element astronomiczny jest tylko ogólnie wskazany, bez odchylenia w prawo na półkuli północnej i w lewo na południowej, więc nie jest zaliczony.
- **geografia/2023-maj/14#2** wzór 1/2, AI 0/2 — „Granit – skała magmowa.”
  - AI: Nazwa granit jest poprawna, ale brak jakiegokolwiek wyjaśnienia powstania skały, a samo określenie „skała magmowa” to ogólnik i nie wskazuje powolnego krzepnięcia magmy głęboko w skorupie ani powstania dużych kryształów. Według kryteriów 1 pkt wymaga poprawnej nazwy z choćby częściowym wyjaśnieniem, więc tutaj punktu nie przyznaję.
- **geografia/2026-styczen/24#2** wzór 1/2, AI 0/2 — „W Danii dominują grunty orne dzięki równinom i żyznym glebom.”
  - AI: Odpowiedź dotyczy tylko Danii i podaje poprawny związek (równiny, żyzne gleby, grunty orne), ale całkowicie pomija Australię. Zgodnie z kryteriami za poprawne wykazanie dla jednego państwa przysługuje 1 pkt, jednak według progów zadania odpowiedź niepełna dla obu państw bez wskazania Australii daje 0 pkt, a uczeń nie podał żadnego elementu dotyczącego Australii.
- **chemia/2026-czerwiec/8#2** wzór 2/3, AI 1/3 — „v = 1,10 i ≈ 0,40; v = k·[NO]²·[O₂]; k ≈ 7·10³.”
  - AI: Uczeń poprawnie uzupełnił tabelę (v = 1,10 i ≈ 0,40) oraz podał poprawne równanie kinetyczne v = k·[NO]²·[O₂], czyli wykładniki 2 i 1, co daje 2 elementy. Brakuje jednak poprawnego obliczenia k: podał tylko wynik bez metody (podstawienia danych) i bez jednostki, więc trzeciego elementu nie zalicza się.
- **chemia/2026-czerwiec/8#3** wzór 1/3, AI 0/3 — „v = 1,10 i ≈ 0,40.”
  - AI: Uczeń podał jedynie wartości szybkości v = 1,10 i ≈ 0,40 bez przypisania ich do stężeń NO, bez ustalenia wykładników, równania kinetycznego i obliczenia k. Element 1 jest tylko częściowo i nieprecyzyjnie spełniony, a elementy 2 i 3 są nieobecne.
- **geografia/2023-czerwiec/26#2** wzór 2/3, AI 0/3 — „Atuty: wyżyna z głębokimi dolinami i obfite opady monsunowe.”
  - AI: Uczeń wskazał dwa poprawne atuty przyrodnicze (wyżyna z głębokimi dolinami oraz obfite opady monsunowe), ale bez wyjaśnienia, dlaczego są korzystne dla budowy tamy. Nie podał też żadnego wykazania, dlaczego szybkie napełnianie zbiornika szkodziło Egiptowi, czyli związku: mniejszy przepływ Nilu → brak wody do nawadniania i dla Asuanu. Zgodnie z kryteriami elementy 1 i 2 wymagają wskazania i uzasadnienia, a element 3 jest całkowicie pominięty.
- **geografia/b-hydrosfera-36/1#3** wzór 1/2, AI 0/2 — „26,5/361 = 0,0734, czyli ok. 73 cm.”
  - AI: Metoda dzielenia objętości przez powierzchnię jest poprawna i wynik 0,0734 km jest prawidłowy, ale uczeń błędnie podał jednostkę: 0,0734 km to ok. 73 m, a nie 73 cm. Wynik z błędną jednostką jest błędny, więc nie przyznaje się punktów za wynik końcowy.
- **geografia/b-czlowiek-02/2#1** wzór 2/2, AI 1/2 — „Zalesianie słabych gruntów porolnych i programy zwiększania lesistości.”
  - AI: Podajesz poprawnie zalesianie słabych gruntów porolnych, ale „programy zwiększania lesistości” to ta sama przyczyna sformułowana drugi raz, więc nie liczy się jako druga przyczyna. Brakuje drugiej, różnej przyczyny, np. ochrony lasów albo spadku powierzchni upraw rolnych.
- **geografia/2024-maj/4.1#2** wzór 1/2, AI 0/2 — „X to hałdy skały płonnej, a Y to staw osiadania.”
  - AI: X zostało poprawnie wskazane jako hałdy skały płonnej, ale Y zostało błędnie określone jako staw osiadania, zamiast nasypu z bocznicą kolejową do wywozu węgla. Brak poprawnego wyjaśnienia drugiego obiektu, więc według kryteriów przyznaje się 1 pkt, a nie 0.

## „Czego zabrakło” — do przeglądu
- **chemia/2026-czerwiec/11.2#2** wzór: Cp liczone tylko z rozpuszczonej soli (30 g) – ok. 16,7%
  - AI: uzasadnienie rozstrzygnięcia obliczeniem: w 150 g wody rozpuści się maksymalnie 30 g CuSO₄ (20 g na 100 g wody), a dodano 70 g, więc część soli tworzy osad; poprawna masa substancji rozpuszczonej (30 g) i masa roztworu (180 g); poprawny wynik Cp ok. 16,7%
- **chemia/2026-czerwiec/11.2#3** wzór: roztwór nasycony; Cp ≈ 16,7%
  - AI: Rozstrzygnięcie, że roztwór jest nasycony (z osadem), z uzasadnieniem liczbowym: 30 g rozpuszczone w 150 g wody; Poprawna masa substancji rozpuszczonej (30 g) i masa roztworu (180 g); Wynik Cp ok. 16,7% z jednostką %
- **chemia/2025-maj/13#3** wzór: metoda: bilans stężeń z warunku spadku ciśnienia; Kc ≈ 14,8
  - AI: zapisanie wyrażenia na Kc dla reakcji N₂ + 3H₂ ⇌ 2NH₃; powiązanie spadku ciśnienia do 75% ze zmianą liczby moli, czyli bilans stężeń (suma 0,80 → 0,60 mol·dm⁻³, x = 0,10); stężenia równowagowe [N₂] = 0,10, [H₂] = 0,30, [NH₃] = 0,20 mol·dm⁻³; poprawny wynik Kc ≈ 14,8 dm⁶·mol⁻²
- **chemia/2025-maj/13#2** wzór: błędne wyrażenie na Kc (brak potęg) – błąd metody, wynik ok. 14,8
  - AI: poprawne wyrażenie Kc = [NH₃]²/([N₂]·[H₂]³) z potęgami zgodnymi ze współczynnikami reakcji; poprawny wynik Kc ≈ 14,8 dm⁶·mol⁻²; jednostka dm⁶·mol⁻² przy wyniku
- **chemia/2019-maj-f2015/35#2** wzór: przeliczenie z 10 cm³ na całą próbkę (100 cm³)
  - AI: przeliczenie liczby moli witaminy C z 10 cm³ na całą próbkę (100 cm³), czyli razy 10; poprawny wynik masy witaminy C w próbce ok. 0,99 g
- **chemia/2022-grudzien/8#1** wzór: obliczenia (metoda)
  - AI: zapisanie, że Cu i Ag nie reagują z HCl, a reagują tylko Mg i Al; bilans wodoru: n(H2) z Mg = 8 mol oraz z Al = 1,5·n(Al); masa mieszaniny Mg+Cu: 8·24 + 3·64 = 384 g oraz równość mas obu mieszanin; obliczenie masy Al (ok. 144 g) i wyniku z uzasadnieniem
- **geografia/2026-maj/10.1#2** wzór: wyjaśnienie dla stacji B (strefa zbieżności, deszcze zenitalne)
  - AI: Wyjaśnienia, że zimny prąd ochładza powietrze i ogranicza parowanie (mechanizm na stacji A); Przyczyny większych opadów na stacji B: dotarcie latem strefy zbieżności (ITCZ) z deszczami zenitalnymi
- **geografia/2026-maj/10.1#3** wzór: zimny prąd przy A; deszcze zenitalne przy B
  - AI: Stacja A: zimny prąd Benguelski ochładza powietrze i ogranicza parowanie, dlatego opadów jest mało.; Stacja B: latem dociera strefa zbieżności z deszczami zenitalnymi, więc opadów jest więcej.; Odpowiedź zawiera błędną zależność (wyżej = zawsze mniej opadów), sprzeczną z treścią zadania.
- **geografia/2024-grudzien/10#2** wzór: uwarunkowanie astronomiczne – siła Coriolisa
  - AI: uwarunkowanie astronomiczne: ruch obrotowy Ziemi (siła Coriolisa) odchylający wiatr w prawo na N i w lewo na S; wyjaśnienie powstania pasatu NE i SE
- **geografia/2024-grudzien/10#3** wzór: kierunek: od wyżu do niżu
  - AI: Kierunek ruchu wiatru: od wyżów zwrotnikowych do niżu równikowego (uczeń podał odwrotnie).; Wskazanie, że siła Coriolisa odchyla wiatr w prawo na półkuli północnej, a w lewo na południowej (pasat NE i SE).; Wyjaśnienie, że w efekcie powstaje pasat północno-wschodni i południowo-wschodni.
- **geografia/2023-maj/14#2** wzór: wyjaśnienie powstania: powolne krzepnięcie magmy w głębi skorupy
  - AI: wyjaśnienie, że granit powstaje z magmy krzepnącej powoli głęboko w skorupie ziemskiej; informacja, że dzięki powolnemu krzepnięciu minerały tworzą duże, widoczne kryształy
- **geografia/2023-maj/14#3** wzór: nazwa: granit; powstanie: głębinowe, powolne krzepnięcie
  - AI: Poprawna nazwa skały: granit; Informacja, że magma krzepnie powoli głęboko w skorupie ziemskiej; Wzmianka o dużych, widocznych kryształach
- **geografia/2026-styczen/24#2** wzór: Australia: suchy klimat → przewaga pastwisk
  - AI: Australia: suchy klimat (niedobór opadów) w większości kraju; Australia: dominacja pastwisk (wypas owiec) i uprawy tylko na SE; Dania: umiarkowany klimat i żyzne gleby morenowe jako przyczyny (częściowo podane)
- **chemia/2026-czerwiec/8#2** wzór: jednostka k: dm⁶·mol⁻²·s⁻¹
  - AI: Podstawienie danych do równania kinetycznego i obliczenie k (metoda i rachunek); Jednostka stałej szybkości: dm⁶·mol⁻²·s⁻¹
- **chemia/2026-czerwiec/8#3** wzór: równanie kinetyczne z wykładnikami; k z jednostką
  - AI: Przypisanie wartości v do stężeń c(NO) = 0,056 M i 0,034 M (uzupełnienie tabeli); Ustalenie wykładników: drugi rząd względem NO, pierwszy względem O₂; Równanie kinetyczne v = k·[NO]²·[O₂]; Obliczenie stałej szybkości k z podstawieniem danych; Wynik k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹ z jednostką
- **chemia/2026-czerwiec/8#4** wzór: wykładnik przy [NO] równy 2; k ≈ 7·10³ dm⁶·mol⁻²·s⁻¹
  - AI: Uzupełnienie tabeli: dla c(NO) = 0,056 M v = 1,10 oraz dla c(NO) = 0,034 M v ≈ 0,40; Poprawny wykładnik przy [NO]: drugi rząd, czyli v = k·[NO]²·[O₂]; Obliczenie k przy poprawnych wykładnikach i z jednostką dm⁶·mol⁻²·s⁻¹ (wynik ≈ 7·10³)
- **geografia/2023-czerwiec/26#3** wzór: dwa przyrodnicze atuty Etiopii
  - AI: Atut 1: ukształtowanie terenu – wyżyna z głębokimi dolinami sprzyjająca budowie zbiornika i tamy; Atut 2: źródła rzek (np. Nilu Błękitnego) i/lub duże opady monsunowe zapewniające dopływ wody
- **geografia/2023-czerwiec/26#2** wzór: wykazanie szkody dla Egiptu (mniejszy przepływ Nilu)
  - AI: wyjaśnienie, dlaczego wyżyna z głębokimi dolinami sprzyja budowie zbiornika i tamy; wyjaśnienie, dlaczego opady monsunowe zapewniają dopływ wody do zbiornika; wykazanie, że szybkie napełnianie zmniejsza przepływ Nilu poniżej tamy; skutek dla Egiptu: brak wody do nawadniania pól i dla zbiornika/elektrowni Asuańskiej
- **geografia/2023-czerwiec/26#4** wzór: atuty: wyżyna z dolinami, opady monsunowe; mniejszy przepływ Nilu
  - AI: Atut 1: ukształtowanie terenu – wyżyna z głębokimi dolinami; Atut 2: źródła rzek lub duże opady monsunowe; Szkoda dla Egiptu: szybkie napełnianie zmniejsza przepływ Nilu, co powoduje brak wody do nawadniania i dla Asuanu
- **chemia/b-stechiometria-67/1#3** wzór: wynik 80%
  - AI: Poprawny zapis wyniku: 0,8 · 100% = 80%, a nie 8%
- **chemia/b-stechiometria-67/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Zapis reakcji CaC₂ + 2H₂O → Ca(OH)₂ + C₂H₂ i stwierdzenie stosunku 1:1; Obliczenie masy czystego CaC₂ (22,4 dm³ = 1 mol C₂H₂, zatem 1 mol CaC₂ = 64 g); Zależność procentu: (64 g / 80 g) · 100% = 80%
- **chemia/b-stechiometria-67/1#5** wzór: n(C₂H₂) = 1 mol → m(CaC₂) = 64 g; 80%
  - AI: Obliczenie masy CaC₂ z objętości etynu: 22,4 dm³ to 1 mol C₂H₂, a więc 1 mol CaC₂ = 64 g; Poprawny wynik 80% zapisany z tej masy
- **chemia/b-roztwory-wodne-11/1#3** wzór: Ka = 2·10⁻⁵
  - AI: Wartość stałej dysocjacji Ka = 2·10⁻⁵ (np. jako 10^(−4,7))
- **chemia/b-roztwory-wodne-11/1#4** wzór: pKa = 4,7; Ka = 2·10⁻⁵
  - AI: Poprawna wartość pKa = 4,7 (wynikająca z pKa = pH − log([A⁻]/[HA]) = 5,0 − log 2); Poprawna wartość Ka = 2·10⁻⁵ (Ka = 10^(−4,7))
- **chemia/b-roztwory-wodne-11/1#5** wzór: uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7
  - AI: Poprawna wartość pKa = 4,7 (z uwzględnieniem stosunku stężeń soli do kwasu, czyli pKa = pH − log 2).; Poprawna wartość Ka = 2·10⁻⁵.
- **chemia/b-roztwory-wodne-42/1#3** wzór: uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)
  - AI: uzasadnienie odczynu I: powstaje NH4Cl, a jon NH4+ ulega hydrolizie z wytworzeniem jonów H3O+/H+; uzasadnienie odczynu II: powstaje CH3COONa, a jon CH3COO- ulega hydrolizie z wytworzeniem jonów OH-
- **chemia/b-roztwory-wodne-42/1#4** wzór: I – kwasowy; II – zasadowy; uzasadnienie hydrolizą
  - AI: Odczyn I: kwasowy; Odczyn II: zasadowy; Uzasadnienie hydrolizą kationu NH₄⁺ w roztworze I (powstaje NH₄Cl, jony H₃O⁺/H⁺); Uzasadnienie hydrolizą anionu CH₃COO⁻ w roztworze II (powstaje CH₃COONa, jony OH⁻)
- **chemia/b-roztwory-wodne-42/1#5** wzór: odczyn każdego roztworu; uzasadnienie dla I i II
  - AI: Odczyn roztworu I (kwasowy) z uzasadnieniem hydrolizą jonu NH4+ (powstaje NH4Cl, jony H3O+).; Odczyn roztworu II (zasadowy) z uzasadnieniem hydrolizą jonu CH3COO- (powstaje CH3COONa, jony OH-).; Odczyn roztworu III (obojętny).
- **chemia/b-wiazania-02/1#3** wzór: trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa
  - AI: Wyjaśnienie trendu temperatur wrzenia od H₂S do H₂Te; Wskazanie, że rosnąca masa i rozmiar cząsteczek wzmacniają oddziaływania van der Waalsa
- **chemia/b-wiazania-02/1#4** wzór: anomalia wody: wiązania wodorowe
  - AI: Wyjaśnienie anomalii wody: wiązania wodorowe między cząsteczkami H₂O (wynikające z silnej elektroujemności tlenu) jako przyczyna wysokiej temperatury wrzenia wody.
- **chemia/b-wiazania-02/1#5** wzór: wiązania wodorowe; rosnące oddziaływania van der Waalsa
  - AI: Wskazanie wiązań wodorowych między cząsteczkami wody jako przyczyny wysokiej temperatury wrzenia; Wyjaśnienie, że wraz ze wzrostem masy i rozmiaru cząsteczek rosną oddziaływania van der Waalsa, co podnosi temperaturę wrzenia od H₂S do H₂Te
- **geografia/b-hydrosfera-36/1#3** wzór: wynik w metrach: ok. 73 m
  - AI: Poprawna jednostka wyniku: ok. 73 m (uczeń napisał 73 cm); Przeliczenie km na m
- **geografia/b-hydrosfera-36/1#4** wzór: obliczenia (metoda); sam wynik bez metody nie daje punktu
  - AI: Wskazanie metody: podzielenie objętości lądolodu (26,5 mln km³) przez powierzchnię oceanów (361 mln km²).; Pokazanie wyniku pośredniego w km (ok. 0,0734 km) i przeliczenia na metry.
- **geografia/b-hydrosfera-36/1#5** wzór: objętość podzielona przez powierzchnię; ok. 73 m
  - AI: Poprawna metoda: podzielenie objętości lądolodu przez powierzchnię oceanów (26,5 mln km³ : 361 mln km²); Poprawny wynik ok. 73 m
- **geografia/b-czlowiek-02/2#3** wzór: druga przyczyna: programy zwiększania lesistości, ochrona lasów
  - AI: Druga poprawna przyczyna, np. ochrona lasów (ograniczenie wycinki, obowiązek odnawiania lasów po wyrębie) lub spadek powierzchni upraw rolnych.
- **geografia/b-czlowiek-02/2#4** wzór: dwie przyczyny wzrostu lesistości
  - AI: Przyczyna 1: zalesianie słabych gruntów porolnych/nieużytków w ramach programów zwiększania lesistości; Przyczyna 2: ochrona istniejących lasów lub spadek powierzchni upraw rolnych
- **geografia/b-czlowiek-02/2#5** wzór: zalesianie gruntów porolnych; programy zwiększania lesistości
  - AI: zalesianie gruntów słabej jakości, w tym porolnych; ochrona istniejących lasów lub spadek powierzchni upraw rolnych
- **geografia/b-atmosfera-32/2#2** wzór: Moskwa – wpływ mas kontynentalnych / wyż azjatycki
  - AI: Moskwa leży w głębi kontynentu, z dala od oceanu; zimą Moskwę kształtuje mroźne powietrze kontynentalne (np. wyż azjatycki); brak wyjaśnienia roli wiatrów zachodnich niosących łagodne powietrze oceaniczne do Londynu
- **geografia/b-atmosfera-32/2#3** wzór: Londyn – Prąd Północnoatlantycki, wiatry zachodnie
  - AI: Wyjaśnienia dla Londynu: bliskość Atlantyku / wpływ oceanu; Wskazania roli ciepłego Prądu Północnoatlantyckiego lub wiatrów zachodnich niosących łagodne powietrze
- **geografia/b-atmosfera-32/2#5** wzór: oba elementy: wpływ oceaniczny i kontynentalny
  - AI: Wyjaśnienie, że Londyn leży blisko Atlantyku, a ciepły Prąd Północnoatlantycki i wiatry zachodnie niosą łagodne powietrze oceaniczne; Wyjaśnienie, że Moskwa leży w głębi kontynentu i pod wpływem mroźnych mas kontynentalnych (np. wyżu azjatyckiego)
- **geografia/b-hydrosfera-18/2#2** wzór: w suchym klimacie parowanie przewyższa dopływ
  - AI: Wskazanie, że w suchym klimacie parowanie z powierzchni jeziora przewyższa dopływ wody, co prowadzi do wysychania jeziora.
- **geografia/b-atmosfera-32/2#4** wzór: wpływ Atlantyku i prądu; wpływ kontynentu na Moskwę
  - AI: Wpływ Atlantyku i ciepłego Prądu Północnoatlantyckiego na Londyn; Wiatry zachodnie niosące łagodne powietrze oceaniczne; Położenie Moskwy w głębi kontynentu; Wpływ mroźnych mas powietrza kontynentalnego (wyż azjatycki) na Moskwę
- **geografia/b-hydrosfera-18/2#3** wzór: pobór wody z rzek do nawadniania
  - AI: Pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny, który ograniczył dopływ wody do Aralu.
- **geografia/b-hydrosfera-18/2#5** wzór: nawadnianie pól; parowanie większe niż dopływ
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny; wskazanie, że parowanie w suchym klimacie przewyższa dopływ wody, więc jezioro wysycha
- **geografia/b-hydrosfera-18/2#4** wzór: nawadnianie z rzek Amu-darii i Syr-darii; parowanie większe niż dopływ
  - AI: pobór wody z rzek Amu-darii i Syr-darii do nawadniania pól bawełny; wyjaśnienie, że parowanie przewyższa dopływ wody w suchym klimacie, więc jezioro wysycha
- **chemia/2026-czerwiec/27#2** wzór: wzór drugiego produktu: anion kwasu karboksylowego
  - AI: Wzór drugiego produktu: anion karboksylanowy (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻ (lub sól sodowa), a nie amina
- **chemia/2026-czerwiec/27#3** wzór: odczynnik NaOH(aq); wzór anionu kwasu karboksylowego
  - AI: Odczynnik zasadowy: NaOH(aq) zamiast H₂SO₄(aq).; Wzór drugiego produktu: anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻ zamiast „fenol”.
- **chemia/2025-czerwiec/10.1#2** wzór: chlor jest silniejszym utleniaczem niż jod
  - AI: Poprawne uzupełnienie luki: chlor jest silniejszym utleniaczem niż jod (w odpowiedzi wpisano „słabszym”).
- **chemia/2025-czerwiec/10.1#3** wzór: NaI – jodek sodu; chlor jest silniejszym utleniaczem niż jod
  - AI: Wybór soli NaI (jodku sodu) zamiast NaF; Uzupełnienie zdania: chlor jest silniejszym utleniaczem niż jod (a nie fluor)
- **geografia/2023-czerwiec/12.2#2** wzór: przemieszczenie okruchów: spadanie (odpadanie) pod wpływem grawitacji
  - AI: przyczyna wietrzenia fizycznego: dobowe wahania temperatury lub zamarzanie wody w szczelinach; drugi proces: grawitacyjne odpadanie/osuwanie okruchów w dół stoku
- **geografia/2023-czerwiec/12.2#3** wzór: okruchy spadły grawitacyjnie (odpadanie)
  - AI: Przyczyna wietrzenia fizycznego: dobowe wahania temperatury lub zamarzanie wody w szczelinach; Grawitacyjne przemieszczanie okruchów (odpadanie, osuwanie, staczanie) i ich nagromadzenie u podnóża zamiast transportu rzecznego
- **geografia/2023-czerwiec/12.2#4** wzór: wietrzenie fizyczne; odpadanie grawitacyjne okruchów
  - AI: wietrzenie fizyczne skały z przyczyną (dobowe wahania temperatury lub zamarzanie wody w szczelinach); grawitacyjne przemieszczanie (odpadanie/osuwanie) okruchów i ich nagromadzenie u podnóża
- **geografia/2024-maj/4.1#2** wzór: Y – nasyp bocznicy kolejowej do wywozu węgla
  - AI: Y jako nasyp, po którym biegła bocznica kolejowa służąca do wywozu węgla z kopalni
- **geografia/2024-maj/4.1#3** wzór: X – hałdy; Y – nasyp bocznicy kolejowej
  - AI: X: hałda (zwałowisko skały płonnej wydobytej razem z węglem); Y: nasyp z bocznicą kolejową służącą do wywozu węgla
- **geografia/2024-grudzien/15.1#3** wzór: A – 2, kenozoik; B – 3, kenozoik; C – 1, mezozoik
  - AI: Odkrywka A: fotografia 2 i wiek kenozoik; Odkrywka B: fotografia 3 i wiek kenozoik; Odkrywka C: fotografia 1 i wiek mezozoik