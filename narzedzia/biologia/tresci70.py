# Treści kursu biologii — porcja 70: nowe fiszki i pytania w najsłabszych poddziałach (sprzężenia, apoptoza).
T = {}

T['b-sprzezenia'] = dict(F=[
 ('Sprzężenie a II prawo Mendla', 'II prawo (niezależne dziedziczenie) dotyczy genów w różnych chromosomach lub bardzo odległych; geny blisko siebie w jednym chromosomie mu nie podlegają.'),
 ('Kiedy zachodzi crossing-over?', 'W profazie I mejozy, między chromatydami niesiostrzanymi chromosomów homologicznych połączonych w biwalenty (miejsca wymiany to chiazmy).'),
 ('Chiazma', 'Widoczne w mikroskopie miejsce skrzyżowania chromatyd niesiostrzanych — ślad zajścia crossing-over.'),
 ('Odległość między genami a częstość rekombinacji', 'Im dalej geny leżą od siebie w chromosomie, tym częściej zachodzi między nimi crossing-over i tym więcej rekombinantów.'),
 ('Krzyżówka testowa przy badaniu sprzężenia', 'Heterozygotę (AB/ab) krzyżuje się z homozygotą recesywną (ab/ab); fenotyp potomka odpowiada wtedy bezpośrednio gamecie heterozygoty.'),
 ('Obliczenie: krzyżówka testowa 420 : 380 : 105 : 95', 'Rekombinanty to klasy 105 i 95 → (105 + 95) / 1000 × 100% = 20% → geny są odległe o 20 cM.'),
 ('Odsetek gamet przy odległości 20 cM (AB/ab)', 'Rekombinanty razem 20% (Ab 10%, aB 10%), gamety rodzicielskie razem 80% (AB 40%, ab 40%).'),
 ('Odsetek gamet przy odległości 20 cM (Ab/aB)', 'Teraz rodzicielskie są Ab i aB (po 40%), a rekombinanty AB i ab (po 10%) — układ trans odwraca klasy.'),
 ('Typowy błąd w zadaniach o sprzężeniu', 'Traktowanie genów sprzężonych jak niezależnych i wypisywanie czterech gamet po 25% — przy sprzężeniu gamety nie są równoliczne.'),
 ('Zapis genotypu z genami sprzężonymi', 'Allele z jednego chromosomu zapisuje się razem nad kreską, z homologu — pod kreską, np. AB/ab; kreska oznacza parę chromosomów.'),
 ('Sprzężenie z płcią a sprzężenie genów', 'Sprzężenie z płcią to położenie genu w chromosomie płci (X); sprzężenie genów to położenie dwóch genów w tym samym chromosomie — to różne pojęcia.'),
 ('Liczba grup sprzężeń u człowieka', '23 u kobiety; u mężczyzny 24, bo chromosomy X i Y zawierają różne zestawy genów.'),
 ('Liczba grup sprzężeń u muszki owocowej', '4 — tyle, ile par chromosomów (2n = 8).'),
 ('Dlaczego geny bardzo bliskie są dziedziczone razem?', 'Szansa, że crossing-over trafi dokładnie między nie, jest znikoma — dlatego prawie zawsze trafiają do jednej gamety.'),
 ('Mapa genetyczna a mapa fizyczna', 'Mapa genetyczna wyraża odległości w cM (z częstości rekombinacji); fizyczna — w parach nukleotydów. Kolejność genów się zgadza, proporcje odległości nie zawsze.'),
 ('Co wynika z 50% rekombinantów?', 'Geny dziedziczą się jak niezależne — leżą w różnych chromosomach albo bardzo daleko w jednym; samo 50% nie rozstrzyga, który przypadek zachodzi.'),
 ('Sprzężenie w hodowli i medycynie', 'Gen trudny do zbadania można śledzić przez blisko sprzężony z nim marker łatwy do wykrycia (np. fragment DNA).'),
 ('Dlaczego mapy tworzy się z małych odległości?', 'Przy dużych odległościach podwójne crossing-over „ukrywa” część rekombinacji, więc pomiar zaniża odległość.'),
], Q=[
 ('Krzyżówka testowa dała 460 : 440 : 52 : 48 osobników. Odległość między genami wynosi:', ['*10 cM', '5 cM', '48 cM', '90 cM'], '(52 + 48) / 1000 × 100% = 10%.'),
 ('Osobnik Ab/aB przy odległości genów 10 cM wytwarza gamety AB z częstością:', ['45%', '*5%', '10%', '25%'], 'AB to rekombinant; rekombinanty razem 10%, więc AB 5%.'),
 ('Crossing-over zachodzi między:', ['chromatydami siostrzanymi w metafazie mitozy', '*chromatydami niesiostrzanymi homologów w profazie I', 'chromosomami niehomologicznymi w anafazie II', 'nićmi DNA w replikacji'], 'Wymiana odcinków między homologami w biwalentach.'),
])

T['b-apoptoza'] = dict(F=[
 ('Apoptoza — zmiany morfologiczne', 'Obkurczenie komórki, kondensacja chromatyny, fragmentacja jądra, uwypuklenia błony (pęcherzykowanie), rozpad na ciałka apoptotyczne.'),
 ('Nekroza — zmiany morfologiczne', 'Pęcznienie komórki i organelli, uszkodzenie błony, wylanie zawartości do otoczenia i stan zapalny.'),
 ('Apoptoza wymaga ATP', 'Tak — to proces aktywny, kontrolowany przez komórkę; przy całkowitym braku ATP komórka ginie raczej przez nekrozę.'),
 ('Fosfatydyloseryna — sygnał „zjedz mnie”', 'W apoptozie przemieszcza się na zewnętrzną warstwę błony; makrofagi ją rozpoznają i pochłaniają ciałka apoptotyczne.'),
 ('Białka z rodziny Bcl-2', 'Regulują przepuszczalność błony mitochondriów: jedne hamują apoptozę (np. Bcl-2), inne ją promują (np. Bax).'),
 ('Nadmiar białka Bcl-2 a nowotwór', 'Komórka staje się odporna na apoptozę i przeżywa mimo uszkodzeń DNA — sprzyja to rozwojowi nowotworu.'),
 ('Fragmentacja DNA w apoptozie', 'Nukleazy aktywowane przez kaspazy tną DNA między nukleosomami — w elektroforezie widać charakterystyczną „drabinkę” fragmentów.'),
 ('Apoptoza a przeobrażenie płazów', 'Zanik ogona kijanki podczas metamorfozy to masowa apoptoza komórek, sterowana hormonami tarczycy.'),
 ('Apoptoza w grasicy', 'Większość dojrzewających limfocytów T ginie przez apoptozę — przeżywają tylko te, które nie atakują własnych antygenów.'),
 ('Limfocyt Tc a apoptoza', 'Cytotoksyczny limfocyt T indukuje apoptozę komórki zakażonej wirusem lub nowotworowej (np. przez perforyny i granzymy albo receptor śmierci).'),
 ('Apoptoza a liczba komórek w tkance', 'Razem z podziałami utrzymuje stałą liczbę komórek (homeostaza tkankowa), np. w nabłonku jelita.'),
 ('Apoptoza a zawał serca', 'W centrum niedokrwienia komórki giną głównie przez nekrozę, a na obrzeżach — także przez apoptozę.'),
 ('Apoptoza u roślin', 'Zachodzi m.in. przy tworzeniu elementów przewodzących drewna i w reakcji nadwrażliwości na patogeny (obumieranie komórek wokół zakażenia).'),
 ('Autofagia a apoptoza', 'Autofagia to trawienie własnych organelli w lizosomach (często ratuje komórkę przy głodzie); apoptoza to śmierć całej komórki.'),
 ('Typowy błąd: apoptoza = rozpad lizosomów', 'Nie — w apoptozie kluczowe są kaspazy w cytozolu, a błona pozostaje cała; rozlanie zawartości komórki to cecha nekrozy.'),
 ('Po co organizmowi „samobójstwo” komórek?', 'Usuwa komórki zbędne, uszkodzone lub groźne bez szkody dla otoczenia — taniej niż naprawa i bez stanu zapalnego.'),
], Q=[
 ('Cechą martwicy, ale nie apoptozy, jest:', ['kondensacja chromatyny', 'aktywacja kaspaz', '*stan zapalny w otaczającej tkance', 'powstawanie ciałek apoptotycznych'], 'Wylanie zawartości komórki w nekrozie wywołuje stan zapalny.'),
 ('Komórki z nadmiarem białka Bcl-2:', ['*są oporne na apoptozę', 'szybciej giną przez nekrozę', 'nie mogą się dzielić', 'tracą mitochondria'], 'Bcl-2 hamuje uwalnianie cytochromu c.'),
 ('Zanik ogona kijanki jest przykładem:', ['nekrozy', '*apoptozy', 'mejozy', 'regeneracji'], 'Zaprogramowana śmierć komórek w metamorfozie.'),
])
