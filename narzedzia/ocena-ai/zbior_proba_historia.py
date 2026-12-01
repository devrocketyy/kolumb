# Próbka z banku zadań autorskich (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE, wzorce wg klucza i zasad zadania.
P = 'historia'
Z = [
 ('h-xix-wiek-45/2', 'podaj', 'proba', [
  ('pelna', 'Królestwo Polskie (Kongresowe).', 1, [], False),
  ('inne_slowa', 'Królestwo Kongresowe.', 1, [], False),
  ('bledna', 'Królestwo Prus.', 0, ['Królestwo Polskie (Kongresowe)'], False),
  ('bledna2', 'Wolne Miasto Kraków.', 0, ['Królestwo Polskie (Kongresowe)'], False),
 ]),
 ('h-polska-po-1945-06/1', 'rozstrzygnij', 'proba', [
  ('pelna', 'Nie. Z tekstu wynika, że w 1984 r. funkcjonariusze SB porwali i zamordowali kapelana Solidarności, więc przemoc wobec opozycji trwała po stanie wojennym.', 1, [], False),
  ('inne_slowa', 'Nie zaprzestał – zabójstwo kapelana w 1984 r. przez SB pokazuje, że represje trwały.', 1, [], False),
  ('czesciowa', 'Nie.', 0, ['uzasadnienie odwołujące się do tekstu (zabójstwo w 1984 r. przez SB)'], False),
  ('bledna', 'Tak, bo stan wojenny zniesiono w 1983 r.', 0, ['nie – przemoc trwała (zabójstwo w 1984 r.)'], False),
 ]),
 ('h-xix-wiek-57/1', 'przyporzadkuj', 'proba', [
  ('pelna', 'A – Fryderyk Chopin, B – Jan Matejko, C – Henryk Sienkiewicz.', 1, [], False),
  ('inne_slowa', 'A to Chopin, B to Matejko, a C to Sienkiewicz.', 1, [], False),
  ('czesciowa', 'A – Chopin, B – Sienkiewicz, C – Matejko.', 0, ['B – Matejko', 'C – Sienkiewicz'], False),
  ('bledna', 'A – Matejko, B – Chopin, C – Sienkiewicz.', 0, ['A – Chopin', 'B – Matejko'], False),
 ]),
 ('h-starozytnosc-26/1', 'wyjasnij', 'proba', [
  ('pelna', 'Zasada B: nikt nie może być sędzią we własnej sprawie – współcześnie sędzia podlega wyłączeniu, gdy jest stroną sprawy lub spokrewniony ze stroną.', 1, [], False),
  ('inne_slowa', 'Zasada C – w procesie każda ze stron ma prawo przedstawić swoje stanowisko i zostać wysłuchana.', 1, [], False),
  ('ogolnik', 'Zasada B obowiązuje i dziś.', 0, ['wyjaśnienie, jak zasada działa we współczesnym prawie'], False),
  ('bledna', 'Zasada A oznacza, że sędzia może łamać prawo.', 0, ['poprawne wyjaśnienie zasady'], False),
 ]),
 ('h-starozytnosc-59/1', 'podaj', 'proba', [
  ('pelna', 'Konsulowie; senat; trybuni ludowi.', 2, [], False),
  ('inne_slowa', 'Dwóch konsulów, senat i trybuni plebejuszy.', 2, [], False),
  ('czesciowa', 'Konsulowie; senat; edylowie.', 1, ['trybuni ludowi'], False),
  ('czesciowa2', 'Konsulowie; zgromadzenie ludowe; trybuni ludowi.', 1, ['senat'], False),
  ('bledna', 'Królowie; rada starszych; cenzorzy.', 0, ['konsulowie', 'senat', 'trybuni ludowi'], False),
 ]),
 ('h-xviii-wiek-06/2', 'wyjasnij', 'proba', [
  ('pelna', 'Liberum veto paraliżowało obrady sejmu, a magnaci kierowali się prywatą i dopuszczali się zdrady (Targowica).', 2, [], False),
  ('inne_slowa', 'Słabość władzy królewskiej i anarchia oraz mała armia i pusty skarb.', 2, [], False),
  ('czesciowa', 'Liberum veto.', 1, ['druga wewnętrzna przyczyna (np. prywata magnatów, słaba armia)'], False),
  ('popr_plus_blad', 'Liberum veto oraz atak Rosji na Polskę.', 1, ['druga przyczyna wewnętrzna (atak Rosji jest zewnętrzny)'], False),
  ('bledna', 'Zabory dokonały Rosja, Prusy i Austria.', 0, ['dwie przyczyny wewnętrzne'], False),
 ]),
 ('h-ii-wojna-28/1', 'przyporzadkuj', 'proba', [
  ('pelna', 'A – Irena Sendlerowa; B – Ulmowie; C – Antonina i Jan Żabińscy.', 2, [], False),
  ('inne_slowa', 'A – Irena Sendler, B – rodzina Ulmów z Markowej, C – Jan i Antonina Żabińscy.', 2, [], False),
  ('czesciowa', 'A – Irena Sendlerowa; B – Ulmowie; C – Wanda Półtawska.', 1, ['C – Antonina i Jan Żabińscy'], False),
  ('czesciowa2', 'A – Irena Sendlerowa; B – Ulmowie.', 1, ['C – Antonina i Jan Żabińscy'], False),
  ('bledna', 'A – Żabińscy; B – Sendlerowa; C – Ulmowie.', 0, ['A – Sendlerowa', 'B – Ulmowie', 'C – Żabińscy'], False),
 ]),
 ('h-sredniowiecze-79/2', 'argument', 'proba', [
  ('pelna', 'Za: dynastia zyskała prestiż i wpływy w Europie Środkowej. Przeciw: Polska nie zyskała ziem i angażowała siły w cudze sprawy, a trony szybko przejęli Habsburgowie.', 2, [], False),
  ('czesciowa', 'Za: Jagiellonowie mieli duże wpływy w Europie Środkowej.', 1, ['argument przeciw'], False),
  ('czesciowa2', 'Przeciw: Polska nie zyskała ziem, a trony przejęli Habsburgowie.', 1, ['argument za'], False),
  ('ogolnik', 'Można znaleźć wiele argumentów za i przeciw, ale to była dobra polityka.', 0, ['konkretny argument za', 'konkretny argument przeciw'], False),
  ('bledna', 'Za: Polska zdobyła Śląsk. Przeciw: Jagiellonowie byli słabymi władcami.', 0, ['poprawny argument za', 'poprawny argument przeciw'], False),
 ]),
]
