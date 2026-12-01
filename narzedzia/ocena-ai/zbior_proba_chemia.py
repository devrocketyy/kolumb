# Próbka z banku zadań autorskich (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE, wzorce wg klucza i zasad zadania.
P = 'chemia'
Z = [
 ('b-redoks-03/1', 'oblicz', 'proba', [
  ('pelna', 'SEM = 0 − (−0,44) = 0,44 V.', 1, [], False),
  ('inne_slowa', '0,44 V', 1, [], False),
  ('bledna', 'SEM = −0,44 V.', 0, ['SEM = 0,44 V (E° katody − E° anody)'], False),
  ('bledna2', 'SEM = 0,88 V.', 0, ['SEM = 0,44 V'], False),
 ]),
 ('b-nieorganiczne-14/1', 'podaj', 'proba', [
  ('pelna', 'Azot zmienia stopień utlenienia z −III na +II.', 1, [], False),
  ('inne_slowa', 'Stopień utlenienia azotu rośnie z −3 do +2.', 1, [], False),
  ('bledna', 'Z −III na +IV.', 0, ['z −III na +II'], False),
  ('bledna2', 'Z +II na −III.', 0, ['kierunek zmiany: z −III na +II'], False),
 ]),
 ('b-roztwory-wodne-19/1', 'podaj', 'proba', [
  ('pelna', 'Ba²⁺ + 2OH⁻ + 2H⁺ + SO₄²⁻ → BaSO₄↓ + 2H₂O', 1, [], False),
  ('inne_slowa', 'Ba²⁺ + SO₄²⁻ + 2H⁺ + 2OH⁻ → BaSO₄↓ + 2H₂O', 1, [], False),
  ('bledna', 'Ba(OH)₂ + H₂SO₄ → BaSO₄↓ + 2H₂O', 0, ['zapis jonowy'], False),
  ('bledna2', 'Ba²⁺ + OH⁻ + H⁺ + SO₄²⁻ → BaSO₄↓ + H₂O', 0, ['współczynniki 2OH⁻, 2H⁺, 2H₂O'], False),
 ]),
 ('b-umiejetnosci-03/1', 'wyjasnij', 'proba', [
  ('pelna', 'CaCO₃ jest trudno rozpuszczalny i nie rozpisuje się go na jony; poprawnie: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O.', 1, [], False),
  ('inne_slowa', 'Węglan wapnia to osad, więc zapisujemy go w całości: CaCO₃ + 2H⁺ → Ca²⁺ + H₂O + CO₂↑.', 1, [], False),
  ('czesciowa', 'Błąd polega na rozpisaniu CaCO₃ na jony.', 0, ['poprawny zapis: CaCO₃ + 2H⁺ → Ca²⁺ + CO₂ + H₂O'], False),
  ('bledna', 'Brakuje jonów Cl⁻ po obu stronach, trzeba dopisać CaCl₂.', 0, ['CaCO₃ nie rozpisuje się na jony (trudno rozpuszczalny)'], False),
 ]),
 ('b-stechiometria-67/1', 'oblicz', 'proba', [
  ('pelna', 'n(C₂H₂) = 22,4/22,4 = 1 mol; z równania CaC₂ + 2H₂O → Ca(OH)₂ + C₂H₂ n(CaC₂) = 1 mol, m = 64 g; 64/80 · 100% = 80%.', 2, [], False),
  ('inne_slowa', 'Z równania: 1 mol C₂H₂ powstaje z 1 mola CaC₂ = 64 g, więc czystość karbidu to 64/80 = 80%.', 2, [], False),
  ('czesciowa', 'n(C₂H₂) = 1 mol, więc n(CaC₂) = 1 mol i m = 64 g. 64/80 = 0,8, czyli 8%.', 1, ['wynik 80%'], False),
  ('wynik_bez_obliczen', '80%', 0, ['obliczenia (metoda); sam wynik bez metody nie daje punktu'], False),
  ('bledna', 'm(CaC₂) = 22,4 g, więc 22,4/80 · 100% = 28%.', 0, ['n(C₂H₂) = 1 mol → m(CaC₂) = 64 g', '80%'], False),
 ]),
 ('b-roztwory-wodne-11/1', 'oblicz', 'proba', [
  ('pelna', 'pKa = 5,0 − log(0,2/0,1) = 4,7; Ka = 10^(−4,7) ≈ 2·10⁻⁵.', 2, [], False),
  ('inne_slowa', 'Z równania bufora pH = pKa + log([A⁻]/[HA]) mam pKa = 5 − log 2 ≈ 4,7, a Ka = 10^(−4,7) ≈ 2·10⁻⁵.', 2, [], False),
  ('czesciowa', 'pKa = 4,7.', 1, ['Ka = 2·10⁻⁵'], False),
  ('bledna', 'pKa = 5,3; Ka = 5·10⁻⁶.', 0, ['pKa = 4,7', 'Ka = 2·10⁻⁵'], False),
  ('bledna2', 'pKa = 5, Ka = 10⁻⁵.', 0, ['uwzględnienie stosunku stężeń soli i kwasu: pKa = 4,7'], False),
 ]),
 ('b-roztwory-wodne-42/1', 'podaj', 'proba', [
  ('pelna', 'I – kwasowy, bo jony NH₄⁺ ulegają hydrolizie; II – zasadowy, bo jony CH₃COO⁻ ulegają hydrolizie; III – obojętny.', 2, [], False),
  ('inne_slowa', 'Roztwór I jest kwasowy, bo jony NH₄⁺ oddają proton wodzie; II jest zasadowy, bo jony CH₃COO⁻ przyłączają proton; III jest obojętny (sól mocnej zasady i mocnego kwasu).', 2, [], False),
  ('czesciowa', 'I – kwasowy, II – zasadowy, III – obojętny.', 1, ['uzasadnienie dla I i II (hydroliza NH₄⁺ i CH₃COO⁻)'], False),
  ('bledna', 'I, II i III – obojętne, bo zmieszano równomolowe ilości.', 0, ['I – kwasowy', 'II – zasadowy', 'uzasadnienie hydrolizą'], False),
  ('ogolnik', 'Sole hydrolizują, więc odczyn zależy od jonów w roztworze.', 0, ['odczyn każdego roztworu', 'uzasadnienie dla I i II'], False),
 ]),
 ('b-wiazania-02/1', 'wyjasnij', 'proba', [
  ('pelna', 'Woda tworzy wiązania wodorowe, bo tlen jest silnie elektroujemny, dlatego wrze w wyższej temperaturze. Od H₂S do H₂Te rośnie masa i rozmiar cząsteczek, więc silniejsze są oddziaływania van der Waalsa.', 2, [], False),
  ('inne_slowa', 'Anomalię wody powodują wiązania wodorowe między jej cząsteczkami. W szeregu H₂S–H₂Te temperatura wrzenia rośnie, bo większe cząsteczki mają silniejsze oddziaływania van der Waalsa.', 2, [], False),
  ('czesciowa', 'Woda ma wysoką temperaturę wrzenia, bo tworzy wiązania wodorowe.', 1, ['trend H₂S → H₂Te: rosnąca masa i oddziaływania van der Waalsa'], False),
  ('czesciowa2', 'Od H₂S do H₂Te rośnie masa cząsteczek, więc rosną oddziaływania van der Waalsa i temperatura wrzenia.', 1, ['anomalia wody: wiązania wodorowe'], False),
  ('bledna', 'Woda wrze wyżej, bo jest cieczą, a pozostałe są gazami, i ma najmniejszą masę cząsteczkową.', 0, ['wiązania wodorowe', 'rosnące oddziaływania van der Waalsa'], False),
 ]),
]
