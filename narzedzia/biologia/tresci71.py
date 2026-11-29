# Treści kursu biologii — porcja 71: nowe fiszki i pytania w najsłabszych poddziałach (populacje, rodowody, transkrypcja).
T = {}

T['b-populacje-genetyka'] = dict(F=[
 ('Obliczenie H-W: 16% osób z cechą recesywną', 'q² = 0,16 → q = 0,4; p = 0,6; heterozygoty 2pq = 0,48, homozygoty dominujące p² = 0,36.'),
 ('Obliczenie H-W: 91% osób z cechą dominującą', 'Recesywne homozygoty q² = 0,09 → q = 0,3; p = 0,7; nosiciele 2pq = 0,42.'),
 ('Typowy błąd w zadaniach H-W', 'Wyciąganie pierwiastka z odsetka osób z fenotypem dominującym — pierwiastek liczy się tylko z q² (homozygoty recesywne).'),
 ('Suma częstości w prawie H-W', 'p + q = 1 (allele) oraz p² + 2pq + q² = 1 (genotypy) — dobry sposób na sprawdzenie wyniku.'),
 ('Dlaczego allel recesywny letalny nie znika z populacji?', 'Ukrywa się w heterozygotach, na które dobór nie działa; im rzadszy allel, tym większa jego część jest u nosicieli.'),
 ('Dobór naturalny a pula genowa', 'Zmienia częstość alleli w kierunku przystosowania — jedyny czynnik ewolucji działający kierunkowo na korzyść osobników lepiej dostosowanych.'),
 ('Kojarzenie nielosowe a H-W', 'Np. chów wsobny zwiększa udział homozygot kosztem heterozygot, choć sam nie zmienia częstości alleli.'),
 ('Efekt założyciela — przykład', 'Wysoka częstość niektórych chorób genetycznych w izolowanych społecznościach wywodzących się od małej grupy osadników.'),
 ('Wąskie gardło — przykład', 'Gepard i słoń morski północny: po silnym spadku liczebności populacje mają bardzo małą zmienność genetyczną.'),
 ('Dryf a wielkość populacji', 'Im mniejsza populacja, tym silniejszy dryf — allele mogą zostać przypadkiem utrwalone (100%) albo utracone (0%).'),
 ('Anemia sierpowata a malaria', 'Heterozygoty są odporniejsze na malarię — dlatego allel HbS utrzymuje się w Afryce mimo szkodliwości u homozygot (polimorfizm zrównoważony).'),
 ('Populacja w sensie genetycznym', 'Grupa osobników jednego gatunku, żyjących na wspólnym terenie i swobodnie krzyżujących się — dzielących pulę genową.'),
], Q=[
 ('W populacji 25% osób ma cechę recesywną. Odsetek heterozygot wynosi:', ['25%', '*50%', '75%', '5%'], 'q = 0,5, p = 0,5, 2pq = 0,5.'),
 ('Najsilniej dryf genetyczny działa w populacji:', ['*małej i izolowanej', 'dużej z losowym kojarzeniem', 'dużej z silnym przepływem genów', 'każdej jednakowo'], 'Losowe fluktuacje są największe w małych populacjach.'),
 ('Chów wsobny przede wszystkim:', ['zmienia częstość alleli', '*zwiększa odsetek homozygot', 'wprowadza nowe allele', 'zwiększa odsetek heterozygot'], 'Krzyżowanie krewnych podnosi homozygotyczność.'),
])

T['b-rodowody'] = dict(F=[
 ('Dwoje zdrowych rodziców, chore dziecko', 'Cecha recesywna (oboje rodzice są nosicielami); jeśli chora jest córka — wyklucza to recesywne sprzężenie z X.'),
 ('Dwoje chorych rodziców, zdrowe dziecko', 'Cecha dominująca — oboje rodzice są heterozygotami.'),
 ('Chory ojciec, wszystkie córki chore, synowie zdrowi', 'Typowy obraz dziedziczenia dominującego sprzężonego z X.'),
 ('Chora matka, wszyscy synowie chorzy', 'Silnie wskazuje na dziedziczenie recesywne sprzężone z X (matka homozygotą recesywną).'),
 ('Ryzyko dla dziecka dwóch nosicieli (AR)', '1/4 chore, 1/2 nosiciele, 1/4 zdrowe homozygoty.'),
 ('Ryzyko dla syna matki-nosicielki (XR)', '1/2 synów chorych; córki zdrowe, ale połowa z nich to nosicielki (przy zdrowym ojcu).'),
 ('Mnożenie prawdopodobieństw w rodowodzie', 'Prawdopodobieństwo kilku niezależnych zdarzeń (np. że oboje rodzice są nosicielami i dziecko chore) to iloczyn: 2/3 × 2/3 × 1/4 = 1/9.'),
 ('Penetracja niepełna', 'Nie każdy nosiciel allelu dominującego ma cechę — w rodowodzie cecha dominująca może „przeskoczyć” pokolenie.'),
 ('Jak zapisać odpowiedź w zadaniu z rodowodem', 'Nazwać typ dziedziczenia i wskazać konkretne osoby (numery), których fenotypy go potwierdzają lub wykluczają inne typy.'),
 ('Typowy błąd w rodowodach', 'Uznanie, że cecha „tylko u mężczyzn” musi być sprzężona z X — trzeba sprawdzić, czy przekazują ją matki-nosicielki, czy ojcowie synom (holandryczna).'),
], Q=[
 ('Zdrowi rodzice mają chorą córkę. Cecha jest:', ['dominująca autosomalna', '*recesywna autosomalna', 'recesywna sprzężona z X', 'holandryczna'], 'Córka chora przy zdrowym ojcu wyklucza XR.'),
 ('Rodzice to nosiciele cechy AR. Prawdopodobieństwo, że ich zdrowe dziecko jest nosicielem:', ['1/2', '*2/3', '1/4', '3/4'], 'Spośród zdrowych (3/4) nosiciele stanowią 2/4 → 2/3.'),
])

T['b-transkrypcja'] = dict(F=[
 ('Przykład: nić matrycowa 3′-TACGGA-5′', 'mRNA: 5′-AUGCCU-3′ — komplementarne do matrycy, U zamiast T, antyrównoległe.'),
 ('Nić kodująca a mRNA', 'Sekwencja mRNA jest taka jak nici kodującej (sensownej), tylko z U w miejscu T.'),
 ('Kierunek syntezy RNA', 'Od końca 5′ do 3′ — polimeraza dołącza nukleotydy do końca 3′ rosnącego łańcucha.'),
 ('Czy polimeraza RNA potrzebuje startera?', 'Nie — w przeciwieństwie do polimerazy DNA rozpoczyna syntezę bez startera.'),
 ('Promotor', 'Sekwencja DNA przed genem, do której przyłącza się polimeraza RNA (u eukariontów z czynnikami transkrypcyjnymi) — miejsce startu transkrypcji.'),
 ('Czynniki transkrypcyjne', 'Białka wiążące się z promotorem lub sekwencjami regulatorowymi; umożliwiają i regulują przyłączenie polimerazy RNA.'),
 ('Introny i eksony', 'Introny — niekodujące odcinki wycinane z pre-mRNA; eksony — odcinki łączone w dojrzałe mRNA.'),
 ('Operon laktozowy — zasada', 'U bakterii: bez laktozy represor blokuje operator i transkrypcję; laktoza (allolaktoza) odłącza represor i geny się włączają.'),
 ('Policistronowy mRNA', 'U bakterii jeden mRNA może kodować kilka białek (geny operonu); u eukariontów mRNA jest zwykle monocistronowy.'),
 ('Typowy błąd: T w mRNA', 'W RNA nie ma tyminy — każda odpowiedź z literą T w sekwencji mRNA jest błędna.'),
], Q=[
 ('Nić matrycowa DNA ma fragment 3′-ACG-5′. Odpowiadający fragment mRNA to:', ['*5′-UGC-3′', '5′-TGC-3′', '5′-ACG-3′', '5′-UCG-3′'], 'Komplementarność z U zamiast T.'),
 ('Polimeraza RNA, w przeciwieństwie do polimerazy DNA:', ['syntetyzuje w kierunku 3′→5′', '*nie wymaga startera', 'korzysta z deoksyrybonukleotydów', 'kopiuje obie nici genu'], 'Rozpoczyna syntezę de novo na promotorze.'),
])
