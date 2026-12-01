# Próbka z banku zadań autorskich (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE, wzorce wg klucza i zasad zadania.
P = 'biologia'
Z = [
 ('b-genetyka-21/2', 'podaj', 'proba', [
  ('pelna', 'RRpp × rrPP', 1, [], False),
  ('inne_slowa', 'RRPP × rrpp – wszystkie potomstwo ma genotyp RrPp i grzebień orzechowy.', 1, [], False),
  ('bledna', 'RrPp × RrPp', 0, ['rodzice, z których powstają wyłącznie osobniki R_P_ (np. RRpp × rrPP)'], False),
  ('bledna2', 'RRpp × rrpp', 0, ['rodzice dający tylko grzebień orzechowy (np. RRpp × rrPP)'], False),
 ]),
 ('b-ewolucja-ekologia-44/1', 'podaj', 'proba', [
  ('pelna', 'Ubarwienie ostrzegawcze (aposematyzm).', 1, [], False),
  ('inne_slowa', 'Ubarwienie aposematyczne.', 1, [], False),
  ('bledna', 'Ubarwienie maskujące.', 0, ['ubarwienie ostrzegawcze (aposematyzm)'], False),
  ('bledna2', 'Mimikra.', 0, ['ubarwienie ostrzegawcze (aposematyzm)'], False),
 ]),
 ('b-fizjologia-49/1', 'wyjasnij', 'proba', [
  ('pelna', 'UV uszkadza DNA, np. powoduje dimery tyminy; jeśli mutacje w genach kontrolujących podziały nie zostaną naprawione, melanocyty dzielą się w sposób niekontrolowany.', 1, [], False),
  ('inne_slowa', 'Promieniowanie UV wywołuje mutacje w DNA komórek skóry, a gdy dotyczą one genów regulujących cykl komórkowy, komórki zaczynają się niekontrolowanie dzielić i powstaje nowotwór.', 1, [], False),
  ('czesciowa', 'UV uszkadza DNA komórek skóry.', 0, ['skutek: mutacje w genach kontrolujących podziały prowadzą do niekontrolowanych podziałów'], False),
  ('ogolnik', 'UV jest szkodliwe dla skóry i ją osłabia.', 0, ['uszkodzenie DNA', 'niekontrolowane podziały komórek'], False),
 ]),
 ('b-biochemia-29/1', 'rozstrzygnij', 'proba', [
  ('pelna', 'Nie, bo białko pszenicy zawiera za mało lizyny: 27 mg/g, a zapotrzebowanie wynosi 45 mg/g.', 1, [], False),
  ('inne_slowa', 'Białko pszenicy nie jest pełnowartościowe – lizyny ma tylko 27 mg/g, czyli mniej niż potrzeba (45 mg/g).', 1, [], False),
  ('bledna', 'Tak, bo zawiera metioninę w ilości 17 mg/g, a potrzeba 16 mg/g.', 0, ['wniosek: nie, bo za mało lizyny (27 < 45 mg/g)'], False),
  ('ogolnik', 'Nie, bo brakuje w nim ważnych aminokwasów.', 0, ['wskazanie lizyny i wartości z tabeli (27 wobec 45 mg/g)'], False),
 ]),
 ('b-genetyka-37/1', 'podaj', 'proba', [
  ('pelna', 'AB i ab – po 40%; Ab i aB – po 10%.', 2, [], False),
  ('czesciowa', 'Gamet rodzicielskich AB i ab jest po 40%, a zrekombinowanych Ab i aB po 25%.', 1, ['zrekombinowane Ab i aB – po 10%'], False),
  ('popr_plus_blad', 'Rodzicielskie AB i ab – po 40%, zrekombinowane Ab i aB – po 20%.', 1, ['zrekombinowane Ab i aB – po 10%'], False),
  ('bledna', 'AB, ab, Ab i aB – każdej po 25%.', 0, ['rodzicielskie AB i ab – po 40%', 'zrekombinowane Ab i aB – po 10%'], False),
  ('bledna2', 'AB i ab – po 50%.', 0, ['gamety zrekombinowane Ab i aB po 10%', 'częstość 40%'], False),
 ]),
 ('b-ewolucja-ekologia-51/1', 'wyjasnij', 'proba', [
  ('pelna', 'Widelnice to stenobionty wymagające czystej, natlenionej wody; ich zanik i pojawienie się rurecznika, który toleruje zanieczyszczenia, świadczy o zanieczyszczeniu wody, np. ściekami z fermy.', 2, [], False),
  ('inne_slowa', 'Zanik widelnic, które żyją tylko w czystej i natlenionej wodzie, i pojawienie się odpornych na zanieczyszczenia skąposzczetów wskazuje, że woda w potoku została zanieczyszczona.', 2, [], False),
  ('czesciowa', 'Zmiana składu organizmów świadczy o zanieczyszczeniu wody.', 1, ['widelnice wymagają czystej, natlenionej wody; rurecznik toleruje zanieczyszczenia'], False),
  ('czesciowa2', 'Widelnice wymagają czystej, natlenionej wody, dlatego zniknęły.', 1, ['wniosek: woda jest zanieczyszczona; rurecznik toleruje zanieczyszczenia'], False),
  ('bledna', 'Rurecznik wyparł widelnice w konkurencji o pokarm.', 0, ['zanieczyszczenie wody jako przyczyna zmiany składu'], False),
 ]),
 ('b-fizjologia-58/1', 'wyjasnij', 'proba', [
  ('pelna', 'Gdy prawie wszyscy są odporni, wirus nie ma jak się szerzyć, bo brakuje podatnych osób, więc niemowlęta rzadko mają kontakt z zakażonym.', 2, [], False),
  ('inne_slowa', 'Skoro niemal wszyscy dookoła są uodpornieni, wirus nie ma kogo zakażać, więc dziecko praktycznie nie spotyka chorego.', 2, [], False),
  ('czesciowa', 'Gdy większość ludzi jest odporna, wirus nie ma jak się rozprzestrzeniać.', 1, ['niemowlęta mają małą szansę kontaktu z zakażonym'], False),
  ('czesciowa2', 'Niemowlęta rzadziej mają kontakt z zakażonymi.', 1, ['brak podatnych osób – wirus nie może się szerzyć'], False),
  ('bledna', 'Szczepionka przechodzi do niemowląt z mlekiem matki.', 0, ['brak krążenia wirusa gdy prawie wszyscy są odporni'], False),
 ]),
 ('b-biochemia-06/1', 'przyporzadkuj', 'proba', [
  ('pelna', 'Lugol: 1 – dodatni, 2 – ujemny, 3 – ujemny. Trommer: 1 – ujemny, 2 – dodatni, 3 – dodatni.', 2, [], False),
  ('inne_slowa', 'Lugol zabarwia tylko skrobię, więc jest dodatni w 1, a ujemny w 2 i 3 (skrobia rozłożona). Trommer wypada dodatnio tam, gdzie są cukry redukujące, czyli w 2 i 3, a w 1 ujemnie.', 2, [], False),
  ('czesciowa', 'Lugol: 1 – dodatni, 2 – ujemny, 3 – ujemny. Trommer: 1 – dodatni, 2 – dodatni, 3 – ujemny.', 1, ['Trommer: 1 – ujemny, 3 – dodatni'], False),
  ('czesciowa2', 'Lugol: 1 – ujemny, 2 – dodatni, 3 – dodatni. Trommer: 1 – ujemny, 2 – dodatni, 3 – dodatni.', 1, ['Lugol: 1 – dodatni, 2 i 3 – ujemny'], False),
  ('bledna', 'Lugol: 1 – ujemny, 2 – dodatni, 3 – dodatni. Trommer: 1 – dodatni, 2 – ujemny, 3 – ujemny.', 0, ['oba wyniki prób'], False),
 ]),
]
