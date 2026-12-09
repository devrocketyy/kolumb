# Nowe rysunki biologii (styl v2) dla działów, które miały tylko schematy kroków.
# R(uid, tytuł, opis, uwaga, svg, *piny) — pin = (x, y, nazwa, opis); numer pinu = data-z struktury.
# Wstawianie do JSON: python3 narzedzia/biologia/wstaw_nowe.py; zbuduj-biologie.py dołącza je przez hak w schematy1.py.
import math
from styl_schematow import strzalka, tekst
from diagramy_anatomia import z, k, arc, pt, osie

NOWE_RYS = []


def R(uid, tytul, opis, uwaga, svg, *piny):
    NOWE_RYS.append(dict(uid=uid, typ='rysunek', tytul=tytul, opis=opis, uwaga=uwaga, svg=svg, viewBox='0 0 400 300',
                         znaczniki=[(x, y, x, y, n, d) for x, y, n, d in piny]))


def ar(pts, kol='neu', gr=2.4):
    return strzalka(pts, kol, gr)


def tlo(kol='neu'):
    return '<rect style="fill:var(--sch-cyto)" x="0" y="0" width="400" height="300" rx="0"/>'


def kom(cx, cy, r, kol='neu', jadro=None, extra=''):
    o = f'<circle class="w" cx="{cx}" cy="{cy}" r="{r}"/>'
    if jadro:
        o += f'<g class="k-{jadro}"><circle class="w" cx="{cx}" cy="{cy}" r="{r * .38:.1f}"/></g>'
    return k(kol, o + extra)


# ---------------- WĘGLOWODANY ----------------
_C = {1: (300, 140), 2: (250, 192), 3: (150, 192), 4: (100, 140), 5: (150, 96), 'O': (250, 96)}
_wiaz = lambda a, b, w=2.4: f'<path class="l" style="stroke-width:{w}" d="M{_C[a][0]} {_C[a][1]} L{_C[b][0]} {_C[b][1]}"/>'
_sub = lambda c, dy, t: (f'<path class="l" style="stroke-width:2" d="M{_C[c][0]} {_C[c][1]} L{_C[c][0]} {_C[c][1] + dy}"/>'
                         + tekst(_C[c][0], _C[c][1] + dy + (14 if dy > 0 else -4), t, 'tx'))
R('b-weglowodany', 'α-D-glukoza — wzór pierścieniowy (Haworth)',
  'Pierścień piranozowy glukozy w projekcji Hawortha — rysunek autorski IndexLab.',
  'Anomer α ma grupę OH przy C1 pod płaszczyzną pierścienia (po tej samej stronie co OH przy C4 w zapisie Hawortha), anomer β — nad nią. Skrobia i glikogen zbudowane są z α-glukozy, celuloza z β-glukozy.',
  k('neu', _wiaz(2, 3, 6), _wiaz(1, 2, 4), _wiaz(3, 4, 4), _wiaz(4, 5), _wiaz(5, 'O'), _wiaz('O', 1),
    _sub(2, 40, 'OH'), _sub(3, -40, 'OH'), _sub(4, 40, 'OH'), _sub(2, -30, 'H'), _sub(3, 30, 'H'), _sub(4, -30, 'H'), _sub(1, -34, 'H'))
  + z(1, 'cze', '<circle class="p" cx="300" cy="140" r="7"/>')
  + z(2, 'cze', '<path class="l" style="stroke-width:3" d="M300 140 L300 186"/>', tekst(300, 204, 'OH', 'tx-b'))
  + z(3, 'zie', '<path class="l" style="stroke-width:3" d="M150 96 L150 50"/>', tekst(150, 42, 'CH₂OH', 'tx-b'))
  + z(0, 'nie', '<circle class="w" cx="250" cy="96" r="13"/>', tekst(250, 101, 'O', 'tx-b'))
  + tekst(312, 145, '1', 'tx-m', 'start') + tekst(84, 145, '4', 'tx-m', 'end'),
  (250, 96, 'Tlen w pierścieniu', 'Pierścień tworzy się, gdy OH przy C5 reaguje z grupą aldehydową C1'),
  (300, 140, 'Węgiel anomeryczny C1', 'Dawny węgiel grupy aldehydowej'),
  (300, 194, 'Grupa OH przy C1 (anomer α)', 'Pod płaszczyzną pierścienia — w β byłaby nad nią'),
  (150, 66, 'Węgiel C6 (grupa CH₂OH)', 'Leży poza pierścieniem, nad jego płaszczyzną'))

# ---------------- BIOTECHNOLOGIA TRADYCYJNA ----------------
R('b-biotech-tradycyjna', 'Bioreaktor (fermentor)',
  'Uproszczona budowa fermentora do hodowli mikroorganizmów — rysunek autorski IndexLab.',
  'W fermentorze kontroluje się temperaturę, pH, natlenienie i mieszanie — tak uzyskuje się np. antybiotyki, enzymy, kwas cytrynowy czy insulinę z bakterii GMO.',
  tlo()
  + z(2, 'nie', '<rect class="w" x="104" y="52" width="192" height="230" rx="26"/>', ar([(70, 250), (104, 250)], 'nie', 2), ar([(296, 80), (336, 80)], 'nie', 2))
  + k('neu', '<rect class="w" style="fill:var(--surface)" x="118" y="64" width="164" height="206" rx="18"/>')
  + z(4, 'zie', '<path class="w" style="stroke:none" d="M119 112 L281 112 L281 252 Q281 269 264 269 L136 269 Q119 269 119 252Z"/>',
      *(f'<circle class="p" style="stroke:none;opacity:.6" cx="{x}" cy="{y}" r="2.6"/>' for x, y in ((140, 140), (170, 210), (240, 130), (260, 230), (150, 250), (230, 180), (200, 150), (180, 240))))
  + z(0, 'neu', '<rect class="w" x="186" y="20" width="28" height="24" rx="3"/>', '<path class="l" style="stroke-width:3" d="M200 44 L200 230"/>',
      '<path class="w" d="M176 160 L224 160 L224 168 L176 168Z M176 220 L224 220 L224 228 L176 228Z"/>')
  + z(1, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M40 262 L160 262 L160 252 L240 252"/>', *(f'<circle class="l" style="fill:var(--surface);stroke-width:1.4" cx="{x}" cy="{y}" r="4"/>' for x, y in ((170, 236), (190, 244), (214, 234), (230, 242), (196, 206), (176, 196))))
  + z(3, 'fio', '<path class="l" style="stroke-width:4" d="M250 40 L250 196"/>', '<circle class="p" cx="250" cy="200" r="6"/>'),
  (200, 120, 'Mieszadło', 'Równomiernie rozprowadza komórki, składniki pokarmowe i tlen'),
  (60, 262, 'Doprowadzenie jałowego powietrza', 'Napowietrzanie hodowli tlenowej (bełkotka na dnie)'),
  (296, 160, 'Płaszcz chłodzący', 'Krąży w nim woda — odbiera ciepło wydzielane przez mikroorganizmy'),
  (250, 140, 'Sonda pomiarowa', 'Czujniki pH, temperatury i stężenia tlenu'),
  (150, 180, 'Pożywka z mikroorganizmami', 'Jałowe podłoże zaszczepione wybranym szczepem'))


# ---------------- INŻYNIERIA GENETYCZNA ----------------
def luk(cx, cy, r, a0, a1, kol, gr=14):
    return k(kol, f'<path class="l" style="stroke-width:{gr};fill:none;stroke-linecap:butt" d="{arc(cx, cy, r, a0, a1)}"/>')


R('b-techniki', 'Plazmid rekombinowany (wektor)',
  'Mapa plazmidu bakteryjnego z wklonowanym genem — rysunek autorski IndexLab.',
  'Plazmid i obcy DNA tnie się tym samym enzymem restrykcyjnym, by powstały komplementarne lepkie końce; łączy je ligaza. Gen oporności na antybiotyk pozwala wyselekcjonować bakterie, które przyjęły wektor.',
  k('neu', '<circle class="l" style="fill:none;stroke-width:14;opacity:.25" cx="200" cy="150" r="96"/>')
  + z(0, 'fio', luk(200, 150, 96, 150, 190, 'fio').replace('<g class="k-fio">', '').replace('</g>', ''))
  + z(1, 'pom', luk(200, 150, 96, 220, 300, 'pom').replace('<g class="k-pom">', '').replace('</g>', ''))
  + z(4, 'zie', luk(200, 150, 96, 330, 345, 'zie').replace('<g class="k-zie">', '').replace('</g>', ''))
  + z(2, 'cze', luk(200, 150, 96, 352, 430, 'cze').replace('<g class="k-cze">', '').replace('</g>', ''))
  + z(3, 'neu', *(f'<path class="l" style="stroke-width:3" d="M{pt(200, 150, 82, a)[0]} {pt(200, 150, 82, a)[1]} L{pt(200, 150, 112, a)[0]} {pt(200, 150, 112, a)[1]}"/>' for a in (350, 72)))
  + tekst(200, 146, 'plazmid', 'tx-m') + tekst(200, 164, '≈ 5000 pz', 'tx-m'),
  (*pt(200, 150, 96, 170), 'Miejsce startu replikacji (ori)', 'Pozwala plazmidowi powielać się w bakterii'),
  (*pt(200, 150, 96, 260), 'Gen oporności na antybiotyk', 'Marker selekcyjny — przeżywają tylko bakterie z plazmidem'),
  (*pt(200, 150, 96, 30), 'Wklonowany gen', 'Obcy DNA, np. gen ludzkiej insuliny'),
  (*pt(200, 150, 112, 72), 'Miejsce restrykcyjne', 'Sekwencja rozpoznawana i cięta przez enzym restrykcyjny'),
  (*pt(200, 150, 96, 337), 'Promotor', 'Umożliwia ekspresję wklonowanego genu w bakterii'))

_pasma = {0: (78, 104, 140, 170, 196, 220), 1: (118, 200), 2: (100, 160, 212), 3: (118, 200)}
R('b-techniki', 'Elektroforeza DNA w żelu',
  'Rozdział fragmentów DNA według długości w żelu agarozowym — rysunek autorski IndexLab.',
  'DNA ma ładunek ujemny (reszty fosforanowe), więc wędruje do anody (+). Krótsze fragmenty przemieszczają się szybciej i dalej. Porównanie prążków wykorzystuje się m.in. w ustalaniu ojcostwa i kryminalistyce.',
  tlo() + k('nie', '<rect class="w" style="opacity:.8" x="70" y="40" width="260" height="210" rx="6"/>')
  + z(4, 'neu', '<rect class="w" x="70" y="18" width="260" height="14" rx="3"/>', tekst(350, 30, '−', 'tx-b'))
  + k('cze', '<rect class="w" x="70" y="258" width="260" height="14" rx="3"/>') + tekst(350, 270, '+', 'tx-b')
  + z(0, 'neu', *(f'<rect class="w" style="fill:var(--surface)" x="{92 + 62 * i}" y="50" width="34" height="10" rx="2"/>' for i in range(4)))
  + z(1, 'fio', *(f'<rect class="p" style="stroke:none" x="94" y="{y}" width="30" height="6" rx="2"/>' for y in _pasma[0]))
  + z(2, 'neu', '<rect class="p" style="stroke:none" x="156" y="100" width="30" height="7" rx="2"/>', '<rect class="p" style="stroke:none" x="218" y="96" width="30" height="7" rx="2"/>')
  + z(3, 'neu', '<rect class="p" style="stroke:none" x="156" y="212" width="30" height="7" rx="2"/>', '<rect class="p" style="stroke:none" x="280" y="206" width="30" height="7" rx="2"/>')
  + k('neu', '<rect class="p" style="stroke:none" x="218" y="160" width="30" height="7" rx="2"/>', '<rect class="p" style="stroke:none" x="280" y="128" width="30" height="7" rx="2"/>')
  + k('neu', ar([(370, 80), (370, 220)], 'neu', 2.6)),
  (109, 55, 'Studzienka', 'Tu nanosi się próbki DNA'),
  (109, 196, 'Marker wielkości', 'Mieszanina fragmentów o znanej długości — „linijka” do porównań'),
  (171, 103, 'Długie fragmenty', 'Wędrują najwolniej — zostają blisko studzienek'),
  (171, 215, 'Krótkie fragmenty', 'Przesuwają się najszybciej i najdalej'),
  (200, 25, 'Katoda (−)', 'DNA (ujemny) odpycha się od niej i wędruje w stronę anody (+)'))

# ---------------- GMO / KLONOWANIE ----------------
def owca(x, y, s=1.0, kol='neu'):
    return k(kol, f'<ellipse class="w" cx="{x}" cy="{y}" rx="{30 * s}" ry="{18 * s}"/>', f'<ellipse class="w" style="fill:var(--surface)" cx="{x + 32 * s}" cy="{y - 10 * s}" rx="{10 * s}" ry="{8 * s}"/>',
             ''.join(f'<path class="l" style="stroke-width:3" d="M{x + dx * s} {y + 16 * s} L{x + dx * s} {y + 30 * s}"/>' for dx in (-18, -8, 10, 20)))


R('b-gmo', 'Klonowanie reprodukcyjne ssaka (metoda transferu jądra)',
  'Schemat sklonowania owcy Dolly (1996) — rysunek autorski IndexLab.',
  'Klon jest genetycznie identyczny z dawcą jądra (nie z dawczynią komórki jajowej ani matką zastępczą) — z wyjątkiem DNA mitochondrialnego, które pochodzi z komórki jajowej.',
  tlo() + owca(60, 50, .8) + owca(60, 210, .8, 'pom')
  + z(0, 'neu', kom(140, 50, 22, 'neu', 'cze'))
  + z(1, 'pom', kom(140, 210, 26, 'pom'), '<path class="l" style="stroke-width:1.6;stroke-dasharray:3 3;fill:none" d="M170 170 L150 196"/>')
  + k('neu', ar([(166, 60), (224, 118)], 'neu', 2), ar([(170, 200), (224, 150)], 'neu', 2))
  + z(2, 'zol', kom(250, 134, 26, 'pom', 'cze'), '<path class="w" style="fill:var(--sch-zol)" d="M286 96 L276 118 L284 118 L274 140 L294 112 L286 112 L294 96Z"/>')
  + k('neu', ar([(278, 150), (316, 186)], 'neu', 2))
  + z(3, 'zie', *(f'<circle class="w" cx="{334 + dx}" cy="{204 + dy}" r="9"/>' for dx, dy in ((-8, -8), (8, -8), (-8, 8), (8, 8))))
  + k('neu', ar([(334, 228), (334, 244)], 'neu', 2))
  + z(4, 'fio', owca(300, 262, .7, 'fio')) + tekst(60, 100, 'dawca', 'tx-m') + tekst(60, 270, 'dawczyni', 'tx-m'),
  (140, 50, 'Komórka somatyczna dawcy', 'Np. komórka gruczołu mlekowego — źródło jądra (2n)'),
  (140, 210, 'Oocyt bez jądra', 'Z komórki jajowej usuwa się jej własne jądro'),
  (250, 134, 'Fuzja komórek', 'Impuls elektryczny łączy jądro dawcy z oocytem i pobudza podziały'),
  (334, 204, 'Zarodek', 'Rozwija się in vitro do wczesnego stadium'),
  (300, 258, 'Matka zastępcza', 'Donasza ciążę — nie przekazuje klonowi swoich genów'))

# ---------------- TERAPIA GENOWA ----------------
def czlowiek(x, y, s=1.0, kol='neu'):
    return k(kol, f'<circle class="w" cx="{x}" cy="{y - 40 * s}" r="{12 * s}"/>', f'<path class="w" d="M{x - 18 * s} {y + 30 * s} L{x - 18 * s} {y - 18 * s} Q{x} {y - 28 * s} {x + 18 * s} {y - 18 * s} L{x + 18 * s} {y + 30 * s}Z"/>')


def wirus(x, y, r=22):
    return (f'<polygon class="w" points="{" ".join(f"{pt(x, y, r, a)[0]},{pt(x, y, r, a)[1]}" for a in range(30, 390, 60))}"/>')


R('b-biotech-medycyna', 'Terapia genowa ex vivo',
  'Wprowadzenie prawidłowego genu do komórek pacjenta poza organizmem — rysunek autorski IndexLab.',
  'W terapii ex vivo komórki (np. macierzyste szpiku) modyfikuje się w hodowli i podaje z powrotem; w terapii in vivo wektor podaje się bezpośrednio pacjentowi. Najczęstsze wektory to zmodyfikowane wirusy pozbawione zdolności namnażania.',
  tlo() + czlowiek(50, 150, 1.2)
  + k('neu', ar([(80, 110), (130, 80)], 'neu', 2))
  + z(2, 'pom', k('neu', '<ellipse class="w" style="fill:var(--surface)" cx="170" cy="70" rx="44" ry="20"/>'), *(kom(150 + 20 * i, 68, 8, 'pom', 'pom') for i in range(3)))
  + z(0, 'fio', wirus(330, 60, 26))
  + z(1, 'cze', '<path class="l" style="stroke-width:3;fill:none" d="M316 60 q7 -10 14 0 q7 10 14 0"/>')
  + k('neu', ar([(300, 70), (222, 70)], 'neu', 2), ar([(170, 98), (170, 168)], 'neu', 2))
  + z(3, 'cze', k('neu', '<ellipse class="w" style="fill:var(--surface)" cx="170" cy="200" rx="54" ry="24"/>'), *(kom(140 + 20 * i, 198, 8, 'pom', 'cze') for i in range(4)))
  + z(4, 'zie', ar([(114, 206), (76, 188)], 'zie', 3.2)),
  (330, 60, 'Wektor wirusowy', 'Wirus pozbawiony zdolności namnażania przenosi gen do komórek'),
  (330, 82, 'Prawidłowy gen', 'Kopia genu, której pacjentowi brakuje lub jest uszkodzona'),
  (170, 70, 'Komórki pobrane od pacjenta', 'Np. komórki macierzyste szpiku kostnego'),
  (170, 200, 'Komórki zmodyfikowane', 'Namnożone w hodowli, wytwarzają prawidłowe białko'),
  (95, 197, 'Podanie pacjentowi', 'Komórki wracają do organizmu, z którego pochodzą'))

# ---------------- GENETYKA POPULACJI ----------------
X = lambda p: 50 + 320 * p
Y = lambda f: 262 - 220 * f
_kr = lambda f: 'M' + ' L'.join(f'{X(i / 40):.1f} {Y(f(i / 40)):.1f}' for i in range(41))
R('b-populacje-genetyka', 'Częstości genotypów w równowadze Hardy’ego–Weinberga',
  'Zależność częstości genotypów od częstości allelu dominującego p (q = 1 − p) — wykres autorski IndexLab.',
  'W równowadze p² + 2pq + q² = 1. Heterozygot jest najwięcej (50%) przy p = q = 0,5. Przy rzadkim allelu recesywnym prawie wszystkie jego kopie są ukryte u heterozygot.',
  osie('częstość allelu A (p)', 'częstość genotypu')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M210 262 L210 152 M50 152 L384 152"/>')
  + tekst(50, 280, '0', 'tx-m') + tekst(210, 280, '0,5', 'tx-m') + tekst(370, 280, '1', 'tx-m') + tekst(44, 156, '0,5', 'tx-m', 'end') + tekst(44, 46, '1', 'tx-m', 'end')
  + z(0, 'zie', f'<path class="l" style="stroke-width:3;fill:none" d="{_kr(lambda p: p * p)}"/>')
  + z(1, 'pom', f'<path class="l" style="stroke-width:3;fill:none" d="{_kr(lambda p: 2 * p * (1 - p))}"/>')
  + z(2, 'nie', f'<path class="l" style="stroke-width:3;fill:none" d="{_kr(lambda p: (1 - p) ** 2)}"/>')
  + z(3, 'neu', '<circle class="p" cx="210" cy="152" r="6"/>'),
  (X(.85), Y(.85 ** 2), 'Homozygoty dominujące AA (p²)', 'Rosną wraz z częstością allelu A'),
  (X(.3), Y(.42), 'Heterozygoty Aa (2pq)', 'Maksymalnie 50% przy p = 0,5'),
  (X(.15), Y(.85 ** 2), 'Homozygoty recesywne aa (q²)', 'Maleją, gdy allel A staje się częstszy'),
  (210, 152, 'p = q = 0,5', 'Tu heterozygoty stanowią połowę populacji'))

# ---------------- SPECJACJA ----------------
_kropki = lambda cx, cy, kol, n=7, seed=0: k(kol, ''.join(f'<circle class="p" style="stroke:none" cx="{cx + 26 * math.cos(i * 2.4 + seed):.1f}" cy="{cy + 18 * math.sin(i * 1.7 + seed):.1f}" r="5"/>' for i in range(n)))
R('b-specjacja', 'Specjacja allopatryczna',
  'Powstawanie nowych gatunków po rozdzieleniu populacji barierą geograficzną — rysunek autorski IndexLab.',
  'O odrębności gatunków decyduje izolacja rozrodcza: nawet gdy bariera zniknie, osobniki nie krzyżują się lub nie dają płodnego potomstwa. Przykład: zięby Darwina na Galapagos.',
  tlo() + k('neu', '<path class="l" style="stroke-width:1;opacity:.4" d="M133 20 L133 280 M266 20 L266 280"/>')
  + tekst(66, 30, '1', 'tx-b') + tekst(200, 30, '2', 'tx-b') + tekst(333, 30, '3', 'tx-b')
  + z(0, 'neu', k('neu', '<ellipse class="l" style="fill:none;stroke-width:1.4;stroke-dasharray:4 4" cx="66" cy="150" rx="52" ry="70"/>'), _kropki(56, 130, 'zie', 5), _kropki(76, 170, 'zie', 5, 1))
  + z(1, 'nie', '<path class="w" d="M192 40 C210 90 186 140 204 190 C212 220 196 250 200 280 L214 280 C210 250 226 220 218 190 C200 140 224 90 206 40Z"/>')
  + z(2, 'pom', _kropki(162, 130, 'zie', 4), _kropki(166, 180, 'pom', 3, 2))
  + k('nie', _kropki(240, 150, 'nie', 6, 3))
  + z(3, 'cze', _kropki(300, 120, 'pom', 6), _kropki(360, 190, 'nie', 6, 2), '<path class="l" style="stroke-width:3" d="M322 146 L340 164 M340 146 L322 164"/>'),
  (66, 150, 'Populacja wyjściowa', 'Jedna pula genowa, swobodne krzyżowanie'),
  (208, 110, 'Bariera geograficzna', 'Np. rzeka, łańcuch górski, morze'),
  (164, 156, 'Odrębna ewolucja', 'Mutacje, dryf i dobór działają w każdej grupie osobno'),
  (331, 155, 'Izolacja rozrodcza', 'Grupy nie krzyżują się nawet po zetknięciu — powstały dwa gatunki'))

# ---------------- NISZA / TOLERANCJA ----------------
_dz = lambda x: 262 - 200 * math.exp(-((x - 210) / 62) ** 2)
_pdz = lambda x0, x1: 'M' + ' L'.join(f'{x:.1f} {_dz(x):.1f}' for x in range(x0, x1 + 1, 4))
R('b-nisza', 'Krzywa tolerancji ekologicznej',
  'Reakcja organizmu na natężenie czynnika środowiska (prawo tolerancji Shelforda) — wykres autorski IndexLab.',
  'Eurybionty mają szeroki zakres tolerancji, stenobionty — wąski; stenobionty bywają dobrymi bioindykatorami (np. porosty — zanieczyszczenie SO₂). Czynnik w minimum ogranicza rozwój (prawo Liebiga).',
  osie('natężenie czynnika', 'aktywność / liczebność')
  + z(0, 'zie', '<rect class="w" style="stroke:none;opacity:.7" x="176" y="30" width="68" height="232"/>')
  + z(1, 'cze', '<rect class="w" style="stroke:none;opacity:.7" x="70" y="30" width="56" height="232"/>')
  + k('cze', '<rect class="w" style="stroke:none;opacity:.7" x="294" y="30" width="56" height="232"/>')
  + k('neu', f'<path class="l" style="stroke-width:3;fill:none" d="{_pdz(70, 350)}"/>')
  + z(3, 'neu', '<circle class="p" cx="70" cy="262" r="6"/>') + z(4, 'neu', '<circle class="p" cx="350" cy="262" r="6"/>')
  + z(2, 'fio', ar([(210, 248), (78, 248)], 'fio', 2), ar([(210, 248), (342, 248)], 'fio', 2)),
  (210, 80, 'Optimum', 'Najkorzystniejsze natężenie czynnika'),
  (98, 220, 'Pesimum', 'Strefa skrajnych warunków — organizm przeżywa, ale słabo się rozwija'),
  (210, 248, 'Zakres tolerancji', 'Przedział między minimum a maksimum'),
  (70, 262, 'Minimum ekologiczne', 'Najmniejsze natężenie, przy którym organizm przeżyje'),
  (350, 262, 'Maksimum ekologiczne', 'Największe natężenie, przy którym organizm przeżyje'))

# ---------------- OCHRONA ----------------
R('b-ochrona', 'Fragmentacja siedlisk i korytarz ekologiczny',
  'Widok z góry na krajobraz z płatami lasu i drogą — rysunek autorski IndexLab.',
  'Fragmentacja izoluje populacje — maleje ich liczebność i różnorodność genetyczna, rośnie ryzyko wymarcia. Korytarze ekologiczne i przejścia nad drogami umożliwiają migracje i przepływ genów.',
  k('zol', '<rect class="w" style="stroke:none;opacity:.6" x="0" y="0" width="400" height="300"/>')
  + z(1, 'zie', '<path class="w" style="stroke:none;opacity:.8" d="M120 130 C170 140 230 150 280 140 L282 170 C230 182 170 172 118 162Z"/>')
  + z(0, 'zie', '<path class="w" d="M20 80 C40 40 120 40 140 90 C160 140 130 220 80 230 C30 236 10 150 20 80Z"/>')
  + z(4, 'pom', '<path class="l" style="stroke-width:2.4;stroke-dasharray:5 4;fill:none" d="M36 86 C52 58 114 58 126 96 C142 140 118 202 80 212 C44 216 28 150 36 86Z"/>')
  + k('zie', '<path class="w" d="M270 100 C300 60 380 70 386 130 C392 200 330 240 290 210 C260 186 250 130 270 100Z"/>')
  + z(2, 'neu', '<path class="l" style="stroke-width:12" d="M200 0 L200 300"/>', '<path class="l" style="stroke:var(--surface);stroke-width:1.6;stroke-dasharray:10 8" d="M200 0 L200 300"/>')
  + z(3, 'zie', '<rect class="w" x="186" y="136" width="28" height="40" rx="3"/>'),
  (80, 150, 'Płat siedliska', 'Fragment lasu otoczony polami — „wyspa” dla gatunków leśnych'),
  (240, 160, 'Korytarz ekologiczny', 'Pas roślinności łączący płaty — droga migracji'),
  (200, 60, 'Bariera — droga', 'Dzieli siedliska, powoduje śmiertelność zwierząt'),
  (200, 156, 'Przejście dla zwierząt', 'Zielony most nad drogą'),
  (40, 190, 'Strefa brzegowa', 'Na skraju płatu inne warunki — mniejsza powierzchnia wnętrza siedliska'))

# ---------------- HOMEOSTAZA ----------------
R('b-tkanki-zwierzece', 'Ujemne sprzężenie zwrotne — termoregulacja',
  'Pętla regulacji temperatury ciała człowieka (przypadek przegrzania) — rysunek autorski IndexLab.',
  'Ujemne sprzężenie zwrotne przeciwdziała zmianie i przywraca stan wyjściowy — tak działa większość mechanizmów homeostazy (temperatura, glukoza, pH krwi). Dodatnie sprzężenie nasila zmianę (np. akcja porodowa).',
  tlo()
  + z(0, 'cze', '<rect class="w" x="40" y="40" width="14" height="80" rx="7"/>', '<circle class="w" cx="47" cy="128" r="13"/>', '<path class="l" style="stroke-width:5" d="M47 120 L47 60"/>', ar([(70, 90), (70, 50)], 'cze', 2.4))
  + z(1, 'nie', '<circle class="w" cx="200" cy="64" r="26"/>', '<circle class="p" cx="200" cy="64" r="8"/>')
  + z(2, 'fio', '<path class="w" d="M320 64 C320 40 370 34 378 56 C394 60 392 86 374 90 C366 108 326 104 324 90 C306 86 306 66 320 64Z"/>', '<path class="l" style="stroke-width:1.6;fill:none" d="M334 60 q8 -6 14 2 q8 -8 16 0 M336 80 q10 6 20 -2"/>')
  + z(3, 'pom', '<path class="w" d="M330 220 L350 180 L370 220 Z"/>', '<path class="l" style="stroke-width:2.4;fill:none" d="M350 228 C346 250 360 256 352 276"/>', *(f'<circle class="p" cx="{x}" cy="{y}" r="3"/>' for x, y in ((340, 240), (364, 250), (334, 262))))
  + k('neu', ar([(88, 84), (170, 70)], 'neu', 2.4), ar([(228, 64), (300, 64)], 'neu', 2.4), ar([(350, 110), (350, 172)], 'neu', 2.4))
  + z(4, 'zie', '<path class="l" style="stroke-width:2.6;stroke-dasharray:7 5;fill:none" d="M322 230 C220 270 120 250 60 150"/>', '<polygon class="p" points="60,150 58,166 70,160"/>', '<circle class="w" style="fill:var(--surface)" cx="190" cy="252" r="12"/>')
  + tekst(190, 257, '−', 'tx-b'),
  (47, 128, 'Bodziec', 'Odchylenie od normy — wzrost temperatury ciała'),
  (200, 64, 'Receptor', 'Termoreceptory w skórze i podwzgórzu'),
  (350, 64, 'Ośrodek regulacyjny', 'Podwzgórze porównuje wartość z normą (ok. 37°C)'),
  (350, 210, 'Efektor', 'Gruczoły potowe i naczynia skóry — pocenie, rozszerzenie naczyń'),
  (190, 252, 'Ujemne sprzężenie zwrotne', 'Skutek (spadek temperatury) wygasza bodziec'))

# ---------------- HORMONY ----------------
R('b-hormony', 'Gruczoły dokrewne człowieka',
  'Rozmieszczenie głównych gruczołów dokrewnych — rysunek autorski IndexLab.',
  'Przysadka steruje innymi gruczołami (TSH, ACTH, FSH, LH), a sama jest kontrolowana przez podwzgórze. Trzustka jest gruczołem mieszanym: część dokrewna to wyspy Langerhansa (insulina, glukagon).',
  k('neu', '<circle class="w" style="fill:var(--sch-cyto)" cx="200" cy="52" r="34"/>',
    '<path class="w" style="fill:var(--sch-cyto)" d="M186 84 L214 84 L216 100 C260 104 280 120 280 150 L270 280 L130 280 L120 150 C120 120 140 104 184 100Z"/>')
  + z(5, 'fio', '<circle class="w" cx="204" cy="46" r="5"/>')
  + z(0, 'cze', '<ellipse class="w" cx="194" cy="66" rx="7" ry="5"/>')
  + z(1, 'nie', '<path class="w" d="M200 104 C190 96 180 100 182 112 C186 120 196 118 200 112 C204 118 214 120 218 112 C220 100 210 96 200 104Z"/>')
  + k('pom', '<ellipse class="w" style="opacity:.5" cx="176" cy="216" rx="10" ry="16"/><ellipse class="w" style="opacity:.5" cx="224" cy="216" rx="10" ry="16"/>')
  + z(2, 'pom', '<path class="w" d="M166 202 C170 192 182 192 184 202Z M216 202 C218 192 230 192 234 202Z"/>')
  + z(3, 'zol', '<path class="w" d="M164 160 C190 148 220 154 236 148 C240 156 230 164 210 164 C194 166 180 170 164 160Z"/>')
  + z(4, 'zie', '<circle class="w" cx="172" cy="252" r="8"/>', '<circle class="w" cx="228" cy="252" r="8"/>'),
  (194, 66, 'Przysadka mózgowa', 'Hormony tropowe, GH, prolaktyna; tylny płat uwalnia ADH i oksytocynę'),
  (200, 108, 'Tarczyca', 'Tyroksyna i trójjodotyronina (metabolizm), kalcytonina'),
  (175, 198, 'Nadnercza', 'Kora: kortyzol, aldosteron; rdzeń: adrenalina'),
  (204, 157, 'Trzustka (wyspy Langerhansa)', 'Insulina obniża, glukagon podnosi poziom glukozy'),
  (172, 252, 'Gonady (jajniki)', 'Estrogeny i progesteron; u mężczyzn jądra — testosteron'),
  (204, 46, 'Szyszynka', 'Melatonina — rytm dobowy'))

# ---------------- BUDOWA GENU ----------------
_ekson = lambda x0, x1: f'<rect class="w" x="{x0}" y="136" width="{x1 - x0}" height="28" rx="3"/>'
R('b-gen', 'Budowa genu eukariotycznego',
  'Schemat genu kodującego białko u eukariontów — rysunek autorski IndexLab.',
  'U eukariontów geny są nieciągłe — sekwencje kodujące (eksony) przedzielają introny, wycinane z pre-mRNA. Geny prokariontów zwykle nie mają intronów.',
  tlo() + k('neu', '<path class="l" style="stroke-width:3" d="M10 150 L390 150"/>') + tekst(14, 130, '5′', 'tx-m', 'start') + tekst(386, 130, '3′', 'tx-m', 'end')
  + z(0, 'zie', _ekson(30, 86))
  + z(4, 'zie', '<path class="l" style="stroke-width:2.6;fill:none" d="M92 136 L92 106 L120 106"/>', '<polygon class="p" points="128,106 118,100 118,112"/>')
  + z(1, 'nie', _ekson(92, 142), _ekson(196, 244), _ekson(290, 336))
  + z(2, 'neu', '<path class="l" style="stroke-width:2.6;fill:none" d="M142 150 L169 176 L196 150 M244 150 L267 176 L290 150"/>')
  + z(3, 'cze', _ekson(344, 376))
  + tekst(220, 220, 'eksony — kodują, introny — są wycinane', 'tx-m'),
  (58, 150, 'Promotor', 'Miejsce przyłączenia polimerazy RNA — nie ulega transkrypcji'),
  (117, 150, 'Ekson', 'Sekwencja, która pozostaje w dojrzałym mRNA'),
  (169, 176, 'Intron', 'Sekwencja niekodująca, usuwana podczas splicingu'),
  (360, 150, 'Terminator', 'Sygnał końca transkrypcji'),
  (110, 106, 'Miejsce startu transkrypcji', 'Od niego polimeraza zaczyna syntezę RNA'))

# ---------------- OBRÓBKA RNA ----------------
_ek = lambda x0, x1, y, kol='nie': k(kol, f'<rect class="w" x="{x0}" y="{y}" width="{x1 - x0}" height="22" rx="3"/>')
R('b-transkrypcja', 'Obróbka pre-mRNA u eukariontów',
  'Dojrzewanie transkryptu w jądrze komórkowym — rysunek autorski IndexLab.',
  'Czapeczka i ogon poli(A) chronią mRNA przed degradacją i ułatwiają transport oraz translację. Alternatywny splicing pozwala z jednego genu uzyskać kilka różnych białek.',
  tlo() + tekst(10, 36, 'pre-mRNA', 'tx-m', 'start') + tekst(10, 196, 'dojrzałe mRNA', 'tx-m', 'start')
  + k('neu', '<path class="l" style="stroke-width:2" d="M40 60 L380 60"/>') + _ek(50, 110, 50) + _ek(170, 230, 50) + _ek(290, 350, 50)
  + z(2, 'neu', '<path class="l" style="stroke-width:3;fill:none" d="M110 72 C120 120 160 120 170 72"/>', '<circle class="l" style="fill:none;stroke-width:3" cx="140" cy="116" r="10"/>')
  + k('neu', '<path class="l" style="stroke-width:3;fill:none" d="M230 72 C240 110 280 110 290 72"/>')
  + z(4, 'pom', '<circle class="w" style="opacity:.85" cx="260" cy="110" r="18"/>')
  + k('neu', ar([(200, 130), (200, 176)], 'neu', 2.4))
  + z(3, 'nie', _ek(70, 130, 210).replace('<g class="k-nie">', '').replace('</g>', ''), _ek(130, 190, 210).replace('<g class="k-nie">', '').replace('</g>', ''), _ek(190, 250, 210).replace('<g class="k-nie">', '').replace('</g>', ''))
  + z(0, 'zol', '<circle class="w" cx="54" cy="221" r="14"/>')
  + z(1, 'fio', '<path class="w" d="M250 214 L370 214 Q380 221 370 228 L250 228Z"/>', tekst(310, 254, 'AAAA…', 'tx-m')),
  (54, 221, 'Czapeczka na końcu 5′', 'Zmodyfikowany nukleotyd guaninowy — sygnał dla rybosomu'),
  (316, 221, 'Ogon poli(A) na końcu 3′', 'Kilkaset nukleotydów adeninowych'),
  (140, 116, 'Intron', 'Wycinany w postaci „lassa”'),
  (160, 221, 'Połączone eksony', 'Sekwencja kodująca bez przerw'),
  (260, 110, 'Spliceosom', 'Kompleks snRNA i białek przeprowadzający splicing'))


# ---------------- OPERON LAC ----------------
_blok = lambda x0, x1, kol, t='': k(kol, f'<rect class="w" x="{x0}" y="160" width="{x1 - x0}" height="26" rx="3"/>') + (tekst((x0 + x1) / 2, 178, t, 'tx-b') if t else '')
R('b-regulacja', 'Operon laktozowy (lac) — regulacja negatywna',
  'Operon lac bakterii E. coli w obecności i pod nieobecność laktozy — rysunek autorski IndexLab.',
  'Bez laktozy represor blokuje operator i polimeraza RNA nie przepisuje genów. Allolaktoza (induktor) wiąże represor, zmienia jego kształt i odłącza go od DNA — geny lacZ, lacY, lacA ulegają transkrypcji.',
  tlo() + k('neu', '<path class="l" style="stroke-width:3" d="M8 173 L392 173"/>')
  + z(0, 'fio', _blok(16, 70, 'fio'))
  + z(3, 'zie', _blok(106, 150, 'zie'))
  + z(2, 'cze', _blok(150, 180, 'cze'))
  + z(4, 'nie', _blok(186, 250, 'nie', 'Z').replace('<g class="k-nie">', '').replace('</g>', ''), _blok(254, 310, 'nie', 'Y').replace('<g class="k-nie">', '').replace('</g>', ''), _blok(314, 370, 'nie', 'A').replace('<g class="k-nie">', '').replace('</g>', ''))
  + k('neu', ar([(43, 156), (43, 126), (132, 140)], 'fio', 2))
  + z(1, 'fio', '<path class="w" d="M138 150 C130 130 150 116 166 122 C186 112 200 134 190 152 C180 160 150 160 138 150Z"/>')
  + k('neu', '<ellipse class="w" style="opacity:.6" cx="122" cy="132" rx="20" ry="14"/>') + tekst(122, 112, 'polimeraza', 'tx-m')
  + z(5, 'zol', *(f'<polygon class="w" points="{" ".join(f"{pt(x, y, 9, a)[0]},{pt(x, y, 9, a)[1]}" for a in range(0, 360, 60))}"/>' for x, y in ((140, 76), (166, 64), (190, 84))))
  + tekst(260, 230, 'geny struktury', 'tx-m') + tekst(166, 44, 'laktoza', 'tx-m'),
  (43, 173, 'Gen regulatorowy', 'Koduje białko represora — ulega ekspresji stale'),
  (164, 138, 'Represor', 'Białko wiążące operator — blokuje transkrypcję'),
  (165, 186, 'Operator', 'Odcinek DNA, do którego przyłącza się represor'),
  (128, 186, 'Promotor', 'Miejsce przyłączenia polimerazy RNA'),
  (278, 173, 'Geny struktury', 'lacZ, lacY, lacA — enzymy rozkładu i transportu laktozy'),
  (166, 74, 'Laktoza (induktor)', 'Allolaktoza odłącza represor od operatora'))


# ---------------- KRZYŻÓWKI ----------------
def punnett(gora, lewo, kom, kol, x0=130, y0=70, c=90):
    o = ''
    for j, g in enumerate(gora):
        o += k('neu', f'<circle class="w" style="fill:var(--surface)" cx="{x0 + c * j + c / 2}" cy="{y0 - 26}" r="18"/>') + tekst(x0 + c * j + c / 2, y0 - 21, g, 'tx-b')
    for i, g in enumerate(lewo):
        o += k('neu', f'<circle class="w" style="fill:var(--surface)" cx="{x0 - 26}" cy="{y0 + c * i + c / 2}" r="18"/>') + tekst(x0 - 26, y0 + c * i + c / 2 + 5, g, 'tx-b')
    for i in range(len(lewo)):
        for j in range(len(gora)):
            o += k(kol[i][j], f'<rect class="w" x="{x0 + c * j + 3}" y="{y0 + c * i + 3}" width="{c - 6}" height="{c - 6}" rx="8"/>') + tekst(x0 + c * j + c / 2, y0 + c * i + c / 2 + 6, kom[i][j], 'tx-b')
    return o


def pk(i, j, x0=130, y0=70, c=90):
    return (x0 + c * j + c / 2, y0 + c * i + c / 2 - 18)


def grupa(i, kol, *cells, x0=130, y0=70, c=90):
    return z(i, kol, *(f'<rect class="l" style="fill:none;stroke-width:3.4" x="{x0 + c * b + 3}" y="{y0 + c * a + 3}" width="{c - 6}" height="{c - 6}" rx="8"/>' for a, b in cells))


R('b-krzyzowki', 'Szachownica Punnetta: krzyżówka Aa × Aa',
  'Krzyżówka jednogenowa dwóch heterozygot przy dominacji zupełnej — rysunek autorski IndexLab.',
  'Stosunek genotypów 1 AA : 2 Aa : 1 aa, fenotypów 3 : 1. Genotyp osobnika o cesze dominującej (AA czy Aa) sprawdza się krzyżówką testową z homozygotą recesywną aa.',
  punnett(['A', 'a'], ['A', 'a'], [['AA', 'Aa'], ['Aa', 'aa']], [['zie', 'zie'], ['zie', 'nie']])
  + z(0, 'pom', '<rect class="l" style="fill:none;stroke-width:2.4;stroke-dasharray:5 4" x="150" y="18" width="160" height="40" rx="20"/>')
  + z(1, 'pom', '<rect class="l" style="fill:none;stroke-width:2.4;stroke-dasharray:5 4" x="84" y="90" width="40" height="160" rx="20"/>')
  + grupa(2, 'zie', (0, 0)) + grupa(3, 'zie', (0, 1), (1, 0)) + grupa(4, 'nie', (1, 1))
  + tekst(360, 130, '3 : 1', 'tx-b') + tekst(360, 150, 'fenotypy', 'tx-m'),
  (230, 26, 'Gamety rodzica 1', 'Heterozygota Aa wytwarza gamety A i a po 50%'),
  (104, 200, 'Gamety rodzica 2', 'Również A i a'),
  (*pk(0, 0), 'Homozygota dominująca AA', '25% potomstwa, fenotyp dominujący'),
  (*pk(0, 1), 'Heterozygota Aa', '50% potomstwa, fenotyp dominujący'),
  (*pk(1, 1), 'Homozygota recesywna aa', '25% potomstwa, fenotyp recesywny'))

R('b-wspoldzialanie', 'Dziedziczenie grup krwi AB0: Iᴬi × Iᴮi',
  'Krzyżówka rodziców z grupą A i B (heterozygot) — rysunek autorski IndexLab.',
  'Allele Iᴬ i Iᴮ są kodominujące, oba dominują nad i. Rodzice z grupami A i B mogą mieć dziecko z każdą z czterech grup — po 25%.',
  punnett(['Iᴮ', 'i'], ['Iᴬ', 'i'], [['IᴬIᴮ', 'Iᴬi'], ['Iᴮi', 'ii']], [['fio', 'cze'], ['nie', 'neu']])
  + grupa(0, 'fio', (0, 0)) + grupa(1, 'cze', (0, 1)) + grupa(2, 'nie', (1, 0)) + grupa(3, 'neu', (1, 1))
  + tekst(360, 110, '♀ grupa A', 'tx-m') + tekst(360, 130, '♂ grupa B', 'tx-m'),
  (*pk(0, 0), 'Grupa AB (kodominacja)', 'Oba allele ujawniają się — antygeny A i B'),
  (*pk(0, 1), 'Grupa A', 'Iᴬ dominuje nad i'),
  (*pk(1, 0), 'Grupa B', 'Iᴮ dominuje nad i'),
  (*pk(1, 1), 'Grupa 0', 'Homozygota recesywna ii — brak antygenów A i B'))


# ---------------- CROSSING-OVER ----------------
def chrom(x, y0, y1, kol, w=12):
    return k(kol, f'<rect class="w" x="{x - w / 2}" y="{y0}" width="{w}" height="{y1 - y0}" rx="{w / 2}"/>')


R('b-sprzezenia', 'Crossing-over i rekombinacja genów sprzężonych',
  'Wymiana odcinków chromatyd między chromosomami homologicznymi w profazie I mejozy — rysunek autorski IndexLab.',
  'Im dalej leżą od siebie geny sprzężone, tym częściej rozdziela je crossing-over. Częstość rekombinacji 1% = 1 cM (centymorgan) — na tej podstawie tworzy się mapy genowe.',
  tlo() + tekst(100, 30, 'profaza I', 'tx-m') + tekst(290, 30, 'po crossing-over', 'tx-m')
  + z(0, 'nie', chrom(60, 50, 260, 'nie'), chrom(76, 50, 260, 'nie'), chrom(124, 50, 260, 'cze'), chrom(140, 50, 260, 'cze'))
  + z(1, 'neu', '<path class="l" style="stroke-width:3;fill:none" d="M76 140 C96 150 104 150 124 160 M76 160 C96 150 104 150 124 140"/>', '<circle class="l" style="fill:none;stroke-width:1.6;stroke-dasharray:3 3" cx="100" cy="150" r="22"/>')
  + k('neu', tekst(46, 90, 'A', 'tx-b', 'end') + tekst(46, 220, 'B', 'tx-b', 'end') + tekst(156, 90, 'a', 'tx-b', 'start') + tekst(156, 220, 'b', 'tx-b', 'start'))
  + z(4, 'fio', ar([(30, 155), (30, 96)], 'fio', 2), ar([(30, 155), (30, 214)], 'fio', 2))
  + z(3, 'neu', chrom(230, 50, 260, 'nie'), chrom(350, 50, 260, 'cze'))
  + z(2, 'neu', chrom(270, 50, 150, 'nie'), chrom(270, 150, 260, 'cze'), chrom(310, 50, 150, 'cze'), chrom(310, 150, 260, 'nie'))
  + ''.join(tekst(x, 284, t, 'tx-b') for x, t in ((230, 'AB'), (270, 'Ab'), (310, 'aB'), (350, 'ab'))),
  (100, 110, 'Chromosomy homologiczne', 'Biwalent — dwa chromosomy po dwie chromatydy'),
  (100, 150, 'Chiazma', 'Miejsce skrzyżowania i wymiany odcinków chromatyd'),
  (290, 150, 'Chromatydy zrekombinowane', 'Nowe układy alleli: Ab i aB'),
  (230, 150, 'Chromatydy rodzicielskie', 'Układ alleli jak u rodziców: AB i ab'),
  (30, 155, 'Odległość między genami', 'Większa odległość — więcej rekombinantów'))

# ---------------- DZIEDZICZENIE SPRZĘŻONE Z PŁCIĄ ----------------
R('b-plec', 'Dziedziczenie daltonizmu: XᴰXᵈ × XᴰY',
  'Krzyżówka matki nosicielki i zdrowego ojca (allel recesywny d na chromosomie X) — rysunek autorski IndexLab.',
  'Synowie dziedziczą chromosom X tylko od matki, więc cechy recesywne sprzężone z X (daltonizm, hemofilia) ujawniają się głównie u mężczyzn. Chory ojciec przekazuje allel wszystkim córkom, nigdy synom.',
  punnett(['Xᴰ', 'Y'], ['Xᴰ', 'Xᵈ'], [['XᴰXᴰ', 'XᴰY'], ['XᴰXᵈ', 'XᵈY']], [['zie', 'zie'], ['pom', 'cze']])
  + z(0, 'pom', '<rect class="l" style="fill:none;stroke-width:2.4;stroke-dasharray:5 4" x="84" y="90" width="40" height="160" rx="20"/>')
  + grupa(1, 'cze', (1, 1)) + grupa(2, 'pom', (1, 0))
  + z(3, 'neu', '<circle class="l" style="fill:none;stroke-width:3.4" cx="265" cy="44" r="20"/>')
  + tekst(360, 110, '♀ nosicielka', 'tx-m') + tekst(360, 130, '♂ zdrowy', 'tx-m'),
  (104, 200, 'Gamety matki nosicielki', 'Połowa komórek jajowych niesie allel d'),
  (*pk(1, 1), 'Syn chory', 'XᵈY — 50% synów będzie daltonistami'),
  (*pk(1, 0), 'Córka nosicielka', 'XᴰXᵈ — zdrowa, ale przekazuje allel'),
  (265, 44, 'Chromosom Y', 'Od ojca — nie niesie genu na daltonizm'))

# ---------------- RODOWODY ----------------
def osoba(x, y, plec, stan='z', r=14):
    f = {'z': 'var(--surface)', 'c': 'var(--k)', 'n': 'var(--surface)'}[stan]
    o = (f'<rect class="w" style="fill:{f}" x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}"/>' if plec == 'm'
         else f'<circle class="w" style="fill:{f}" cx="{x}" cy="{y}" r="{r}"/>')
    if stan == 'n':
        o += f'<circle class="p" cx="{x}" cy="{y}" r="5"/>'
    return o


R('b-rodowody', 'Rodowód — cecha recesywna sprzężona z chromosomem X',
  'Trzy pokolenia rodziny z hemofilią (symbole standardowe) — rysunek autorski IndexLab.',
  'Wskazówki: chorują prawie wyłącznie mężczyźni, chory ojciec ma córki-nosicielki i zdrowych synów, cecha „przeskakuje” pokolenie przez kobiety. Cecha dominująca nie przeskakuje pokoleń.',
  tlo() + k('neu', '<path class="l" style="stroke-width:2;fill:none" d="M144 50 L256 50 M200 50 L200 84 M90 84 L310 84 M90 84 L90 116 M200 84 L200 116 M310 84 L310 116 M324 130 L356 130 M340 130 L340 180 M290 180 L370 180 M290 180 L290 202 M370 180 L370 202"/>')
  + tekst(20, 55, 'I', 'tx-b', 'start') + tekst(20, 135, 'II', 'tx-b', 'start') + tekst(20, 222, 'III', 'tx-b', 'start')
  + z(0, 'cze', osoba(130, 50, 'm', 'c')) + z(1, 'cze', osoba(270, 50, 'k'))
  + k('cze', osoba(90, 130, 'm'), osoba(200, 130, 'k', 'n'))
  + z(2, 'cze', osoba(310, 130, 'k', 'n')) + k('cze', osoba(370, 130, 'm'))
  + k('cze', osoba(290, 216, 'm', 'c'), osoba(370, 216, 'k'))
  + z(3, 'neu', '<path class="l" style="stroke-width:4" d="M144 50 L256 50"/>')
  + z(4, 'neu', '<path class="l" style="stroke-width:4" d="M90 84 L310 84"/>')
  + tekst(200, 276, '■ chory   ● nosicielka', 'tx-m'),
  (130, 50, 'Mężczyzna chory', 'Kwadrat wypełniony'),
  (270, 50, 'Kobieta zdrowa', 'Koło puste'),
  (310, 130, 'Nosicielka', 'Kropka — fenotypowo zdrowa heterozygota'),
  (200, 50, 'Linia małżeńska', 'Łączy rodziców'),
  (250, 84, 'Linia rodzeństwa', 'Dzieci jednej pary w pokoleniu II'))

# ---------------- ABERRACJE ----------------
_KOL = ['zie', 'nie', 'pom', 'fio', 'zol', 'cze']


def segm(x0, y, litery, kolory=None, w=28):
    o = ''
    for i, c in enumerate(litery):
        kol = (kolory or {}).get(i, _KOL['ABCDEF'.index(c)] if c in 'ABCDEF' else 'neu')
        o += k(kol, f'<rect class="w" x="{x0 + i * w}" y="{y - 12}" width="{w - 2}" height="24" rx="5"/>') + tekst(x0 + i * w + (w - 2) / 2, y + 5, c, 'tx-b')
    return o


R('b-mutacje', 'Aberracje chromosomowe strukturalne',
  'Zmiany układu odcinków chromosomu (litery — umowne odcinki) — rysunek autorski IndexLab.',
  'Translokacja zrównoważona nie zmienia ilości materiału genetycznego, ale może zaburzać podział mejotyczny. Przykład skutków delecji: zespół „kociego krzyku” (część ramienia chromosomu 5).',
  tlo() + tekst(16, 30, 'chromosom wyjściowy', 'tx-m', 'start') + segm(190, 26, 'ABCDEF')
  + tekst(16, 86, 'delecja', 'tx-b', 'start') + z(0, 'neu', segm(190, 82, 'ABDEF'))
  + tekst(16, 140, 'duplikacja', 'tx-b', 'start') + z(1, 'neu', segm(190, 136, 'ABCCDEF'))
  + tekst(16, 194, 'inwersja', 'tx-b', 'start') + z(2, 'neu', segm(190, 190, 'ADCBEF'))
  + tekst(16, 248, 'translokacja', 'tx-b', 'start') + z(3, 'neu', segm(190, 244, 'ABCMN', {3: 'neu', 4: 'neu'})),
  (232, 102, 'Delecja', 'Utrata odcinka chromosomu (tu C)'),
  (260, 156, 'Duplikacja', 'Podwojenie odcinka (tu C)'),
  (246, 210, 'Inwersja', 'Odwrócenie odcinka o 180° (BCD → DCB)'),
  (302, 264, 'Translokacja', 'Przeniesienie odcinka na chromosom niehomologiczny (MN)'))


# ---------------- KARIOTYP ----------------
def chr_(x, y, h, kol='neu'):
    c = y + h * .35
    return k(kol, f'<path class="w" d="M{x - 4} {y + 3} Q{x - 4} {y} {x} {y} Q{x + 4} {y} {x + 4} {y + 3} L{x + 4} {c - 2} L{x + 2} {c} L{x + 4} {c + 2} L{x + 4} {y + h - 3} Q{x + 4} {y + h} {x} {y + h} Q{x - 4} {y + h} {x - 4} {y + h - 3} L{x - 4} {c + 2} L{x - 2} {c} L{x - 4} {c - 2}Z"/>')


_kar = ''
for n in range(1, 23):
    r_, c_ = (n - 1) // 8, (n - 1) % 8
    x, y, h = 36 + c_ * 46, 30 + r_ * 86, 56 - n * 1.6
    if n == 21:
        continue
    _kar += chr_(x - 5, y, h) + chr_(x + 5, y, h) + tekst(x, y + 72, str(n), 'tx-m')
R('b-choroby-genetyczne', 'Kariotyp w zespole Downa (47,XY,+21)',
  'Uproszczony kariogram mężczyzny z trisomią chromosomu 21 — rysunek autorski IndexLab.',
  'Trisomia 21 to najczęstsza aberracja liczbowa; powstaje zwykle przez nondysjunkcję w mejozie u matki — ryzyko rośnie z jej wiekiem. Inne przykłady: zespół Turnera (45,X), Klinefeltera (47,XXY).',
  tlo() + z(2, 'neu', _kar[:_kar.index(tekst(36, 102, '1', 'tx-m')) + len(tekst(36, 102, '1', 'tx-m'))]) + _kar[_kar.index(tekst(36, 102, '1', 'tx-m')) + len(tekst(36, 102, '1', 'tx-m')):]
  + z(0, 'cze', chr_(214, 202, 22, 'cze'), chr_(224, 202, 22, 'cze'), chr_(234, 202, 22, 'cze')) + tekst(224, 274, '21', 'tx-b')
  + z(1, 'fio', chr_(320, 202, 46, 'fio'), chr_(334, 202, 18, 'fio')) + tekst(327, 274, 'X Y', 'tx-b')
  + z(3, 'zol', '<circle class="l" style="fill:none;stroke-width:2.4" cx="31" cy="48.6" r="7"/>'),
  (224, 212, 'Trisomia 21', 'Trzy kopie chromosomu 21 — 47 chromosomów'),
  (327, 220, 'Chromosomy płci', 'XY — mężczyzna'),
  (36, 70, 'Autosomy', '22 pary chromosomów niezwiązanych z płcią'),
  (31, 48, 'Centromer', 'Przewężenie łączące chromatydy'))

# ---------------- ŚCIANA KOMÓRKOWA ----------------
R('b-sciana', 'Ściana komórkowa roślin (przekrój przez dwie komórki)',
  'Warstwy ścian dwóch sąsiednich komórek roślinnych — rysunek autorski IndexLab.',
  'Ściana pierwotna (głównie celuloza, hemicelulozy, pektyny) jest elastyczna i pozwala komórce rosnąć; wtórna odkłada się po zakończeniu wzrostu i może być zdrewniała (lignina). Plazmodesmy łączą protoplasty w symplast.',
  k('zie', '<rect class="w" style="stroke:none;opacity:.5" x="0" y="0" width="400" height="300"/>')
  + z(1, 'zie', '<rect class="w" x="150" y="0" width="47" height="300"/>', '<rect class="w" x="203" y="0" width="47" height="300"/>')
  + z(2, 'zie', '<rect class="p" style="opacity:.55" x="122" y="0" width="28" height="300"/>', '<rect class="p" style="opacity:.55" x="250" y="0" width="28" height="300"/>')
  + z(0, 'pom', '<rect class="p" x="196" y="0" width="8" height="300"/>')
  + z(3, 'nie', '<path class="l" style="stroke-width:2.4" d="M118 0 L118 300 M282 0 L282 300"/>')
  + z(4, 'fio', '<path class="w" style="fill:var(--sch-cyto)" d="M110 140 L290 140 L290 160 L110 160Z"/>')
  + tekst(50, 40, 'komórka 1', 'tx-m') + tekst(350, 40, 'komórka 2', 'tx-m'),
  (200, 60, 'Blaszka środkowa', 'Pektyny — skleja sąsiednie komórki'),
  (174, 230, 'Ściana pierwotna', 'Elastyczna, cienka — pozwala na wzrost'),
  (136, 230, 'Ściana wtórna', 'Gruba, odkładana od wewnątrz po zakończeniu wzrostu'),
  (118, 80, 'Błona komórkowa', 'Przylega do ściany od strony cytoplazmy'),
  (200, 150, 'Plazmodesma', 'Kanał cytoplazmatyczny łączący sąsiednie komórki'))

# ---------------- ATP ----------------
R('b-atp', 'Budowa ATP',
  'Cząsteczka adenozynotrifosforanu — rysunek autorski IndexLab.',
  'Hydroliza ATP do ADP i fosforanu uwalnia ok. 30,5 kJ/mol. ATP to nukleotyd — taka sama adenina i ryboza występują w RNA.',
  tlo()
  + z(0, 'zie', f'<polygon class="w" points="{" ".join(f"{pt(70, 90, 30, a)[0]},{pt(70, 90, 30, a)[1]}" for a in range(30, 390, 60))}"/>', f'<polygon class="w" points="{" ".join(f"{pt(118, 90, 22, a)[0]},{pt(118, 90, 22, a)[1]}" for a in range(-36, 324, 72))}"/>')
  + k('neu', '<path class="l" style="stroke-width:2.4" d="M118 112 L130 150"/>')
  + z(1, 'pom', f'<polygon class="w" points="{" ".join(f"{pt(150, 170, 26, a)[0]},{pt(150, 170, 26, a)[1]}" for a in range(-90, 270, 72))}"/>')
  + k('neu', '<path class="l" style="stroke-width:2.4" d="M176 160 L212 150 M240 150 L270 150 M298 150 L328 150"/>')
  + z(2, 'cze', *(f'<circle class="w" cx="{x}" cy="150" r="16"/>' for x in (226, 284, 342)))
  + ''.join(tekst(x, 155, 'P', 'tx-b') for x in (226, 284, 342))
  + z(3, 'fio', *(f'<path class="l" style="stroke-width:3;fill:none" d="M{x} 150 q4 -8 8 0 q4 8 8 0 q4 -8 8 0"/>' for x in (243, 301)))
  + tekst(150, 230, 'ADP + Pᵢ + energia', 'tx-m') + tekst(150, 214, 'ATP + H₂O →', 'tx-m'),
  (90, 90, 'Adenina', 'Zasada azotowa purynowa'),
  (150, 170, 'Ryboza', 'Pentoza — cukier pięciowęglowy'),
  (284, 178, 'Reszty fosforanowe', 'Trzy, połączone ze sobą wiązaniami bezwodnikowymi'),
  (313, 124, 'Wiązania wysokoenergetyczne', 'Ich hydroliza uwalnia energię do pracy komórki'))


# ---------------- FAZA JASNA ----------------
def bialko(x, y0, y1, w, kol, extra=''):
    return k(kol, f'<rect class="w" x="{x - w / 2}" y="{y0}" width="{w}" height="{y1 - y0}" rx="12"/>' + extra)


_hp = lambda pts, kol='cze': k(kol, ''.join(tekst(x, y, 'H⁺', 'tx-b') for x, y in pts))
_blona = lambda: k('pom', '<rect class="w" style="stroke:none;opacity:.6" x="0" y="130" width="400" height="50"/>', '<path class="l" style="stroke-width:2" d="M0 130 L400 130 M0 180 L400 180"/>')
R('b-fotosynteza', 'Faza zależna od światła w błonie tylakoidu',
  'Transport elektronów i protonów w błonie tylakoidu (uproszczony) — rysunek autorski IndexLab.',
  'Elektrony z fotolizy wody przechodzą przez PSII i PSI na NADP⁺. Gradient protonów (więcej H⁺ we wnętrzu tylakoidu) napędza syntazę ATP — to fosforylacja fotosyntetyczna.',
  tlo() + tekst(8, 22, 'stroma', 'tx-m', 'start') + tekst(8, 290, 'wnętrze tylakoidu', 'tx-m', 'start') + _blona()
  + z(0, 'zie', bialko(70, 116, 194, 54, 'zie'))
  + k('fio', bialko(150, 122, 188, 36, 'fio'))
  + z(1, 'zie', bialko(230, 116, 194, 54, 'zie'))
  + z(2, 'pom', bialko(330, 130, 190, 34, 'pom', '<circle class="w" cx="330" cy="98" r="26"/><rect class="w" x="322" y="110" width="16" height="22"/>'))
  + k('zol', ar([(30, 40), (56, 108)], 'zol', 2.4), ar([(190, 40), (216, 108)], 'zol', 2.4))
  + z(3, 'nie', tekst(60, 240, '2H₂O', 'tx-b'), ar([(80, 230), (110, 210)], 'nie', 2), tekst(130, 210, 'O₂', 'tx-b'))
  + z(4, 'cze', _hp(((170, 230), (210, 260), (250, 230), (290, 262))))
  + k('neu', ar([(330, 220), (330, 140)], 'cze', 2.2))
  + z(5, 'fio', tekst(244, 88, 'NADPH', 'tx-b'), ar([(236, 112), (246, 74)], 'fio', 2))
  + tekst(360, 60, 'ATP', 'tx-b'),
  (70, 155, 'Fotosystem II', 'Pochłania światło; elektrony uzupełnia z fotolizy wody'),
  (230, 155, 'Fotosystem I', 'Ponownie wzbudza elektrony i przekazuje je na NADP⁺'),
  (330, 98, 'Syntaza ATP', 'Przepływ H⁺ do stromy napędza syntezę ATP'),
  (90, 236, 'Fotoliza wody', 'Źródło elektronów, protonów i tlenu'),
  (230, 246, 'Gradient protonów', 'Wysokie stężenie H⁺ we wnętrzu tylakoidu'),
  (244, 88, 'NADPH', 'Siła redukcyjna dla cyklu Calvina'))

# ---------------- ŁAŃCUCH ODDECHOWY ----------------
R('b-oddychanie', 'Łańcuch oddechowy w wewnętrznej błonie mitochondrium',
  'Transport elektronów i fosforylacja oksydacyjna (uproszczone) — rysunek autorski IndexLab.',
  'Elektrony z NADH i FADH₂ przechodzą przez kompleksy łańcucha na tlen — ostateczny akceptor, z którym powstaje woda. Energia przepływu elektronów służy do pompowania H⁺; ich powrót przez syntazę ATP daje większość ATP z oddychania.',
  tlo() + tekst(8, 22, 'przestrzeń międzybłonowa', 'tx-m', 'start') + tekst(8, 290, 'macierz', 'tx-m', 'start') + _blona()
  + z(0, 'zie', bialko(60, 116, 194, 50, 'zie')) + tekst(60, 160, 'I', 'tx-b')
  + k('nie', bialko(150, 116, 194, 44, 'nie')) + tekst(150, 160, 'III', 'tx-b')
  + z(1, 'fio', '<circle class="w" cx="196" cy="118" r="11"/>')
  + z(2, 'cze', bialko(240, 116, 194, 50, 'cze')) + tekst(240, 160, 'IV', 'tx-b')
  + z(3, 'pom', bialko(334, 120, 180, 34, 'pom', '<circle class="w" cx="334" cy="212" r="26"/><rect class="w" x="326" y="178" width="16" height="22"/>'))
  + k('neu', tekst(52, 236, 'NADH', 'tx-b'), ar([(54, 222), (58, 196)], 'zie', 2), tekst(232, 250, '½O₂ → H₂O', 'tx-b'), ar([(236, 236), (240, 196)], 'cze', 2))
  + z(4, 'cze', _hp(((80, 70), (150, 50), (240, 70), (300, 46))))
  + k('neu', ar([(334, 80), (334, 176)], 'cze', 2.2)) + tekst(370, 270, 'ATP', 'tx-b'),
  (60, 184, 'Kompleks I', 'Przyjmuje elektrony z NADH i pompuje H⁺'),
  (196, 118, 'Cytochrom c', 'Ruchomy przenośnik elektronów między kompleksami III i IV'),
  (240, 184, 'Kompleks IV', 'Przekazuje elektrony na tlen — powstaje woda'),
  (334, 212, 'Syntaza ATP', 'Powrót H⁺ do macierzy napędza syntezę ATP'),
  (195, 60, 'Protony w przestrzeni międzybłonowej', 'Gradient elektrochemiczny — „magazyn” energii'))


# ---------------- FERMENTACJE ----------------
def lancuch(x, y, n, kol, r=9):
    return k(kol, ''.join(f'<circle class="w" cx="{x + i * 2.2 * r}" cy="{y}" r="{r}"/>' for i in range(n)))


R('b-fermentacje', 'Losy pirogronianu: fermentacje i oddychanie tlenowe',
  'Przemiany pirogronianu z glikolizy w różnych warunkach (kółka — atomy węgla) — rysunek autorski IndexLab.',
  'Fermentacje odtwarzają NAD⁺ potrzebny do glikolizy, ale dają tylko 2 ATP z cząsteczki glukozy (z glikolizy). Oddychanie tlenowe — ok. 30–32 ATP.',
  tlo() + k('neu', tekst(200, 22, 'glukoza (6C)', 'tx-m')) + lancuch(145, 40, 6, 'neu')
  + z(0, 'zie', ar([(200, 54), (200, 90)], 'zie', 3.4))
  + z(1, 'pom', lancuch(110, 108, 3, 'pom'), lancuch(250, 108, 3, 'pom'))
  + k('neu', ar([(190, 126), (80, 178)], 'neu', 2), ar([(200, 126), (200, 178)], 'neu', 2), ar([(210, 126), (320, 178)], 'neu', 2))
  + z(2, 'cze', lancuch(56, 200, 3, 'cze')) + tekst(78, 236, 'mleczan', 'tx-m')
  + z(3, 'fio', lancuch(176, 200, 2, 'fio'), lancuch(230, 200, 1, 'neu')) + tekst(200, 236, 'etanol + CO₂', 'tx-m')
  + z(4, 'nie', lancuch(300, 200, 2, 'nie'), lancuch(354, 200, 1, 'neu')) + tekst(330, 236, 'acetylo-CoA + CO₂', 'tx-m')
  + tekst(78, 270, 'mięśnie, bakterie', 'tx-m') + tekst(200, 270, 'drożdże', 'tx-m') + tekst(330, 270, '→ cykl Krebsa (O₂)', 'tx-m'),
  (200, 72, 'Glikoliza', 'W cytozolu; zysk 2 ATP i 2 NADH'),
  (130, 108, 'Pirogronian (3C)', 'Dwie cząsteczki z jednej glukozy'),
  (76, 200, 'Fermentacja mleczanowa', 'Pirogronian redukowany do mleczanu bez utraty CO₂'),
  (186, 200, 'Fermentacja alkoholowa', 'Dekarboksylacja: etanol i CO₂'),
  (310, 200, 'Reakcja pomostowa (tlenowa)', 'W mitochondrium; acetylo-CoA wchodzi do cyklu Krebsa'))


# ---------------- BAKTERIE: GRAM ----------------
def dwuwarstwa(x0, x1, y, kol='nie'):
    return k(kol, f'<rect class="w" x="{x0}" y="{y}" width="{x1 - x0}" height="14" rx="3"/>', ''.join(f'<circle class="p" style="stroke:none" cx="{x}" cy="{y + 3}" r="2.4"/><circle class="p" style="stroke:none" cx="{x}" cy="{y + 11}" r="2.4"/>' for x in range(x0 + 6, x1, 9)))


R('b-bakterie', 'Ściana komórkowa bakterii Gram-dodatnich i Gram-ujemnych',
  'Porównanie osłon komórki w przekroju (warstwy nie w skali) — rysunek autorski IndexLab.',
  'Gruby peptydoglikan Gram-dodatnich zatrzymuje fiolet krystaliczny (barwią się na fioletowo). Błona zewnętrzna Gram-ujemnych utrudnia działanie wielu antybiotyków (np. penicyliny), a jej LPS jest endotoksyną.',
  tlo() + tekst(100, 26, 'Gram-dodatnie', 'tx-b') + tekst(300, 26, 'Gram-ujemne', 'tx-b')
  + k('neu', '<path class="l" style="stroke-width:1;opacity:.4" d="M200 10 L200 290"/>') + tekst(100, 284, 'cytoplazma', 'tx-m') + tekst(300, 284, 'cytoplazma', 'tx-m')
  + z(0, 'zol', '<rect class="w" x="20" y="70" width="160" height="150" rx="4"/>', *(f'<path class="l" style="stroke-width:1;opacity:.6" d="M20 {y} L180 {y}"/>' for y in range(85, 220, 15)))
  + z(3, 'nie', dwuwarstwa(20, 180, 228))
  + k('nie', dwuwarstwa(220, 380, 228))
  + z(2, 'zol', '<rect class="w" x="220" y="180" width="160" height="16" rx="3"/>')
  + k('neu', '<rect style="fill:var(--sch-cyto)" x="220" y="196" width="160" height="32"/>') + tekst(300, 216, 'peryplazma', 'tx-m')
  + z(1, 'pom', dwuwarstwa(220, 380, 130).replace('<g class="k-nie">', '').replace('</g>', ''))
  + z(4, 'fio', *(f'<path class="l" style="stroke-width:2.2;fill:none" d="M{x} 130 L{x} 104 l-4 -8 M{x} 112 l5 -6"/>' for x in range(232, 380, 20))),
  (100, 145, 'Gruba warstwa peptydoglikanu', 'Nawet kilkadziesiąt warstw mureiny'),
  (300, 137, 'Błona zewnętrzna', 'Tylko u Gram-ujemnych — dodatkowa bariera'),
  (300, 188, 'Cienka warstwa peptydoglikanu', 'Leży w peryplazmie między błonami'),
  (100, 235, 'Błona komórkowa', 'Dwuwarstwa lipidowa — u obu grup'),
  (300, 104, 'Lipopolisacharyd (LPS)', 'Endotoksyna — wywołuje gorączkę i wstrząs'))

# ---------------- POROST ----------------
R('b-grzyby', 'Budowa plechy porostu (przekrój)',
  'Przekrój przez plechę listkowatą porostu — rysunek autorski IndexLab.',
  'Porost to symbioza grzyba (mykobiont) z glonem lub sinicą (fotobiont): grzyb daje wodę, sole mineralne i ochronę, fotobiont — produkty fotosyntezy. Porosty są wrażliwe na SO₂ — wykorzystuje się je w skali porostowej.',
  tlo()
  + z(0, 'pom', '<rect class="w" x="20" y="50" width="360" height="34" rx="6"/>', *(f'<path class="l" style="stroke-width:1.4;opacity:.6;fill:none" d="M{x} 56 q6 10 0 22"/>' for x in range(34, 380, 14)))
  + z(1, 'zie', *(f'<circle class="w" cx="{x}" cy="{100 + (x * 7) % 14}" r="7"/>' for x in range(36, 370, 18)))
  + z(2, 'neu', *(f'<path class="l" style="stroke-width:1.4;fill:none;opacity:.8" d="M{x} 124 C{x + 20} 140 {x - 10} 160 {x + 14} 180"/>' for x in range(30, 370, 20)))
  + z(3, 'pom', '<rect class="w" x="20" y="186" width="360" height="26" rx="6"/>')
  + z(4, 'pom', *(f'<path class="l" style="stroke-width:2.4;fill:none" d="M{x} 212 L{x} 250 M{x} 236 l-8 10 M{x} 236 l8 10"/>' for x in (70, 160, 250, 330))),
  (200, 67, 'Kora górna', 'Ściśle splecione strzępki grzyba — ochrona'),
  (162, 104, 'Warstwa glonów', 'Komórki fotobionta — fotosynteza'),
  (200, 152, 'Rdzeń', 'Luźno ułożone strzępki — magazyn wody i powietrza'),
  (200, 199, 'Kora dolna', 'Spód plechy'),
  (160, 240, 'Chwytniki (ryzyny)', 'Pęczki strzępek przytwierdzające plechę do podłoża'))

# ---------------- CYKL KOMÓRKOWY ----------------
R('b-cykl', 'Zmiana ilości DNA w cyklu komórkowym',
  'Ilość DNA w jądrze komórki diploidalnej w kolejnych fazach cyklu — wykres autorski IndexLab.',
  'Po fazie S chromosomy mają po dwie chromatydy (4c), ale liczba chromosomów się nie zmienia (2n). Komórki trwale niedzielące się wychodzą z cyklu do fazy G0.',
  osie('czas', 'ilość DNA')
  + tekst(44, 205, '2c', 'tx-b', 'end') + tekst(44, 105, '4c', 'tx-b', 'end')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M50 200 L384 200 M50 100 L384 100"/>')
  + z(3, 'fio', '<rect class="w" style="stroke:none;opacity:.8" x="290" y="30" width="44" height="232"/>')
  + z(0, 'zie', '<path class="l" style="stroke-width:4" d="M56 200 L140 200"/>')
  + z(1, 'nie', '<path class="l" style="stroke-width:4" d="M140 200 L220 100"/>')
  + z(2, 'pom', '<path class="l" style="stroke-width:4" d="M220 100 L290 100"/>')
  + k('fio', '<path class="l" style="stroke-width:4" d="M290 100 L330 100"/>')
  + z(4, 'cze', '<path class="l" style="stroke-width:4" d="M330 100 L330 200 L380 200"/>')
  + ''.join(tekst(x, 280, t, 'tx-m') for x, t in ((98, 'G1'), (180, 'S'), (255, 'G2'), (312, 'M'))),
  (98, 200, 'Faza G1', 'Wzrost komórki, synteza białek — DNA 2c'),
  (180, 150, 'Faza S', 'Replikacja DNA — ilość rośnie z 2c do 4c'),
  (255, 100, 'Faza G2', 'Przygotowanie do podziału — DNA 4c'),
  (312, 60, 'Mitoza', 'Rozdział chromatyd siostrzanych do jąder potomnych'),
  (330, 160, 'Cytokineza', 'Podział cytoplazmy — każda komórka ma znów 2c'))


# ---------------- MITOZA / MEJOZA ----------------
def xchr(x, y, kol, s=1.0):
    return k(kol, f'<path class="l" style="stroke-width:{6 * s};stroke-linecap:round" d="M{x - 6 * s} {y - 14 * s} L{x + 6 * s} {y + 14 * s} M{x + 6 * s} {y - 14 * s} L{x - 6 * s} {y + 14 * s}"/>')


def wrzeciono(cx, ys):
    return ''.join(f'<path class="l" style="stroke-width:1;opacity:.7;fill:none" d="M{cx - 80} 150 Q{cx - 30} {y} {cx} {y} Q{cx + 30} {y} {cx + 80} 150"/>' for y in ys)


R('b-mitoza-mejoza', 'Metafaza mitozy a metafaza I mejozy',
  'Ułożenie chromosomów w płaszczyźnie równikowej komórki (2n = 4) — rysunek autorski IndexLab.',
  'W metafazie mitozy w płaszczyźnie równikowej ustawiają się pojedyncze chromosomy, w metafazie I mejozy — pary chromosomów homologicznych (biwalenty). Dlatego mejoza I redukuje liczbę chromosomów o połowę.',
  tlo() + tekst(100, 28, 'mitoza', 'tx-b') + tekst(300, 28, 'mejoza I', 'tx-b')
  + k('neu', '<ellipse class="l" style="fill:none;stroke-width:2" cx="100" cy="150" rx="92" ry="104"/>', '<ellipse class="l" style="fill:none;stroke-width:2" cx="300" cy="150" rx="92" ry="104"/>')
  + z(0, 'neu', wrzeciono(100, (60, 110, 190, 240)))
  + k('neu', wrzeciono(300, (60, 110, 190, 240)))
  + z(1, 'pom', '<rect class="p" x="16" y="146" width="10" height="8"/>', '<rect class="p" x="174" y="146" width="10" height="8"/>')
  + k('pom', '<rect class="p" x="216" y="146" width="10" height="8"/>', '<rect class="p" x="374" y="146" width="10" height="8"/>')
  + z(2, 'fio', '<path class="l" style="stroke-width:1.6;stroke-dasharray:5 4" d="M100 46 L100 254"/>')
  + z(3, 'cze', xchr(100, 84, 'cze'), xchr(100, 214, 'nie')) + k('neu', xchr(100, 128, 'cze', .7), xchr(100, 172, 'nie', .7))
  + z(4, 'cze', xchr(288, 92, 'cze'), xchr(312, 92, 'cze'), xchr(288, 196, 'nie', .7), xchr(312, 196, 'nie', .7)),
  (100, 150, 'Wrzeciono podziałowe', 'Mikrotubule łączą kinetochory z biegunami'),
  (21, 150, 'Centriole', 'Na biegunach komórki zwierzęcej'),
  (100, 260, 'Płytka metafazowa', 'Płaszczyzna równikowa komórki'),
  (100, 84, 'Chromosom z dwiema chromatydami', 'W mitozie ustawia się pojedynczo'),
  (300, 92, 'Biwalent', 'Para chromosomów homologicznych — tylko w mejozie I'))


# ---------------- APOPTOZA ----------------
R('b-apoptoza', 'Apoptoza a nekroza',
  'Porównanie zaprogramowanej śmierci komórki i martwicy — rysunek autorski IndexLab.',
  'Apoptoza to uporządkowany proces (kaspazy) — nie wywołuje stanu zapalnego, usuwa np. błony między palcami zarodka i komórki z uszkodzonym DNA. Nekroza jest niekontrolowana i powoduje zapalenie.',
  tlo() + tekst(10, 24, 'apoptoza', 'tx-b', 'start') + tekst(10, 184, 'nekroza', 'tx-b', 'start')
  + kom(50, 90, 30, 'neu', 'nie')
  + k('neu', ar([(86, 90), (110, 90)], 'neu', 2), ar([(186, 90), (210, 90)], 'neu', 2), ar([(86, 240), (126, 240)], 'neu', 2))
  + z(0, 'zie', kom(148, 90, 22, 'zie', 'nie'), *(f'<circle class="w" cx="{pt(148, 90, 24, a)[0]}" cy="{pt(148, 90, 24, a)[1]}" r="6"/>' for a in (20, 100, 200, 290)))
  + z(1, 'zie', *(kom(226 + dx, 90 + dy, 9, 'zie') for dx, dy in ((0, -16), (18, 4), (-2, 20))))
  + z(2, 'fio', '<path class="w" d="M300 70 C330 40 390 60 384 100 C380 140 320 140 306 116 C326 112 330 80 300 70Z"/>', kom(334, 96, 8, 'zie'))
  + kom(50, 240, 30, 'neu', 'nie')
  + z(3, 'cze', kom(176, 240, 44, 'cze', 'nie'))
  + z(4, 'cze', '<path class="l" style="stroke-width:2.4;stroke-dasharray:6 5;fill:none" d="M270 240 m-36 0 a36 36 0 1 0 72 0 a36 36 0 1 0 -72 0"/>', *(f'<circle class="p" cx="{x}" cy="{y}" r="3"/>' for x, y in ((320, 210), (330, 250), (316, 280), (346, 230), (230, 290))))
  + k('neu', ar([(222, 240), (232, 240)], 'neu', 2)),
  (148, 90, 'Obkurczanie i pęcherzykowanie', 'Komórka maleje, błona tworzy uwypuklenia'),
  (234, 92, 'Ciałka apoptotyczne', 'Fragmenty komórki otoczone błoną'),
  (360, 90, 'Fagocytoza', 'Makrofag pochłania ciałka — bez stanu zapalnego'),
  (176, 240, 'Pęcznienie komórki', 'Napływ wody, uszkodzenie organelli'),
  (320, 250, 'Wylanie zawartości', 'Pęknięcie błony — reakcja zapalna'))

# ---------------- MECH ----------------
R('b-przeglad-roslin', 'Budowa mchu (płonnik)',
  'Gametofit mchu z osadzonym na nim sporofitem — rysunek autorski IndexLab.',
  'U mszaków dominuje gametofit (n); sporofit (2n) nie prowadzi samodzielnego życia — wyrasta z gametofitu i jest przez niego odżywiany. U paprotników i roślin nasiennych dominuje sporofit.',
  tlo()
  + z(0, 'zie', '<path class="l" style="stroke-width:4" d="M200 270 L200 160"/>', *(f'<path class="w" d="M200 {y} q{s * 30} -6 {s * 36} -20 q{-s * 18} 0 {-s * 36} 20Z"/>' for y in range(170, 266, 16) for s in (-1, 1)))
  + z(1, 'pom', *(f'<path class="l" style="stroke-width:1.6;fill:none" d="M200 270 C{200 + dx} 280 {200 + dx * 1.4} 286 {200 + dx * 1.6} 296"/>' for dx in (-30, -12, 8, 26)))
  + z(2, 'pom', '<path class="l" style="stroke-width:3;fill:none" d="M200 160 C204 120 210 80 214 60"/>')
  + z(3, 'pom', '<ellipse class="w" transform="rotate(20 222 46)" cx="222" cy="46" rx="11" ry="22"/>')
  + z(4, 'neu', '<path class="w" style="fill:var(--surface)" d="M220 18 C236 18 238 30 234 40 L214 32 C212 24 214 18 220 18Z"/>')
  + tekst(300, 120, 'sporofit 2n', 'tx-m') + tekst(300, 220, 'gametofit n', 'tx-m'),
  (200, 210, 'Gametofit (ulistniona łodyżka)', 'Pokolenie haploidalne, samożywne'),
  (200, 284, 'Chwytniki', 'Przytwierdzają do podłoża — nie są korzeniami'),
  (207, 110, 'Seta', 'Trzonek sporofitu'),
  (222, 50, 'Puszka zarodni', 'Powstają w niej zarodniki (mejoza)'),
  (240, 20, 'Czepek', 'Pozostałość rodni okrywająca młodą puszkę'))

# ---------------- C4 KRANZ ----------------
_kom = lambda cx, cy, r, kol, n=0: k(kol, f'<circle class="w" cx="{cx}" cy="{cy}" r="{r}"/>' + ''.join(f'<ellipse class="p" style="stroke:none" cx="{pt(cx, cy, r * .62, a)[0]}" cy="{pt(cx, cy, r * .62, a)[1]}" rx="3" ry="2"/>' for a in range(0, 360, 360 // n if n else 360) if n))
R('b-odzywianie-roslin', 'Anatomia liścia rośliny C4 (typ Kranz)',
  'Przekrój przez fragment liścia kukurydzy wokół wiązki przewodzącej — rysunek autorski IndexLab.',
  'U roślin C4 CO₂ wiązany jest najpierw w mezofilu (karboksylaza PEP, kwasy 4-węglowe), a cykl Calvina zachodzi w pochwie okołowiązkowej. To ogranicza fotooddychanie w gorącym klimacie (kukurydza, trzcina cukrowa).',
  tlo() + k('zie', '<rect class="w" style="stroke:none;opacity:.35" x="0" y="40" width="400" height="220"/>')
  + z(2, 'neu', *(f'<rect class="w" style="fill:var(--surface)" x="{x}" y="{y}" width="38" height="20" rx="4"/>' for x in range(2, 400, 40) for y in (20, 260)))
  + z(4, 'nie', '<path class="w" d="M322 260 C322 248 342 248 342 260 Z M342 260 C342 248 362 248 362 260Z"/>')
  + z(1, 'zie', *(_kom(*pt(200, 150, 86, a), 15, 'zie', 4).replace('<g class="k-zie">', '').replace('</g>', '') for a in range(0, 360, 30)))
  + z(0, 'zie', *(_kom(*pt(200, 150, 50, a), 16, 'zie', 8).replace('<g class="k-zie">', '').replace('</g>', '') for a in range(0, 360, 36)))
  + z(3, 'pom', '<circle class="w" cx="200" cy="150" r="30"/>', *(f'<circle class="l" style="fill:none;stroke-width:2" cx="{x}" cy="{y}" r="6"/>' for x, y in ((190, 140), (210, 140), (200, 160)))),
  (*pt(200, 150, 50, 72), 'Pochwa okołowiązkowa', 'Duże komórki z chloroplastami — cykl Calvina'),
  (*pt(200, 150, 86, 0), 'Mezofil', 'Wiązanie CO₂ przez karboksylazę PEP'),
  (40, 30, 'Skórka (epiderma)', 'Okrywa liść od góry i od dołu'),
  (200, 150, 'Wiązka przewodząca', 'Ksylem i floem'),
  (342, 254, 'Aparat szparkowy', 'Wymiana gazowa'))

# ---------------- FOTOTROPIZM ----------------
_kom_l = ''.join(f'<rect class="w" x="186" y="{y}" width="14" height="16" rx="2"/>' for y in range(120, 260, 18))
_kom_p = ''.join(f'<rect class="w" x="202" y="{y}" width="14" height="26" rx="2"/>' for y in range(110, 260, 28))
R('b-rozwoj-roslin', 'Fototropizm dodatni — rola auksyn',
  'Wygięcie koleoptyla w stronę jednostronnego światła — rysunek autorski IndexLab.',
  'Światło powoduje przemieszczanie auksyn na stronę zacienioną; tam komórki wydłużają się bardziej i organ wygina się ku światłu. Doświadczenia Darwinów i Wenta wykazały, że bodziec odbiera wierzchołek.',
  tlo()
  + k('pom', '<rect class="w" style="stroke:none" x="0" y="262" width="400" height="38"/>')
  + z(0, 'zol', ar([(30, 80), (150, 100)], 'zol', 3), ar([(30, 130), (150, 140)], 'zol', 3), ar([(30, 180), (150, 180)], 'zol', 3))
  + z(2, 'zie', _kom_p) + k('zie', _kom_l)
  + z(3, 'zie', '<path class="w" d="M186 112 C186 80 196 70 206 70 C214 72 216 90 216 110Z"/>')
  + z(1, 'cze', *(f'<circle class="p" style="stroke:none" cx="{x}" cy="{y}" r="3.4"/>' for x, y in ((224, 100), (228, 130), (224, 160), (230, 190), (226, 220), (192, 150))))
  + tekst(300, 120, 'strona', 'tx-m') + tekst(300, 136, 'zacieniona', 'tx-m'),
  (90, 140, 'Jednostronne światło', 'Bodziec kierunkowy'),
  (228, 140, 'Auksyny', 'Gromadzą się po stronie zacienionej'),
  (209, 200, 'Wydłużone komórki', 'Po stronie zacienionej rosną szybciej — organ wygina się ku światłu'),
  (202, 88, 'Wierzchołek koleoptyla', 'Odbiera bodziec świetlny i wytwarza auksyny'))

# ---------------- KLADOGRAM ----------------
_tax = ['lancetnik', 'minóg', 'okoń', 'żaba', 'jaszczurka', 'mysz']
_tx = [40, 104, 168, 232, 296, 360]
R('b-systematyka', 'Kladogram strunowców',
  'Uproszczone drzewo pokrewieństwa z zaznaczonymi cechami wspólnymi (synapomorfiami) — rysunek autorski IndexLab.',
  'Klad (grupa monofiletyczna) obejmuje wspólnego przodka i wszystkich jego potomków. Grupy siostrzane to dwie linie wychodzące z tego samego węzła. Kladogram pokazuje kolejność rozgałęzień, nie upływ czasu.',
  tlo() + ''.join(tekst(x, 30, t, 'tx-m') for x, t in zip(_tx, _tax))
  + k('neu', '<path class="l" style="stroke-width:2.4;fill:none" d="M60 280 L296 80 M104 242 L104 44 M168 188 L168 44 M232 134 L232 44 M296 80 L296 44"/>')
  + z(0, 'neu', '<path class="l" style="stroke-width:3.4" d="M60 280 L40 44"/>')
  + z(4, 'zie', '<path class="l" style="stroke-width:8;fill:none;opacity:.45;stroke-linejoin:round" d="M264 107 L296 80 L296 44 M296 80 L360 44"/>')
  + z(3, 'fio', '<path class="l" style="stroke-width:3" d="M296 80 L296 44 M296 80 L360 44"/>')
  + z(1, 'neu', '<circle class="p" cx="60" cy="280" r="7"/>')
  + z(2, 'cze', *(f'<path class="l" style="stroke-width:4" d="M{x - 7} {y - 7} L{x + 7} {y + 7}"/>' for x, y in ((84, 260), (136, 216), (200, 162), (264, 108))))
  + ''.join(tekst(x + 12, y + 18, t, 'tx-m', 'start') for x, y, t in ((84, 260, 'czaszka'), (136, 216, 'szczęki'), (200, 162, 'kończyny'), (264, 108, 'owodnia'))),
  (40, 160, 'Grupa zewnętrzna', 'Najdalej spokrewniona — punkt odniesienia'),
  (60, 280, 'Węzeł — wspólny przodek', 'Rozgałęzienie linii ewolucyjnych'),
  (200, 162, 'Synapomorfia', 'Nowa cecha wspólna gałęziom powyżej (tu kończyny)'),
  (328, 62, 'Grupy siostrzane', 'Jaszczurka i mysz — najbliżej spokrewnione na drzewie'),
  (280, 76, 'Klad owodniowców', 'Przodek z owodnią i wszyscy jego potomkowie'))

# ---------------- OWAD ----------------
R('b-bezkregowce', 'Plan budowy owada',
  'Owad w widoku z góry (np. pszczoła) — rysunek autorski IndexLab.',
  'Owady mają ciało podzielone na głowę, tułów i odwłok, trzy pary odnóży i zwykle dwie pary skrzydeł na tułowiu. Pajęczaki — głowotułów, odwłok i cztery pary odnóży, bez czułków.',
  tlo()
  + z(5, 'nie', '<path class="w" style="opacity:.6" d="M206 120 C260 70 340 70 350 100 C352 130 290 140 210 136Z"/>', '<path class="w" style="opacity:.6" d="M194 120 C140 70 60 70 50 100 C48 130 110 140 190 136Z"/>')
  + z(4, 'neu', *(f'<path class="l" style="stroke-width:3;fill:none" d="M{200 + s * 14} {y} L{200 + s * 60} {y + d} L{200 + s * 80} {y + d + 30}"/>' for y, d in ((130, -10), (144, 10), (156, 30)) for s in (-1, 1)))
  + z(2, 'pom', '<ellipse class="w" cx="200" cy="142" rx="22" ry="26"/>')
  + z(3, 'zol', '<ellipse class="w" cx="200" cy="220" rx="26" ry="52"/>', *(f'<path class="l" style="stroke-width:1.6" d="M{176 + abs(y - 220) * .2:.0f} {y} L{224 - abs(y - 220) * .2:.0f} {y}"/>' for y in (196, 214, 232, 250)))
  + z(0, 'neu', '<path class="l" style="stroke-width:2.6;fill:none" d="M192 92 C176 70 170 52 160 40 M208 92 C224 70 230 52 240 40"/>')
  + k('pom', '<circle class="w" cx="200" cy="102" r="16"/>')
  + z(1, 'neu', '<ellipse class="p" cx="188" cy="100" rx="6" ry="9"/>', '<ellipse class="p" cx="212" cy="100" rx="6" ry="9"/>'),
  (170, 54, 'Czułki', 'Narząd węchu i dotyku'),
  (188, 100, 'Oko złożone', 'Zbudowane z wielu omatidiów'),
  (200, 142, 'Tułów', 'Trzy segmenty — z nich wyrastają odnóża i skrzydła'),
  (200, 226, 'Odwłok', 'Segmentowany, bez odnóży krocznych'),
  (274, 186, 'Odnóża (3 pary)', 'Członowane, przyczepione do tułowia'),
  (300, 96, 'Skrzydła', 'Zwykle dwie pary — wytwór oskórka'))

# ---------------- RYBA ----------------
R('b-kregowce', 'Budowa zewnętrzna i pęcherz pławny ryby kostnoszkieletowej',
  'Ryba kostnoszkieletowa w widoku z boku — rysunek autorski IndexLab.',
  'Linia boczna wyczuwa ruchy i drgania wody. Pęcherz pławny regulują gęstość ciała — ryba nie musi stale płynąć, by utrzymać się na danej głębokości (ryby chrzęstnoszkieletowe go nie mają).',
  tlo()
  + z(1, 'nie', '<path class="w" d="M320 150 L380 96 L370 150 L380 204Z"/>')
  + z(0, 'nie', '<path class="w" d="M150 92 C170 50 220 50 250 92Z"/>')
  + k('nie', '<path class="w" d="M30 150 C60 90 160 80 250 96 C290 104 316 130 324 150 C316 170 290 196 250 204 C160 220 60 210 30 150Z"/>')
  + z(4, 'fio', '<ellipse class="w" style="stroke-dasharray:5 3" cx="190" cy="146" rx="62" ry="16"/>')
  + z(2, 'neu', '<path class="l" style="stroke-width:2.6;fill:none" d="M100 100 C116 130 116 170 100 204"/>')
  + z(3, 'zie', '<path class="l" style="stroke-width:2.4;stroke-dasharray:3 5;fill:none" d="M104 136 C180 120 260 124 320 148"/>')
  + z(5, 'nie', '<path class="w" d="M120 176 C140 180 160 196 150 214 C134 206 122 196 120 176Z"/>')
  + k('neu', '<circle class="w" style="fill:var(--surface)" cx="62" cy="136" r="8"/><circle class="p" cx="64" cy="136" r="3"/>'),
  (200, 74, 'Płetwa grzbietowa', 'Stabilizuje ciało'),
  (360, 150, 'Płetwa ogonowa', 'Główny napęd'),
  (110, 160, 'Pokrywa skrzelowa', 'Osłania skrzela, pompuje wodę'),
  (260, 128, 'Linia boczna', 'Narząd zmysłu wyczuwający ruch wody'),
  (190, 154, 'Pęcherz pławny', 'Wypełniony gazem — regulacja zanurzenia'),
  (138, 194, 'Płetwa piersiowa', 'Parzysta — sterowanie i hamowanie'))
