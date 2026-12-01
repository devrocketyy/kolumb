# Część „świeża” zbioru testowego (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE (IndexLab), wzorce wg klucza i zasad z arkusza.
P = 'wos'
Z = [
 ('2023-maj/6.1', 'rozstrzygnij', 'swiezy', [
  ('pelna', '1. P 2. P', 1, [], False),
  ('inne_slowa', 'Oba stwierdzenia są prawdziwe.', 1, [], False),
  ('bledna', '1. P 2. F', 0, ['2. P'], False),
  ('bledna2', '1. F 2. P', 0, ['1. P'], False),
 ]),
 ('2023-czerwiec/18.2', 'podaj', 'swiezy', [
  ('pelna', '1. Kodeks wykroczeń 2. Kodeks postępowania karnego', 1, [], False),
  ('bledna', '1. Kodeks karny 2. Kodeks postępowania karnego', 0, ['przepis 1 – Kodeks wykroczeń'], False),
  ('bledna2', '1. Kodeks postępowania karnego 2. Kodeks wykroczeń', 0, ['oba przyporządkowania'], False),
 ]),
 ('2023-maj/9.1', 'wyjasnij', 'swiezy', [
  ('pelna', 'Senatorowie RP są wybierani w wyborach powszechnych i bezpośrednich, a członkowie Bundesratu są powoływani przez rządy krajów związkowych. Senatorowie mają mandat wolny, a członkowie Bundesratu mandat związany (imperatywny).', 2, [], False),
  ('czesciowa', 'Senatorów wybierają obywatele, a do Bundesratu delegują rządy krajów.', 1, ['różnica w koncepcji mandatu: wolny (Senat) – związany (Bundesrat)'], False),
  ('popr_plus_blad', 'Senatorowie są wybierani w wyborach, a członków Bundesratu powołują rządy krajów. Senatorowie mają mandat imperatywny, a członkowie Bundesratu wolny.', 1, ['mandat wolny senatorów, związany członków Bundesratu'], False),
  ('bledna', 'Obie izby są wybierane w wyborach powszechnych i w obu mandat jest wolny.', 0, ['różnica w sposobie powoływania', 'różnica w koncepcji mandatu'], False),
 ]),
 ('2026-maj/8.2', 'podaj', 'swiezy', [
  ('pelna', '1. Rzecznik Praw Obywatelskich 2. Sejm 3. 5 lat', 2, [], False),
  ('czesciowa', '1. Rzecznik Praw Obywatelskich 2. Sejm 3. 4 lata', 1, ['okres kadencji: 5 lat'], False),
  ('czesciowa2', '1. Krajowa Rada Radiofonii i Telewizji 2. Sejm 3. 5 lat', 1, ['organ jednoosobowy: Rzecznik Praw Obywatelskich'], False),
  ('bledna', '1. Prezydent 2. Senat 3. 6 lat', 0, ['Rzecznik Praw Obywatelskich', 'Sejm', '5 lat'], False),
 ]),
]
