# Część „świeża” zbioru testowego (nie używana do strojenia instrukcji). Odpowiedzi AUTORSKIE (IndexLab), wzorce wg klucza i zasad z arkusza.
P = 'chemia'
Z = [
 ('2024-czerwiec/31', 'rozstrzygnij', 'swiezy', [
  ('pelna', '1 – F, 2 – P.', 1, [], False),
  ('inne_slowa', 'Pierwsze zdanie jest fałszywe, a drugie prawdziwe.', 1, [], False),
  ('bledna', '1 – P, 2 – P.', 0, ['1 – F (nie istnieją achiralne cząsteczki lecytyny)'], False),
  ('bledna2', '1 – F, 2 – F.', 0, ['2 – P (lecytyna jest powierzchniowo czynna)'], False),
 ]),
 ('2025-czerwiec/14', 'podaj', 'swiezy', [
  ('pelna', '2Cr + 6H⁺ + O₂ → 2Cr³⁺ + H₂ + 2H₂O', 1, [], False),
  ('inne_slowa', '2Cr + 6H⁺ + O₂ → 2Cr³⁺ + 2H₂O + H₂', 1, [], False),
  ('bledna', 'Cr + 2H⁺ → Cr²⁺ + H₂', 0, ['równanie sumaryczne z O₂ i Cr³⁺'], False),
  ('czesciowa', '2Cr + 6H⁺ → 2Cr³⁺ + 3H₂', 0, ['uwzględnienie O₂ i powstawania wody'], True),
 ]),
 ('2026-czerwiec/27', 'podaj', 'swiezy', [
  ('pelna', 'NaOH(aq); anion (CH₃)₂CH–CH=CH–(CH₂)₄–COO⁻', 2, [], False),
  ('czesciowa', 'NaOH(aq); amina (CH₃)₂CH–CH=CH–(CH₂)₄–CH₂NH₂', 1, ['wzór drugiego produktu: anion kwasu karboksylowego'], False),
  ('bledna', 'H₂SO₄(aq); fenol', 0, ['odczynnik NaOH(aq)', 'wzór anionu kwasu karboksylowego'], False),
 ]),
 ('2025-czerwiec/10.1', 'podaj', 'swiezy', [
  ('pelna', 'NaI – jodek sodu; chlor jest silniejszym utleniaczem niż jod.', 2, [], False),
  ('czesciowa', 'NaI – jodek sodu; chlor jest słabszym utleniaczem niż jod.', 1, ['chlor jest silniejszym utleniaczem niż jod'], False),
  ('bledna', 'NaF – fluorek sodu; chlor jest silniejszym utleniaczem niż fluor.', 0, ['NaI – jodek sodu', 'chlor jest silniejszym utleniaczem niż jod'], False),
 ]),
]
