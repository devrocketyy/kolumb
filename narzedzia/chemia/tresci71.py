# Treści kursu chemii — porcja 71: przykłady obliczeniowe w najsłabszych poddziałach (wzory, promieniotwórczość, rozpuszczalność, mieszanie).
T = {}

T['c-wzory'] = dict(F=[
 ('Przykład: związek zawiera 40% C, 6,7% H i 53,3% O', 'n(C) : n(H) : n(O) = 3,33 : 6,7 : 3,33 = 1 : 2 : 1 → wzór empiryczny CH₂O.'),
 ('Przykład: wzór empiryczny CH₂O, M = 180 g/mol', '180 / 30 = 6 → wzór rzeczywisty C₆H₁₂O₆.'),
 ('Przykład: 0,1 mola węglowodoru spalono do 0,4 mola CO₂ i 0,5 mola H₂O', 'C: 0,4/0,1 = 4; H: 2·0,5/0,1 = 10 → C₄H₁₀.'),
 ('Masa molowa gazu z gęstości względnej', 'M = D · M(odniesienia); np. D względem H₂ = 22 → M = 44 g/mol.'),
 ('Masa molowa gazu z gęstości w warunkach normalnych', 'M = d · 22,4 dm³/mol; np. d = 1,25 g/dm³ → M = 28 g/mol.'),
 ('Przykład: hydrat CuSO₄·xH₂O stracił 36% masy po prażeniu', 'Na 64 g CuSO₄ przypada 36 g H₂O: x = (36/18)/(64/160) = 2/0,4 = 5 → CuSO₄·5H₂O.'),
 ('Ile % wody zawiera CuSO₄·5H₂O?', '90 / 250 · 100% = 36%.'),
 ('Ile % azotu zawiera NH₄NO₃?', '28 / 80 · 100% = 35%.'),
 ('Przy jakim stosunku mnożyć przez 4?', 'Gdy wychodzi ok. x,25 lub x,75 (np. 1 : 1,25 → 4 : 5).'),
], Q=[
 ('Wzór empiryczny związku o składzie 75% C i 25% H to:', ['*CH₄', 'C₂H₆', 'CH₃', 'C₃H₈'], 'C : H = 6,25 : 25 = 1 : 4.'),
 ('Gaz o gęstości względnej względem wodoru równej 16 ma masę molową:', ['16 g/mol', '*32 g/mol', '8 g/mol', '64 g/mol'], 'M = 16 · 2 g/mol.'),
 ('Wzór empiryczny CH₂, M = 56 g/mol. Wzór rzeczywisty to:', ['C₂H₄', 'C₃H₆', '*C₄H₈', 'C₅H₁₀'], '56 / 14 = 4.'),
])

T['c-promieniotworczosc'] = dict(F=[
 ('Przykład: ile zostaje z 80 mg po 4 okresach półtrwania?', '80 · (½)⁴ = 5 mg.'),
 ('Przykład: z 64 g zostało 4 g w 20 dni. T½ = ?', '64 → 4 to 4 okresy półtrwania (÷16) → T½ = 20 / 4 = 5 dni.'),
 ('Jaki % izotopu rozpadł się po 3 okresach półtrwania?', 'Zostaje 12,5%, czyli rozpadło się 87,5%.'),
 ('Przykład: ²³⁸U → ²⁰⁶Pb — liczba przemian', 'Δ masy = 32 → 8 przemian α (Z spada o 16, do 76); Pb ma Z = 82 → 6 przemian β⁻.'),
 ('Przemiana α — zmiana A i Z', 'A maleje o 4, Z maleje o 2 — pierwiastek przesuwa się o dwa miejsca w lewo w układzie okresowym.'),
 ('Przemiana β⁻ — zmiana A i Z', 'A bez zmian, Z rośnie o 1 — pierwiastek przesuwa się o jedno miejsce w prawo.'),
 ('Promieniowanie γ — zmiana A i Z', 'Brak zmian liczby masowej i atomowej — jądro traci tylko nadmiar energii.'),
 ('Okres półtrwania a warunki', 'Nie zależy od temperatury, ciśnienia ani od tego, w jakim związku chemicznym jest izotop.'),
], Q=[
 ('Po 3 okresach półtrwania z 40 g izotopu zostaje:', ['*5 g', '10 g', '13,3 g', '20 g'], '40 · (½)³.'),
 ('W wyniku przemiany β⁻ izotopu ²³⁴Th powstaje:', ['²³⁰Ra', '²³⁴Ac', '*²³⁴Pa', '²³⁸U'], 'Z rośnie o 1: Th (90) → Pa (91).'),
 ('Okres półtrwania izotopu:', ['skraca się w wysokiej temperaturze', '*nie zależy od warunków zewnętrznych', 'zależy od masy próbki', 'wydłuża się w związkach chemicznych'], 'To stała charakterystyczna dla izotopu.'),
])

T['c-rozpuszczalnosc'] = dict(F=[
 ('Przykład: rozpuszczalność 36 g/100 g wody. Cp roztworu nasyconego?', '36 / 136 · 100% ≈ 26,5%.'),
 ('Przykład: ile soli rozpuści się w 250 g wody (R = 40 g/100 g)?', '40 · 2,5 = 100 g.'),
 ('Przykład: 220 g nasyconego roztworu KNO₃ (R = 120 g w 60°C) ochłodzono do 20°C (R = 32 g)', 'W 220 g jest 120 g soli i 100 g wody; w 20°C zostaje 32 g → wykrystalizuje 88 g.'),
 ('Przykład: Ks(AgCl) = 1,8·10⁻¹⁰. Rozpuszczalność molowa?', 's = √Ks ≈ 1,34·10⁻⁵ mol/dm³.'),
 ('Ks dla soli typu AB₂', 'Ks = s · (2s)² = 4s³ → s = ∛(Ks/4).'),
 ('Porównywanie rozpuszczalności po Ks', 'Bezpośrednio po wartości Ks można porównywać tylko sole tego samego typu (np. AB z AB).'),
], Q=[
 ('Rozpuszczalność soli wynosi 25 g/100 g wody. Stężenie roztworu nasyconego to:', ['25%', '*20%', '33%', '12,5%'], '25 / 125 · 100%.'),
 ('Rozpuszczalność tlenu w wodzie rośnie, gdy:', ['*temperatura maleje, a ciśnienie rośnie', 'temperatura i ciśnienie rosną', 'temperatura rośnie, a ciśnienie maleje', 'temperatura i ciśnienie maleją'], 'Gazy lepiej rozpuszczają się w zimnej wodzie pod ciśnieniem.'),
 ('Dodanie NaCl do nasyconego roztworu AgCl:', ['zwiększa rozpuszczalność AgCl', '*zmniejsza rozpuszczalność AgCl', 'nie wpływa na rozpuszczalność AgCl', 'zmienia wartość Ks'], 'Efekt wspólnego jonu Cl⁻.'),
])

T['c-mieszanie'] = dict(F=[
 ('Przykład: 200 g 10% + 300 g 20% roztworu', '(20 + 60) / 500 · 100% = 16%.'),
 ('Przykład: ile wody dodać do 100 g 30% roztworu, by otrzymać 10%?', 'Masa substancji 30 g → roztwór 300 g → dodać 200 g wody.'),
 ('Przykład: ile wody odparować z 200 g 5% roztworu, by otrzymać 20%?', '10 g substancji → roztwór 50 g → odparować 150 g wody.'),
 ('Przykład: 100 cm³ 0,5 M roztworu rozcieńczono do 250 cm³', 'n = 0,05 mol → c = 0,05 / 0,25 = 0,2 mol/dm³.'),
 ('Przykład reguły krzyża: 40% i 10% → 20%', 'Części: 40% → 20−10 = 10; 10% → 40−20 = 20 → stosunek mas 1 : 2.'),
 ('Przeliczenie cₚ na c — wzór', 'c = cₚ · d · 10 / M (d w g/cm³); np. 36,5% HCl, d = 1,18 → c ≈ 11,8 mol/dm³.'),
], Q=[
 ('Zmieszano 100 g 10% i 100 g 30% roztworu. Stężenie wynosi:', ['40%', '*20%', '15%', '25%'], '40 g / 200 g.'),
 ('Aby z 50 g 20% roztworu otrzymać 10%, trzeba dodać wody:', ['25 g', '*50 g', '100 g', '10 g'], 'Roztwór musi mieć 100 g.'),
 ('200 cm³ roztworu 1 M rozcieńczono do 1 dm³. Stężenie wynosi:', ['0,5 mol/dm³', '*0,2 mol/dm³', '0,1 mol/dm³', '2 mol/dm³'], 'n = 0,2 mol w 1 dm³.'),
])
