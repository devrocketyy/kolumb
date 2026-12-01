# Treści kursu geografii — porcja 100: przykłady i pytania w poddziałach mapy i umiejętności (orientacja, dane, poziomice, współrzędne).
T = {}

T['g-orientacja'] = dict(F=[
 ('Azymut — definicja', 'Kąt między kierunkiem północy a kierunkiem do obiektu, mierzony zgodnie z ruchem wskazówek zegara (0–360°).'),
 ('Azymut 90°, 180°, 270°', '90° — wschód, 180° — południe, 270° — zachód; 45° — północny wschód.'),
 ('Azymut powrotny', 'Azymut ± 180°: idąc w kierunku 60°, wracasz w kierunku 240°.'),
 ('Orientacja mapy w terenie', 'Ustawienie mapy tak, by jej północ wskazywała północ w terenie — za pomocą kompasu lub charakterystycznych obiektów.'),
 ('Deklinacja magnetyczna', 'Kąt między kierunkiem północy geograficznej a magnetycznej — kompas wskazuje biegun magnetyczny, nie geograficzny.'),
 ('Wyznaczanie północy w południe słoneczne', 'Na półkuli północnej (poza zwrotnikami) Słońce góruje na południu — cień wskazuje północ.'),
 ('Gwiazda Polarna a kierunek', 'Wskazuje północ geograficzną z dokładnością do ok. 1° — widoczna tylko na półkuli północnej.'),
 ('Kierunek z mapy — pułapka', 'Kierunek odczytuje się względem siatki kartograficznej (południków), a nie zawsze względem górnej krawędzi mapy.'),
], Q=[
 ('Azymut kierunku północno-zachodniego wynosi:', ['135°', '225°', '*315°', '45°'], 'Między 270° a 360°.'),
 ('Turysta szedł w kierunku o azymucie 110°. Azymut drogi powrotnej to:', ['70°', '200°', '*290°', '250°'], '110° + 180°.'),
 ('Na półkuli północnej (poza zwrotnikami) w południe słoneczne cień pionowego patyka wskazuje:', ['*północ', 'południe', 'wschód', 'zachód'], 'Słońce góruje po stronie południowej.'),
])

T['g-poziomice'] = dict(F=[
 ('Przykład: wysokość punktu między poziomicami 300 i 320 m', 'Punkt w połowie odległości — ok. 310 m (interpolacja liniowa).'),
 ('Przykład: nachylenie stoku', 'Różnica wysokości 50 m na odległości 500 m → spadek 10% (ok. 5,7°).'),
 ('Odległość w terenie do obliczenia nachylenia', 'Odczytaj odległość na mapie i przelicz przez skalę: 2 cm w skali 1 : 25 000 = 500 m.'),
 ('Przykład: wysokość względna szczytu', 'Szczyt 1250 m n.p.m., dno doliny 830 m n.p.m. → wysokość względna 420 m.'),
 ('Jak rysować profil terenu?', 'Przenieś punkty przecięcia linii z poziomicami na oś poziomą i nanieś ich wysokości na oś pionową; połącz punkty łagodną linią.'),
 ('Przewyższenie profilu', 'Skala pionowa większa niż pozioma — rzeźba wydaje się bardziej stroma niż w rzeczywistości.'),
 ('Kierunek spływu wody na mapie poziomicowej', 'Prostopadle do poziomic, od wyższych do niższych — wzdłuż dolin poziomice wygięte są w górę doliny.'),
], Q=[
 ('Różnica wysokości 40 m na odległości 800 m to nachylenie:', ['*5%', '2%', '20%', '0,5%'], '40 / 800 · 100%.'),
 ('Na mapie poziomicowej dolina ma poziomice wygięte:', ['w dół doliny', '*w górę doliny (pod prąd)', 'w kształt zamkniętych okręgów', 'równolegle do rzeki'], 'Litera V skierowana ku źródłom.'),
 ('Przewyższenie profilu terenu oznacza, że:', ['skala pozioma jest większa od pionowej', '*skala pionowa jest większa od poziomej', 'obie skale są jednakowe', 'profil pomija punkty wysokościowe'], 'Rzeźba wydaje się bardziej urozmaicona.'),
])

T['g-wspolrzedne'] = dict(F=[
 ('Długość 1° równoleżnika — wzór', '111,2 km · cos φ; np. na 60° to ok. 55,6 km.'),
 ('Przykład: odległość wzdłuż równoleżnika 60°N między 10°E a 30°E', '20° · 55,6 km ≈ 1112 km.'),
 ('Przykład: różnica długości punktów 20°W i 40°E', '60° — punkty po przeciwnych stronach południka 0° dodajemy.'),
 ('Przykład: różnica długości punktów 170°E i 170°W', '20° — przez południk 180° (nie 340°).'),
 ('Przykład: szerokość, gdy 22 VI Słońce góruje na 60°30′', 'h = 90° − φ + 23°26′ → φ = 90° + 23°26′ − 60°30′ = 52°56′N.'),
 ('Przykład: szerokość, gdy 22 XII Słońce góruje na 14°', 'h = 90° − φ − 23°26′ → φ = 90° − 23°26′ − 14° = 52°34′N.'),
], Q=[
 ('Odległość wzdłuż południka między 50°N a 54°N wynosi ok.:', ['222 km', '*445 km', '556 km', '111 km'], '4 · 111,2 km.'),
 ('Różnica długości geograficznej punktów 150°E i 160°W wynosi:', ['310°', '10°', '*50°', '90°'], '30° do 180° i 20° dalej.'),
 ('Antypody punktu 52°N, 21°E mają współrzędne:', ['52°S, 21°W', '*52°S, 159°W', '52°N, 159°W', '38°S, 159°E'], 'Szerokość — przeciwna półkula; długość 180° − 21°, przeciwna półkula.'),
])

T['g-dane'] = dict(F=[
 ('Przykład: wskaźnik dynamiki', 'Produkcja wzrosła z 80 do 100 tys. t → indeks = 100/80 · 100% = 125% (wzrost o 25%).'),
 ('Przykład: udział procentowy', 'Ludność miejska 24 mln przy 38 mln ogółem → 24/38 · 100% ≈ 63%.'),
 ('Przykład: amplituda roczna', 'Najcieplejszy miesiąc 19°C, najzimniejszy −3°C → amplituda 22°C.'),
 ('Przykład: gęstość zaludnienia', '3,2 mln osób na 16 tys. km² → 200 os./km².'),
 ('Przyrost naturalny — wzór', 'Urodzenia − zgony; współczynnik w ‰ = (urodzenia − zgony) / ludność · 1000.'),
 ('Saldo migracji', 'Imigracja − emigracja; przyrost rzeczywisty = przyrost naturalny + saldo migracji.'),
], Q=[
 ('Liczba ludności spadła ze 120 do 90 tys. Indeks dynamiki wynosi:', ['*75%', '25%', '133%', '30%'], '90/120 · 100%.'),
 ('Amplituda roczna, gdy styczeń ma −8°C, a lipiec 17°C, wynosi:', ['9°C', '*25°C', '17°C', '8°C'], '17 − (−8).'),
 ('Gęstość zaludnienia przedstawia się najczęściej metodą:', ['sygnaturową', 'kartodiagramu', '*kartogramu', 'kropkową'], 'Wartość względna na jednostkę powierzchni.'),
])
