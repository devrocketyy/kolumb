# Część „świeża” zbioru testowego (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE (IndexLab), wzorce wg klucza i zasad z arkusza.
P = 'biologia'
Z = [
 ('2025-czerwiec/22.1', 'podaj', 'swiezy', [
  ('pelna', 'Milin amerykański → koliberek, orlik kanadyjski → koliberek, wywilżna → koliberek, koliberek → kot domowy.', 1, [], False),
  ('inne_slowa', 'Koliberek odżywia się milinem, orlikiem i wywilżną, a koliberka zjada kot domowy.', 1, [], False),
  ('czesciowa', 'Koliberek → kot domowy.', 0, ['trzy powiązania: milin, orlik i wywilżna → koliberek'], False),
  ('bledna', 'Kot domowy → koliberek → milin amerykański, orlik kanadyjski, wywilżna.', 0, ['kierunek zależności pokarmowych (do koliberka, potem do kota)'], False),
 ]),
 ('2026-czerwiec/5.1', 'okresl', 'swiezy', [
  ('pelna', 'Naświetlanie nasion czerwonym światłem (660 nm) wpływa na suchą masę siewek soi – w zależności od dawki może ją zwiększać lub zmniejszać.', 1, [], False),
  ('inne_slowa', 'Czerwone światło działa na przyrost suchej masy siewek soi, a efekt zależy od dawki: raz ją zwiększa, raz zmniejsza.', 1, [], False),
  ('ogolnik', 'Światło wpływa na wzrost roślin.', 0, ['czerwone światło 660 nm, sucha masa siewek soi, zależność od dawki'], False),
  ('bledna', 'Soja do kiełkowania potrzebuje ciemności, a światło czerwone zawsze hamuje wzrost.', 0, ['zależność od dawki – efekt może być dodatni lub ujemny'], False),
 ]),
 ('2023-maj/5.4', 'wykaz', 'swiezy', [
  ('pelna', '1. Wstępne wiązanie CO₂ i jego uwolnienie w pochwie okołowiązkowej daje tam wysokie stężenie CO₂ przy RuBisCO. 2. Bez PS II nie ma fotolizy wody, więc nie powstaje tlen konkurujący z CO₂ o RuBisCO.', 2, [], False),
  ('czesciowa', 'Dzięki dwuetapowemu wiązaniu CO₂ w pochwie jest duże stężenie CO₂, więc RuBisCO rzadziej wiąże tlen.', 1, ['związek z brakiem PS II (brak fotolizy wody, brak O₂)'], False),
  ('popr_plus_blad', '1. Wstępne wiązanie CO₂ zwiększa jego stężenie w pochwie. 2. Brak PS II oznacza, że w pochwie nie zachodzi cykl Calvina.', 1, ['brak fotolizy wody i tlenu w komórkach pochwy'], False),
  ('bledna', 'Rośliny C4 lepiej radzą sobie z suszą i wysoką temperaturą.', 0, ['oba związki: wysokie stężenie CO₂ w pochwie; brak tlenu z fotolizy'], False),
 ]),
 ('2026-czerwiec/2.1', 'podaj', 'swiezy', [
  ('pelna', 'Wakuola – gromadzi substancje i utrzymuje turgor; ściana komórkowa – chroni komórkę i nadaje kształt; chloroplast – miejsce fotosyntezy.', 2, [], False),
  ('czesciowa', 'Wakuola – gromadzenie substancji, turgor; ściana komórkowa – ochrona i kształt; chloroplast – oddychanie komórkowe.', 1, ['funkcja chloroplastu: fotosynteza'], False),
  ('bledna', 'Wakuola – synteza białek; ściana komórkowa – ruch komórki; chloroplast – oddychanie.', 0, ['funkcje wszystkich trzech struktur'], False),
 ]),
 ('2025-maj/14.1', 'podaj', 'swiezy', [
  ('pelna', 'E1 – restryktaza: tnie DNA plazmidu i obcego DNA w określonych miejscach; E2 – ligaza: łączy fragmenty DNA wiązaniami fosfodiestrowymi.', 2, [], False),
  ('inne_slowa', 'E1 to restryktaza, która przecina DNA w konkretnych sekwencjach, a E2 to ligaza, która skleja fragmenty DNA.', 2, [], False),
  ('czesciowa', 'E1 – restryktaza, tnie DNA. E2 – helikaza, rozplata nici.', 1, ['E2 – ligaza łącząca fragmenty DNA'], False),
  ('bledna', 'E1 – helikaza rozplata DNA, E2 – restryktaza łączy plazmid.', 0, ['E1 – restryktaza (cięcie), E2 – ligaza (łączenie)'], False),
 ]),
]
