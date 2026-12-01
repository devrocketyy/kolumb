# Próbka z banku zadań autorskich (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE, wzorce wg klucza i zasad zadania.
P = 'geografia'
Z = [
 ('b-przemysl-26/2', 'oblicz', 'proba', [
  ('pelna', '3,75 GW · 8000 h = 30 000 GWh = 30 TWh; 30/165 ≈ 18%.', 1, [], False),
  ('inne_slowa', 'Ok. 18%.', 1, [], False),
  ('bledna', '3,75 · 8000 = 30 000, 30 000/165 ≈ 182%.', 0, ['ok. 18% (30 TWh z 165 TWh)'], False),
  ('bledna2', 'Ok. 1,8%.', 0, ['ok. 18%'], False),
 ]),
 ('b-ludnosc-20/1', 'oblicz', 'proba', [
  ('pelna', 'A: 70/1 = 70 lat; B: 70/3,5 = 20 lat.', 1, [], False),
  ('inne_slowa', 'Kraj A podwoi ludność po 70 latach, a kraj B po 20 latach.', 1, [], False),
  ('bledna', 'A – 20 lat, B – 70 lat.', 0, ['A – 70 lat, B – 20 lat'], False),
  ('bledna2', 'A – 70 lat, B – 35 lat.', 0, ['B – 20 lat'], False),
 ]),
 ('b-mapa-83/2', 'podaj', 'proba', [
  ('pelna', 'Można sprawdzić, ile domów i obszarów chronionych znajdzie się w strefie hałasu wokół drogi.', 1, [], False),
  ('inne_slowa', 'Wyznaczenie, które budynki mieszkalne będą narażone na hałas przy planowanej drodze.', 1, [], False),
  ('ogolnik', 'Do planowania przestrzennego.', 0, ['konkretny przykład zastosowania bufora'], False),
  ('bledna', 'Do obliczenia długości drogi na mapie.', 0, ['przykład analizy strefy wpływu (np. hałas)'], False),
 ]),
 ('b-ludnosc-01/3', 'rozstrzygnij', 'proba', [
  ('pelna', 'Tak, bo saldo migracji (+30 tys.) jest większe niż ubytek naturalny (−20 tys.), więc ludność wzrosła o 10 tys.', 1, [], False),
  ('inne_slowa', 'Wzrosła – imigracja netto 30 tys. przewyższyła różnicę między zgonami a urodzeniami (20 tys.).', 1, [], False),
  ('bledna', 'Nie, bo zmarło więcej osób niż się urodziło.', 0, ['saldo migracji +30 tys. przewyższa ubytek naturalny −20 tys.'], False),
  ('czesciowa', 'Tak, bo przybyło 60 tys. imigrantów.', 0, ['uwzględnienie emigracji i ubytku naturalnego'], False),
 ]),
 ('b-hydrosfera-36/1', 'oblicz', 'proba', [
  ('pelna', '26,5 mln km³ / 361 mln km² ≈ 0,0734 km ≈ 73 m.', 2, [], False),
  ('inne_slowa', 'Objętość dzielę przez powierzchnię: 26,5 : 361 = 0,0734 km, czyli ok. 73 m.', 2, [], False),
  ('czesciowa', '26,5/361 = 0,0734, czyli ok. 73 cm.', 1, ['wynik w metrach: ok. 73 m'], False),
  ('wynik_bez_obliczen', 'Ok. 73 m.', 0, ['obliczenia (metoda); sam wynik bez metody nie daje punktu'], False),
  ('bledna', '361/26,5 ≈ 13,6 m.', 0, ['objętość podzielona przez powierzchnię', 'ok. 73 m'], False),
 ]),
 ('b-czlowiek-02/2', 'podaj', 'proba', [
  ('pelna', 'Zalesianie słabych gruntów porolnych i programy zwiększania lesistości.', 2, [], False),
  ('inne_slowa', 'Spadek powierzchni upraw rolnych oraz prowadzone programy zalesiania.', 2, [], False),
  ('czesciowa', 'Zalesianie gruntów porolnych oraz wycinka lasów pod osiedla.', 1, ['druga przyczyna: programy zwiększania lesistości, ochrona lasów'], False),
  ('ogolnik', 'Zmiany klimatu.', 0, ['dwie przyczyny wzrostu lesistości'], False),
  ('bledna', 'Rozwój przemysłu i urbanizacja.', 0, ['zalesianie gruntów porolnych', 'programy zwiększania lesistości'], False),
 ]),
 ('b-atmosfera-32/2', 'wyjasnij', 'proba', [
  ('pelna', 'Londyn leży blisko Atlantyku, ogrzewanego Prądem Północnoatlantyckim, a wiatry zachodnie niosą łagodne powietrze oceaniczne; Moskwa leży w głębi kontynentu pod wpływem mroźnych mas powietrza kontynentalnego (wyż azjatycki).', 2, [], False),
  ('czesciowa', 'Londyn leży nad Atlantykiem, ogrzewanym przez Prąd Północnoatlantycki.', 1, ['Moskwa – wpływ mas kontynentalnych / wyż azjatycki'], False),
  ('czesciowa2', 'Moskwa leży w głębi lądu i podlega wpływowi mroźnego wyżu azjatyckiego.', 1, ['Londyn – Prąd Północnoatlantycki, wiatry zachodnie'], False),
  ('bledna', 'Londyn leży bardziej na południe i ma więcej słońca.', 0, ['wpływ Atlantyku i prądu', 'wpływ kontynentu na Moskwę'], False),
  ('bledna2', 'Zimą Moskwa jest bliżej bieguna północnego.', 0, ['oba elementy: wpływ oceaniczny i kontynentalny'], False),
 ]),
 ('b-hydrosfera-18/2', 'wyjasnij', 'proba', [
  ('pelna', 'Wodę z zasilających Aral rzek Amu-darii i Syr-darii pobrano do nawadniania pól bawełny, a w suchym klimacie parowanie przewyższa dopływ, więc jezioro wysycha.', 2, [], False),
  ('czesciowa', 'Wodę z rzek zasilających Aral zużyto do nawadniania pól bawełny.', 1, ['w suchym klimacie parowanie przewyższa dopływ'], False),
  ('czesciowa2', 'W suchym klimacie parowanie jest większe niż dopływ wody.', 1, ['pobór wody z rzek do nawadniania'], False),
  ('bledna', 'Przyczyną było zanieczyszczenie przemysłowe i kwaśne deszcze.', 0, ['nawadnianie z rzek Amu-darii i Syr-darii', 'parowanie większe niż dopływ'], False),
  ('ogolnik', 'Działalność człowieka i zmiany klimatu.', 0, ['nawadnianie pól', 'parowanie większe niż dopływ'], False),
 ]),
]
