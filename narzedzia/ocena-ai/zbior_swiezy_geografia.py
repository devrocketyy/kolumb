# Część „świeża” zbioru testowego (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE (IndexLab), wzorce wg klucza i zasad z arkusza.
P = 'geografia'
Z = [
 ('2023-czerwiec/19.1', 'wykaz', 'swiezy', [
  ('pelna', 'Z powiatów o wysokim bezrobociu ludzie wyjeżdżają, a do powiatów o niskim bezrobociu, np. wokół Warszawy, napływają.', 1, [], False),
  ('inne_slowa', 'Mieszkańcy regionów z dużym bezrobociem przenoszą się w okolice Warszawy, gdzie bezrobocie jest niskie.', 1, [], False),
  ('ogolnik', 'Ludzie migrują za pracą.', 0, ['odpływ z powiatów o wysokim bezrobociu, napływ tam, gdzie jest niskie'], False),
  ('bledna', 'Do powiatów z wysokim bezrobociem napływają ludzie, bo tam jest taniej.', 0, ['kierunek migracji: z powiatów o wysokim bezrobociu'], False),
 ]),
 ('2025-czerwiec/5.1', 'rozstrzygnij', 'swiezy', [
  ('pelna', '1 – P, 2 – F.', 1, [], False),
  ('bledna', '1 – F, 2 – P.', 0, ['1 – P', '2 – F'], False),
  ('bledna2', '1 – P, 2 – P.', 0, ['2 – F'], False),
 ]),
 ('2023-czerwiec/12.2', 'wyjasnij', 'swiezy', [
  ('pelna', 'Wietrzenie fizyczne (wahania temperatury, zamarzanie wody w szczelinach) rozkruszyło skałę, a okruchy spadły grawitacyjnie i zgromadziły się u podnóża.', 2, [], False),
  ('czesciowa', 'Skała została rozkruszona przez wietrzenie fizyczne, a okruchy leżą u podnóża.', 1, ['przemieszczenie okruchów: spadanie (odpadanie) pod wpływem grawitacji'], False),
  ('popr_plus_blad', 'Wietrzenie fizyczne rozkruszyło skałę, a okruchy naniosła rzeka.', 1, ['okruchy spadły grawitacyjnie (odpadanie)'], False),
  ('bledna', 'Rumowisko utworzył lodowiec, który wypchnął skały.', 0, ['wietrzenie fizyczne', 'odpadanie grawitacyjne okruchów'], False),
 ]),
 ('2024-maj/4.1', 'wykaz', 'swiezy', [
  ('pelna', 'X to hałdy, czyli zwałowiska skały płonnej wydobytej razem z węglem; Y to nasyp, po którym biegła bocznica kolejowa do wywozu węgla.', 2, [], False),
  ('czesciowa', 'X to hałdy skały płonnej, a Y to staw osiadania.', 1, ['Y – nasyp bocznicy kolejowej do wywozu węgla'], False),
  ('bledna', 'X to wyrobiska odkrywkowe, a Y to zbiornik wodny.', 0, ['X – hałdy', 'Y – nasyp bocznicy kolejowej'], False),
 ]),
 ('2024-grudzien/15.1', 'podaj', 'swiezy', [
  ('pelna', 'A – 2, kenozoik; B – 3, kenozoik; C – 1, mezozoik.', 2, [], False),
  ('czesciowa', 'A – 2, kenozoik; B – 3, mezozoik; C – 1, mezozoik.', 1, ['wiek odkrywki B: kenozoik'], True),
  ('bledna', 'A – 1, mezozoik; B – 2, mezozoik; C – 3, kenozoik.', 0, ['A – 2, kenozoik', 'B – 3, kenozoik', 'C – 1, mezozoik'], False),
 ]),
]
