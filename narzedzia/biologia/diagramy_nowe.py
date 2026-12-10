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


# ======================= ROZSZERZENIE: wymagania maturalne =======================
def mosie(x0, x1, y0, y1, xl, yl):
    """Małe osie (do wykresów obok siebie)."""
    return (k('neu', f'<path class="l" style="stroke-width:1.6;fill:none" d="M{x0} {y1} L{x0} {y0} L{x1} {y0}"/>', f'<polygon class="p" points="{x0},{y1 - 6} {x0 - 4},{y1 + 3} {x0 + 4},{y1 + 3}"/>', f'<polygon class="p" points="{x1 + 6},{y0} {x1 - 3},{y0 - 4} {x1 - 3},{y0 + 4}"/>')
            + tekst(x1, y0 + 36, xl, 'tx-m', 'end') + tekst(x0 + 6, y1 + 2, yl, 'tx-m', 'start'))


def krzywa(f, a, b, X, Y, n=60):
    return 'M' + ' L'.join(f'{X(a + (b - a) * i / n):.1f} {Y(f(a + (b - a) * i / n)):.1f}' for i in range(n + 1))


# ---------------- ENZYMY ----------------
_ta = lambda T: (T / 40) ** 1.8 if T <= 40 else max(0.0, 1 - ((T - 40) / 18) ** 1.5)
_tX, _tY = (lambda T: 30 + T * 2.3), (lambda f: 250 - f * 180)
_pX = lambda p: 224 + p * 11.5
_gs = lambda m: (lambda p: math.exp(-((p - m) / 1.3) ** 2))
R('b-enzymy', 'Aktywność enzymu a temperatura i pH',
  'Typowy przebieg zależności szybkości reakcji enzymatycznej od temperatury i od pH (enzymy człowieka) — wykres autorski IndexLab.',
  'Niska temperatura tylko spowalnia reakcję (zmiana odwracalna), wysoka powoduje denaturację białka — nieodwracalną utratę struktury przestrzennej i centrum aktywnego. Każdy enzym ma własne optimum pH: pepsyna ok. 2, trypsyna ok. 8.',
  mosie(30, 190, 250, 40, 'temperatura', 'aktywność') + mosie(224, 390, 250, 40, 'pH', '')
  + tekst(_tX(40), 268, '≈ 40°C', 'tx-m') + ''.join(tekst(_pX(p), 268, str(p), 'tx-m') for p in (2, 7, 12))
  + k('neu', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_ta, 0, 25, _tX, _tY)}"/>')
  + z(2, 'nie', f'<path class="l" style="stroke-width:4;fill:none" d="{krzywa(_ta, 0, 25, _tX, _tY)}"/>')
  + z(0, 'zie', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_ta, 25, 44, _tX, _tY)}"/>', f'<circle class="p" cx="{_tX(40)}" cy="{_tY(1)}" r="6"/>')
  + z(1, 'cze', f'<path class="l" style="stroke-width:4;fill:none" d="{krzywa(_ta, 44, 58.5, _tX, _tY)}"/>')
  + z(3, 'fio', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_gs(2), 0, 6, _pX, _tY)}"/>')
  + z(4, 'pom', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_gs(8), 4, 12.5, _pX, _tY)}"/>')
  + tekst(_pX(2)+14, 54, 'pepsyna', 'tx-m') + tekst(_pX(8), 54, 'trypsyna', 'tx-m'),
  (_tX(40), _tY(1), 'Optimum temperatury', 'Największa szybkość reakcji — u enzymów człowieka ok. 37–40°C'),
  (_tX(51), _tY(_ta(51)), 'Denaturacja', 'Powyżej optimum białko traci strukturę — spadek nieodwracalny'),
  (_tX(14), _tY(_ta(14)), 'Niska temperatura', 'Reakcja wolniejsza, ale enzym nie ulega zniszczeniu'),
  (_pX(2), _tY(1), 'Optimum pH pepsyny', 'Ok. 2 — kwaśne środowisko żołądka'),
  (_pX(8), _tY(1), 'Optimum pH trypsyny', 'Ok. 8 — zasadowe środowisko dwunastnicy'))

# ---------------- FOTOSYNTEZA A ŚWIATŁO ----------------
_P = lambda Pm: (lambda I: Pm * (1 - math.exp(-I / 60)) - 30)
_fX, _fY = (lambda I: 50 + I), (lambda P: 200 - P)
R('b-fotosynteza', 'Intensywność fotosyntezy a natężenie światła',
  'Fotosynteza netto (fotosynteza minus oddychanie) przy dwóch stężeniach CO₂ — wykres autorski IndexLab.',
  'W punkcie kompensacyjnym fotosynteza równoważy oddychanie (wymiana gazowa netto = 0). Plateau oznacza, że czynnikiem ograniczającym przestaje być światło — dalszy wzrost daje dopiero zwiększenie stężenia CO₂ lub temperatury (prawo minimum).',
  osie('natężenie światła', 'fotosynteza netto')
  + k('neu', '<path class="l" style="stroke-width:1.4;stroke-dasharray:6 4" d="M50 200 L384 200"/>') + tekst(44, 204, '0', 'tx-m', 'end')
  + z(4, 'zie', f'<path class="l" style="stroke-width:3;fill:none;stroke-dasharray:8 4" d="{krzywa(_P(180), 0, 330, _fX, _fY)}"/>')
  + k('nie', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_P(120), 40, 200, _fX, _fY)}"/>')
  + z(1, 'cze', f'<path class="l" style="stroke-width:4;fill:none" d="{krzywa(_P(120), 0, 17.3, _fX, _fY)}"/>')
  + z(2, 'nie', f'<path class="l" style="stroke-width:4;fill:none" d="{krzywa(_P(120), 17.3, 60, _fX, _fY)}"/>')
  + z(3, 'fio', f'<path class="l" style="stroke-width:4;fill:none" d="{krzywa(_P(120), 200, 330, _fX, _fY)}"/>')
  + z(0, 'neu', '<circle class="p" cx="67.3" cy="200" r="6"/>')
  + tekst(300, 40, 'więcej CO₂', 'tx-m') + tekst(300, 136, 'mniej CO₂', 'tx-m'),
  (67, 200, 'Punkt kompensacyjny', 'Fotosynteza = oddychanie; netto brak wymiany gazowej'),
  (54, 225, 'Przewaga oddychania', 'W słabym świetle roślina wydziela CO₂'),
  (_fX(40), _fY(_P(120)(40)), 'Światło czynnikiem ograniczającym', 'Więcej światła — szybsza fotosynteza'),
  (_fX(270), _fY(_P(120)(270)), 'Punkt wysycenia', 'Dalszy wzrost światła nic nie zmienia'),
  (_fX(250), _fY(_P(180)(250)), 'Wyższe stężenie CO₂', 'Podnosi plateau — CO₂ był czynnikiem ograniczającym'))

# ---------------- HEMOGLOBINA ----------------
_S = lambda P50: (lambda p: p ** 2.7 / (p ** 2.7 + P50 ** 2.7) if p > 0 else 0)
_hX, _hY = (lambda p: 50 + p * 3), (lambda s: 262 - s * 220)
R('b-oddychanie-czl', 'Krzywa wysycenia hemoglobiny tlenem',
  'Wysycenie hemoglobiny tlenem w zależności od ciśnienia parcjalnego O₂ (wartości przybliżone) — wykres autorski IndexLab.',
  'Esowaty kształt wynika z kooperatywnego wiązania tlenu. Wzrost stężenia CO₂, spadek pH i wzrost temperatury przesuwają krzywą w prawo (efekt Bohra) — hemoglobina łatwiej oddaje tlen pracującym tkankom. Hemoglobina płodowa ma większe powinowactwo do O₂.',
  osie('', 'wysycenie Hb (%)') + tekst(384, 296, 'pO₂ (mm Hg)', 'tx-m', 'end')
  + k('neu', f'<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.7" d="M{_hX(40)} 262 L{_hX(40)} 40 M{_hX(100)} 262 L{_hX(100)} 40"/>')
  + tekst(_hX(40), 278, '40', 'tx-m') + tekst(_hX(100), 278, '100', 'tx-m') + tekst(44, 46, '100', 'tx-m', 'end')
  + z(3, 'fio', f'<path class="l" style="stroke-width:2.6;fill:none;stroke-dasharray:6 4" d="{krzywa(_S(19), 0, 110, _hX, _hY)}"/>')
  + z(2, 'cze', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_S(36), 0, 110, _hX, _hY)}"/>')
  + k('nie', f'<path class="l" style="stroke-width:3.4;fill:none" d="{krzywa(_S(27), 0, 110, _hX, _hY)}"/>')
  + z(0, 'nie', f'<circle class="p" cx="{_hX(100)}" cy="{_hY(_S(27)(100))}" r="6"/>')
  + z(1, 'nie', f'<circle class="p" cx="{_hX(40)}" cy="{_hY(_S(27)(40))}" r="6"/>'),
  (_hX(100), _hY(_S(27)(100)), 'Krew w płucach', 'Przy ok. 100 mm Hg hemoglobina jest wysycona w ok. 97%'),
  (_hX(40), _hY(_S(27)(40)), 'Krew w tkankach', 'Przy ok. 40 mm Hg — ok. 75%; oddana różnica trafia do tkanek'),
  (_hX(50), _hY(_S(36)(50)), 'Efekt Bohra', 'Więcej CO₂, niższe pH, wyższa temperatura — krzywa w prawo'),
  (_hX(20), _hY(_S(19)(20)), 'Hemoglobina płodowa', 'Krzywa w lewo — pobiera tlen z krwi matki'))

# ---------------- POTENCJAŁ CZYNNOŚCIOWY ----------------
_pc = [(0, -70), (1, -70), (1.5, -55), (2, 30), (2.9, -70), (3.4, -80), (4.6, -70), (5.3, -70)]
_aX, _aY = (lambda t: 60 + t * 60), (lambda v: 60 + (40 - v) * 1.4)
_seg = lambda a, b: 'M' + ' L'.join(f'{_aX(t):.1f} {_aY(v):.1f}' for t, v in _pc[a:b + 1])
R('b-nerwy', 'Potencjał czynnościowy neuronu',
  'Zmiany potencjału błony neuronu w trakcie impulsu nerwowego (wartości przybliżone) — wykres autorski IndexLab.',
  'Po przekroczeniu progu otwierają się kanały sodowe zależne od napięcia (zasada „wszystko albo nic”). W okresie refrakcji neuron nie odpowiada na kolejny bodziec, dzięki czemu impuls biegnie w jednym kierunku. Pompa sodowo-potasowa utrzymuje gradient jonów.',
  osie('czas (ms)', 'potencjał błony (mV)')
  + k('neu', f'<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.7" d="M50 {_aY(0)} L384 {_aY(0)}"/>') + tekst(44, _aY(0) + 4, '0', 'tx-m', 'end') + tekst(44, _aY(-70) + 4, '−70', 'tx-m', 'end')
  + z(1, 'pom', f'<path class="l" style="stroke-width:1.8;stroke-dasharray:6 4" d="M50 {_aY(-55)} L384 {_aY(-55)}"/>') + tekst(384, _aY(-55) - 6, 'próg', 'tx-m', 'end')
  + z(0, 'neu', f'<path class="l" style="stroke-width:3.4;fill:none" d="{_seg(0, 1)} M{_aX(4.6)} {_aY(-70)} L{_aX(5.3)} {_aY(-70)}"/>')
  + k('neu', f'<path class="l" style="stroke-width:3;fill:none" d="{_seg(1, 2)}"/>')
  + z(2, 'cze', f'<path class="l" style="stroke-width:3.4;fill:none" d="{_seg(2, 3)}"/>')
  + z(3, 'nie', f'<path class="l" style="stroke-width:3.4;fill:none" d="{_seg(3, 4)}"/>')
  + z(4, 'fio', f'<path class="l" style="stroke-width:3.4;fill:none" d="{_seg(4, 6)}"/>')
  + tekst(_aX(1.4), _aY(10), 'Na⁺ →', 'tx-m', 'end') + tekst(_aX(2.7), _aY(10), '← K⁺', 'tx-m', 'start'),
  (_aX(.5), _aY(-70), 'Potencjał spoczynkowy', 'Ok. −70 mV; wnętrze ujemne względem zewnątrz'),
  (_aX(1.5), _aY(-55), 'Próg pobudzenia', 'Ok. −55 mV — po jego przekroczeniu powstaje impuls'),
  (_aX(1.75), _aY(-12), 'Depolaryzacja', 'Napływ jonów Na⁺ do wnętrza — potencjał do ok. +30 mV'),
  (_aX(2.45), _aY(-20), 'Repolaryzacja', 'Wypływ jonów K⁺ — powrót ujemnego potencjału'),
  (_aX(3.4), _aY(-80), 'Hiperpolaryzacja', 'Chwilowo poniżej spoczynkowego — okres refrakcji'))

# ---------------- ŁUK ODRUCHOWY ----------------
_szara = 'M262 112 C282 120 292 138 300 140 C308 138 318 120 338 112 C344 132 330 145 318 150 C330 156 344 172 338 192 C318 182 308 162 300 160 C292 162 282 182 262 192 C256 172 270 156 282 150 C270 145 256 132 262 112Z'
R('b-nerwy', 'Łuk odruchowy (odruch rdzeniowy)',
  'Droga impulsu w prostym odruchu z udziałem rdzenia kręgowego (przekrój rdzenia, uproszczony) — rysunek autorski IndexLab.',
  'Neurony czuciowe wchodzą do rdzenia korzeniem grzbietowym (ich ciała leżą w zwoju rdzeniowym), a ruchowe wychodzą korzeniem brzusznym. Odruch zachodzi bez udziału świadomości, zanim informacja dotrze do mózgu.',
  tlo() + k('neu', '<ellipse class="w" cx="300" cy="150" rx="78" ry="62"/>')
  + z(5, 'pom', f'<path class="w" d="{_szara}"/>') + k('neu', '<circle class="p" cx="300" cy="150" r="3"/>')
  + z(0, 'zol', '<circle class="w" cx="40" cy="60" r="12"/>', '<path class="l" style="stroke-width:2" d="M30 52 L22 44 M40 48 L40 38 M50 52 L58 44"/>')
  + z(1, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M52 62 C110 70 160 76 210 92 C240 100 260 112 286 124"/>', '<circle class="w" cx="210" cy="92" r="9"/>')
  + z(2, 'fio', '<path class="l" style="stroke-width:3;fill:none" d="M288 128 C292 140 292 158 290 172"/>', '<circle class="w" cx="290" cy="150" r="6"/>')
  + z(3, 'cze', '<circle class="w" cx="292" cy="180" r="8"/>', '<path class="l" style="stroke-width:3;fill:none" d="M286 186 C250 210 200 218 150 222 C120 224 100 224 86 226"/>')
  + z(4, 'cze', '<ellipse class="w" cx="56" cy="230" rx="34" ry="16"/>', *(f'<path class="l" style="stroke-width:1;opacity:.6" d="M{x} 218 L{x} 242"/>' for x in (40, 50, 60, 70)))
  + k('neu', ar([(130, 70), (150, 74)], 'nie', 2), ar([(170, 220), (150, 222)], 'cze', 2)),
  (40, 60, 'Receptor', 'Odbiera bodziec, np. ukłucie skóry'),
  (130, 74, 'Neuron czuciowy', 'Przewodzi impuls do rdzenia przez korzeń grzbietowy'),
  (290, 150, 'Neuron pośredniczący', 'W istocie szarej łączy neuron czuciowy z ruchowym'),
  (220, 214, 'Neuron ruchowy', 'Wychodzi korzeniem brzusznym do mięśnia'),
  (56, 230, 'Efektor', 'Mięsień, który wykonuje reakcję'),
  (322, 128, 'Istota szara rdzenia', 'Ciała neuronów; na zewnątrz istota biała — aksony'))

# ---------------- MÓZGOWIE ----------------
R('b-nerwy', 'Mózgowie człowieka (przekrój strzałkowy)',
  'Główne części mózgowia w przekroju pośrodkowym, przód po lewej — rysunek autorski IndexLab.',
  'Rdzeń przedłużony zawiera ośrodki oddechowy i sercowo-naczyniowy, móżdżek koordynuje ruchy i równowagę, podwzgórze reguluje homeostazę (temperatura, głód, pragnienie) i steruje przysadką.',
  tlo()
  + z(0, 'pom', '<path class="w" d="M58 172 C34 96 110 30 208 34 C306 38 368 94 352 164 C346 188 320 196 296 194 L262 186 C246 178 230 180 214 188 L170 196 C120 202 72 200 58 172Z"/>',
      '<path class="l" style="stroke-width:1.4;fill:none;opacity:.6" d="M90 90 q20 -10 30 8 M150 60 q16 -8 24 10 M240 56 q18 -6 24 12 M300 84 q14 -2 18 14 M80 140 q14 -10 26 4"/>')
  + z(1, 'zol', '<path class="w" d="M116 140 C150 100 250 96 294 138 L286 148 C250 112 156 114 126 150Z"/>')
  + z(2, 'fio', '<ellipse class="w" cx="222" cy="160" rx="24" ry="14"/>')
  + z(3, 'cze', '<ellipse class="w" cx="186" cy="182" rx="14" ry="9"/>', '<path class="w" d="M180 190 L184 210 L190 210 L192 190Z"/>')
  + z(4, 'zie', '<path class="w" d="M276 196 C300 186 344 192 350 218 C352 244 316 254 290 244 C270 236 264 214 276 196Z"/>', '<path class="l" style="stroke-width:1.2;fill:none;opacity:.6" d="M284 208 q30 -6 58 4 M282 222 q30 -4 64 2 M288 236 q24 0 50 -4"/>')
  + z(5, 'nie', '<path class="w" d="M222 184 C250 182 262 198 260 222 C258 236 222 238 218 222Z"/>')
  + z(6, 'neu', '<path class="w" d="M226 232 L256 232 L250 292 L234 292Z"/>'),
  (120, 80, 'Kresomózgowie (kora mózgowa)', 'Ośrodki czucia, ruchów dowolnych, mowy, myślenia'),
  (206, 114, 'Ciało modzelowate', 'Spoidło łączące półkule mózgu'),
  (222, 160, 'Wzgórze', 'Przekaźnik informacji czuciowej do kory'),
  (186, 182, 'Podwzgórze', 'Homeostaza; połączone z przysadką'),
  (318, 222, 'Móżdżek', 'Koordynacja ruchów i równowaga'),
  (240, 206, 'Most', 'Łączy móżdżek z innymi częściami mózgowia'),
  (241, 262, 'Rdzeń przedłużony', 'Ośrodki oddechowy i krążenia; odruchy kaszlu, połykania'))

# ---------------- UCHO ----------------
R('b-nerwy', 'Budowa ucha człowieka',
  'Przekrój przez ucho zewnętrzne, środkowe i wewnętrzne (uproszczony) — rysunek autorski IndexLab.',
  'Fala dźwiękowa wprawia w drgania błonę bębenkową, kosteczki wzmacniają drgania i przekazują je do ślimaka, gdzie komórki zmysłowe narządu Cortiego zamieniają je na impulsy. Kanały półkoliste i przedsionek to narząd równowagi.',
  tlo() + k('neu', '<path class="w" style="fill:color-mix(in srgb,var(--text) 10%,var(--surface))" d="M60 0 L400 0 L400 300 L60 300 L60 200 L150 170 L150 130 L60 110Z"/>')
  + z(0, 'pom', '<path class="w" d="M60 40 C20 40 10 100 30 140 C40 170 20 200 40 230 C60 250 70 210 60 200 L60 110 C46 100 40 70 60 40Z"/>')
  + z(1, 'pom', '<rect class="w" style="stroke:none;opacity:.6" x="60" y="134" width="90" height="32"/>')
  + k('neu', '<rect style="fill:var(--sch-cyto)" x="156" y="110" width="66" height="80" rx="10"/>')
  + z(2, 'cze', '<ellipse class="w" cx="153" cy="150" rx="4" ry="24"/>')
  + z(3, 'zol', '<path class="w" d="M158 132 L176 124 L180 136 L170 150Z"/>', '<path class="w" d="M180 130 L198 140 L190 152 L178 140Z"/>', '<path class="w" d="M196 144 L214 142 L216 158 L204 160Z"/>')
  + z(5, 'fio', *(f'<path class="l" style="stroke-width:5;fill:none" d="{d}"/>' for d in ('M230 110 C214 70 254 50 266 86', 'M244 116 C250 70 296 70 288 112', 'M250 124 C270 96 314 110 290 134')))
  + z(4, 'nie', '<path class="l" style="stroke-width:6;fill:none" d="M226 152 C240 136 280 136 284 166 C288 196 250 204 238 184 C228 168 248 154 262 164 C274 172 264 186 254 180"/>')
  + k('neu', '<path class="l" style="stroke-width:3;fill:none" d="M284 160 C310 150 340 150 390 140"/>') + tekst(360, 130, 'nerw', 'tx-m')
  + z(6, 'pom', '<path class="w" d="M190 190 L206 190 L232 290 L210 290Z"/>'),
  (40, 120, 'Małżowina uszna', 'Zbiera fale dźwiękowe'),
  (104, 150, 'Przewód słuchowy zewnętrzny', 'Prowadzi dźwięk do błony bębenkowej'),
  (153, 150, 'Błona bębenkowa', 'Granica ucha zewnętrznego i środkowego; drga pod wpływem dźwięku'),
  (186, 140, 'Kosteczki słuchowe', 'Młoteczek, kowadełko, strzemiączko — wzmacniają drgania'),
  (258, 168, 'Ślimak', 'Narząd Cortiego — receptory słuchu'),
  (268, 84, 'Kanały półkoliste', 'Narząd równowagi — wyczuwają ruchy obrotowe głowy'),
  (210, 240, 'Trąbka słuchowa', 'Łączy ucho środkowe z gardłem — wyrównuje ciśnienie'))

# ---------------- ODPOWIEDŹ IMMUNOLOGICZNA ----------------
_imm = lambda t: (55 * math.exp(-((t - 150) / 28) ** 2) if t < 230 else 0) + (220 * (1 - math.exp(-(t - 236) / 14)) * math.exp(-(t - 236) / 260) if t > 236 else 0) + 6 / (1 + math.exp(-(t - 180) / 8))
_iX, _iY = (lambda t: t), (lambda c: 262 - c)
R('b-odpornosc', 'Odpowiedź odpornościowa pierwotna i wtórna',
  'Stężenie przeciwciał we krwi po pierwszym i ponownym kontakcie z tym samym antygenem — wykres autorski IndexLab.',
  'Odpowiedź wtórna jest szybsza i silniejsza dzięki limfocytom B i T pamięci powstałym po pierwszym kontakcie. Na tym zjawisku opierają się szczepienia ochronne (odporność swoista, czynna, sztuczna).',
  osie('czas', 'stężenie przeciwciał')
  + z(0, 'neu', ar([(80, 290), (80, 266)], 'neu', 2.4))
  + z(3, 'neu', ar([(236, 290), (236, 266)], 'neu', 2.4))
  + k('neu', f'<path class="l" style="stroke-width:1.2;stroke-dasharray:3 4;fill:none" d="M80 262 L80 40 M236 262 L236 40"/>')
  + z(1, 'nie', f'<path class="l" style="stroke-width:3.4;fill:none" d="{krzywa(_imm, 60, 222, _iX, _iY)}"/>')
  + z(2, 'fio', f'<path class="l" style="stroke-width:3.4;stroke-dasharray:4 4;fill:none" d="{krzywa(_imm, 222, 238, _iX, _iY)}"/>')
  + z(4, 'cze', f'<path class="l" style="stroke-width:3.4;fill:none" d="{krzywa(_imm, 238, 380, _iX, _iY)}"/>'),
  (80, 278, 'Pierwszy kontakt z antygenem', 'Np. zakażenie lub szczepionka'),
  (150, 262 - 61, 'Odpowiedź pierwotna', 'Kilka–kilkanaście dni opóźnienia, niski poziom przeciwciał (głównie IgM)'),
  (228, 256, 'Komórki pamięci', 'Pozostają po odpowiedzi pierwotnej przez lata'),
  (236, 278, 'Ponowny kontakt', 'Ten sam antygen'),
  (300, _iY(_imm(300)), 'Odpowiedź wtórna', 'Szybsza, silniejsza i dłuższa (głównie IgG)'))


# ---------------- SERCA KRĘGOWCÓW ----------------
def serce(x, atria, komory, przegroda=None):
    """atria/komory: listy kolorów od lewej strony rysunku; przegroda: None | 'czesc' | 'pelna'."""
    o = ''
    w = 64
    for i, c in enumerate(atria):
        aw = w / len(atria)
        o += k(c, f'<rect class="w" x="{x - w / 2 + i * aw + 2:.1f}" y="70" width="{aw - 4:.1f}" height="56" rx="10"/>')
    if len(komory) == 1:
        o += k(komory[0], f'<path class="w" d="M{x - 34} 132 L{x + 34} 132 L{x + 26} 196 Q{x} 236 {x - 26} 196Z"/>')
    else:
        o += k(komory[0], f'<path class="w" d="M{x - 34} 132 L{x - 2} 132 L{x - 2} 220 Q{x - 20} 210 {x - 26} 196Z"/>') + k(komory[1], f'<path class="w" d="M{x + 2} 132 L{x + 34} 132 L{x + 26} 196 Q{x + 20} 210 {x + 2} 220Z"/>')
    if przegroda == 'czesc':
        o += k('neu', f'<path class="l" style="stroke-width:3" d="M{x} 200 L{x} 156"/>')
    return o


R('b-kregowce', 'Serca kręgowców — porównanie',
  'Schemat budowy serca w kolejnych gromadach kręgowców (niebieski — krew odtlenowana, czerwony — utlenowana, fioletowy — mieszana) — rysunek autorski IndexLab.',
  'Ryby mają jeden obieg krwi, pozostałe kręgowce — dwa. U płazów i większości gadów krew w komorze częściowo się miesza; całkowity rozdział krwi (dwie komory) mają ptaki i ssaki — to warunek stałocieplności. U krokodyli przegroda jest pełna.',
  tlo() + ''.join(tekst(x, 40, t, 'tx-b') for x, t in ((52, 'ryba'), (150, 'płaz'), (248, 'gad'), (346, 'ptak, ssak')))
  + z(0, 'nie', serce(52, ['nie'], ['nie']))
  + z(1, 'fio', serce(150, ['nie', 'cze'], ['fio']))
  + z(2, 'fio', serce(248, ['nie', 'cze'], ['fio'], 'czesc'))
  + z(3, 'cze', serce(346, ['nie', 'cze'], ['nie', 'cze']))
  + ''.join(tekst(x, 262, t, 'tx-m') for x, t in ((52, '1P + 1K'), (150, '2P + 1K'), (248, '2P + 1K*'), (346, '2P + 2K')))
  + tekst(248, 282, '* niepełna przegroda', 'tx-m'),
  (52, 160, 'Serce ryby', 'Jeden przedsionek i jedna komora; płynie przez nie tylko krew odtlenowana'),
  (150, 166, 'Serce płaza', 'Dwa przedsionki, jedna komora — krew częściowo się miesza'),
  (248, 166, 'Serce gada', 'W komorze niepełna przegroda — mieszanie ograniczone'),
  (346, 166, 'Serce ptaka i ssaka', 'Dwie komory — pełny rozdział krwi utlenowanej i odtlenowanej'))


# ---------------- NARZĄDY HOMOLOGICZNE ----------------
def konczyna(x, hum, rad, carp, fal, rozstaw):
    """hum/rad — długości; fal — długości palców; rozstaw — kąt rozłożenia palców."""
    y = 60
    o = k('cze', f'<rect class="w" x="{x - 6}" y="{y}" width="12" height="{hum}" rx="6"/>')
    y += hum + 4
    o += k('nie', f'<rect class="w" x="{x - 9}" y="{y}" width="7" height="{rad}" rx="3.5"/><rect class="w" x="{x + 2}" y="{y}" width="7" height="{rad}" rx="3.5"/>')
    y += rad + 4
    o += k('zol', ''.join(f'<rect class="w" x="{x - 12 + i * 8}" y="{y}" width="7" height="{carp}" rx="2"/>' for i in range(4)))
    y += carp + 2
    o += k('zie', ''.join(f'<path class="l" style="stroke-width:4.5" d="M{x - 12 + i * 6} {y} L{x - 12 + i * 6 + math.sin(math.radians((i - 2) * rozstaw)) * L:.1f} {y + math.cos(math.radians((i - 2) * rozstaw)) * L:.1f}"/>' for i, L in enumerate(fal)))
    return o, y


_k1, _y1 = konczyna(70, 70, 56, 12, (24, 36, 40, 38, 30), 10)
_k2, _y2 = konczyna(200, 30, 22, 14, (40, 70, 80, 64, 44), 8)
_k3, _y3 = konczyna(330, 50, 90, 8, (14, 80, 90, 84, 70), 18)
R('b-dobor', 'Narządy homologiczne — kończyny przednie ssaków',
  'Kończyna przednia człowieka, wieloryba i nietoperza — te same kości oznaczono tym samym kolorem (proporcje uproszczone) — rysunek autorski IndexLab.',
  'Narządy homologiczne mają wspólne pochodzenie i plan budowy, choć pełnią różne funkcje (dywergencja). Narządy analogiczne (np. skrzydło ptaka i owada) pełnią podobną funkcję, ale mają różne pochodzenie (konwergencja).',
  tlo() + tekst(70, 36, 'człowiek', 'tx-b') + tekst(200, 36, 'wieloryb', 'tx-b') + tekst(330, 36, 'nietoperz', 'tx-b')
  + k('nie', '<path class="w" style="opacity:.35" d="M176 120 C160 160 168 230 200 262 C232 230 240 160 224 120Z"/>')
  + k('neu', '<path class="w" style="opacity:.25;stroke:none" d="M' + ' L'.join(f'{318 + i * 6 + math.sin(math.radians((i - 2) * 18)) * L:.1f} {_y3 + math.cos(math.radians((i - 2) * 18)) * L:.1f}' for i, L in enumerate((14, 80, 90, 84, 70))) + f' L330 {_y3}Z"/>')
  + ''.join(g.replace('<g class=', f'<g data-z="{i}" class=', 1) for i, g in enumerate(_k1.replace('</g><g', '</g>\n<g').split('\n'))) + _k2 + _k3,
  (70, 95, 'Kość ramienna', 'Jedna kość ramienia — u wszystkich trzech gatunków'),
  (75, 160, 'Kości przedramienia', 'Kość promieniowa i łokciowa'),
  (73, 200, 'Kości nadgarstka i śródręcza', 'U wieloryba krótkie, w płetwie'),
  (73, 236, 'Paliczki', 'U nietoperza bardzo wydłużone — rozpinają błonę lotną'))


# ---------------- CYKL MENSTRUACYJNY ----------------
_g = lambda t, m, s: math.exp(-((t - m) / s) ** 2)
_mX = lambda t: 50 + t * 11.6
_hor = {'FSH': lambda t: 22 * _g(t, 3, 3) + 30 * _g(t, 13.6, 1) + 10,
        'LH': lambda t: 92 * _g(t, 14, .9) + 10,
        'E': lambda t: 66 * _g(t, 12.4, 2.4) + 26 * _g(t, 21, 3) + 8,
        'P': lambda t: 70 * _g(t, 21, 3.4) + 4}
_endo = lambda t: (40 - 34 * t / 5) if t < 5 else (6 + (t - 5) * 2.4 if t < 14 else 27.6 + (t - 14) * 1.5)
_hY = lambda v: 160 - v
R('b-rozmnazanie', 'Cykl menstruacyjny — hormony i błona śluzowa macicy',
  'Zmiany stężeń hormonów i grubości błony śluzowej macicy w 28-dniowym cyklu (wartości względne) — wykres autorski IndexLab.',
  'Wzrost stężenia estrogenów wywołuje (dodatnie sprzężenie zwrotne) wyrzut LH, który powoduje owulację ok. 14. dnia. Ciałko żółte wydziela progesteron utrzymujący błonę śluzową; gdy nie dojdzie do zapłodnienia, ciałko zanika, progesteron spada i zaczyna się menstruacja.',
  k('neu', f'<path class="l" style="stroke-width:1.6" d="M50 160 L380 160 M50 262 L380 262"/>')
  + ''.join(tekst(_mX(t), 280, str(t), 'tx-m') for t in (1, 7, 14, 21, 28)) + tekst(390, 296, 'dzień cyklu', 'tx-m', 'end')
  + z(4, 'neu', f'<path class="l" style="stroke-width:1.6;stroke-dasharray:5 4" d="M{_mX(14)} 30 L{_mX(14)} 262"/>')
  + k('nie', f'<path class="l" style="stroke-width:2.4;fill:none;opacity:.8" d="{krzywa(_hor["FSH"], 0, 28, _mX, _hY)}"/>') + tekst(_mX(3), _hY(36), 'FSH', 'tx-m')
  + z(1, 'zie', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_hor["E"], 0, 28, _mX, _hY)}"/>')
  + z(2, 'fio', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_hor["P"], 0, 28, _mX, _hY)}"/>')
  + z(0, 'cze', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(_hor["LH"], 0, 28, _mX, _hY)}"/>')
  + k('cze', f'<path class="w" style="opacity:.8" d="M50 262 {krzywa(_endo, 5, 28, _mX, lambda h: 262 - h * 1.6)[1:].replace("M", "L")} L{_mX(28)} 262Z"/>')
  + z(3, 'cze', f'<path class="p" style="opacity:.9" d="M50 262 L50 {262 - 64} {krzywa(_endo, 0, 5, _mX, lambda h: 262 - h * 1.6)[1:].replace("M", "L")} L{_mX(5)} 262Z"/>')
  + tekst(_mX(21), 180, 'błona śluzowa macicy', 'tx-m'),
  (_mX(14), _hY(_hor['LH'](14)), 'Szczyt LH', 'Gwałtowny wyrzut LH wywołuje owulację'),
  (_mX(11), _hY(_hor['E'](11)), 'Estrogeny', 'Wydzielane przez rosnący pęcherzyk; odbudowa błony śluzowej'),
  (_mX(22), _hY(_hor['P'](22)), 'Progesteron', 'Z ciałka żółtego — przygotowuje macicę do zagnieżdżenia'),
  (_mX(2.5), 240, 'Menstruacja', 'Złuszczanie błony śluzowej macicy (dni 1–5)'),
  (_mX(14), 200, 'Owulacja', 'Uwolnienie komórki jajowej z pęcherzyka Graafa (ok. 14. dzień)'))

# ---------------- UKŁAD ROZRODCZY ŻEŃSKI ----------------
R('b-rozmnazanie', 'Żeński układ rozrodczy',
  'Narządy rozrodcze kobiety w widoku od przodu (uproszczone) — rysunek autorski IndexLab.',
  'Do zapłodnienia dochodzi zwykle w bańce jajowodu; zarodek wędruje do macicy i zagnieżdża się w błonie śluzowej po ok. 6–7 dniach. Jajniki są też gruczołami dokrewnymi (estrogeny, progesteron).',
  tlo()
  + z(1, 'pom', '<path class="l" style="stroke-width:7;fill:none" d="M164 100 C130 80 100 70 80 92 M236 100 C270 80 300 70 320 92"/>')
  + z(2, 'pom', '<path class="l" style="stroke-width:2.4;fill:none" d="M80 92 l-14 -6 M80 92 l-16 4 M80 92 l-10 14 M320 92 l14 -6 M320 92 l16 4 M320 92 l10 14"/>')
  + z(0, 'cze', '<ellipse class="w" cx="96" cy="130" rx="22" ry="14"/>', '<ellipse class="w" cx="304" cy="130" rx="22" ry="14"/>')
  + z(3, 'pom', '<path class="w" d="M160 92 C160 80 240 80 240 92 C240 150 224 190 214 206 L186 206 C176 190 160 150 160 92Z"/>')
  + z(4, 'cze', '<path class="w" style="opacity:.8" d="M176 100 L224 100 C222 140 210 170 204 186 L196 186 C190 170 178 140 176 100Z"/>')
  + z(5, 'fio', '<rect class="w" x="186" y="206" width="28" height="22" rx="4"/>')
  + z(6, 'neu', '<path class="w" d="M190 228 L210 228 L216 292 L184 292Z"/>'),
  (96, 130, 'Jajnik', 'Dojrzewanie komórek jajowych; hormony płciowe'),
  (124, 80, 'Jajowód', 'Miejsce zapłodnienia; transport komórki jajowej'),
  (68, 92, 'Lejek jajowodu', 'Strzępki wychwytują komórkę jajową po owulacji'),
  (230, 160, 'Macica', 'Rozwój zarodka i płodu'),
  (200, 130, 'Błona śluzowa macicy', 'Endometrium — zmienia się w cyklu; tu zagnieżdża się zarodek'),
  (200, 217, 'Szyjka macicy', 'Łączy macicę z pochwą'),
  (200, 262, 'Pochwa', 'Narząd kopulacyjny i kanał rodny'))

# ---------------- UKŁAD ROZRODCZY MĘSKI ----------------
R('b-rozmnazanie', 'Męski układ rozrodczy',
  'Narządy rozrodcze mężczyzny w widoku z boku (uproszczone, przód po lewej) — rysunek autorski IndexLab.',
  'Plemniki powstają w kanalikach nasiennych jąder (spermatogeneza), dojrzewają w najądrzu. Wydzieliny pęcherzyków nasiennych (fruktoza) i gruczołu krokowego tworzą z plemnikami nasienie. Jądra leżą w mosznie — w temperaturze niższej niż wnętrze ciała.',
  tlo() + k('pom', '<ellipse class="w" style="opacity:.7" cx="200" cy="70" rx="44" ry="34"/>') + tekst(200, 74, 'pęcherz', 'tx-m')
  + z(3, 'zie', '<path class="w" d="M244 84 C266 80 274 104 258 116 C246 124 232 114 236 104Z"/>')
  + z(5, 'neu', '<path class="l" style="stroke-width:4;fill:none" d="M200 104 L200 140 C196 170 160 188 120 196 L64 204"/>')
  + z(4, 'fio', '<ellipse class="w" cx="204" cy="124" rx="20" ry="14"/>')
  + k('neu', '<path class="w" style="opacity:.6" d="M196 150 C176 176 140 190 62 196 L60 214 C140 214 186 200 214 162Z"/>')
  + z(2, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M188 236 C230 230 250 180 260 130 C268 90 280 50 250 40 C220 34 230 80 240 96 C236 110 222 118 214 122"/>')
  + z(0, 'cze', '<ellipse class="w" cx="168" cy="244" rx="24" ry="30"/>')
  + z(1, 'pom', '<path class="w" d="M186 220 C200 228 202 262 186 272 C194 256 194 236 186 220Z"/>')
  + k('neu', '<path class="l" style="stroke-width:1.6;fill:none;stroke-dasharray:4 4" d="M136 218 C130 260 160 296 196 282"/>'),
  (168, 244, 'Jądro', 'Spermatogeneza i wytwarzanie testosteronu'),
  (192, 246, 'Najądrze', 'Dojrzewanie i magazynowanie plemników'),
  (268, 100, 'Nasieniowód', 'Transportuje plemniki do cewki moczowej'),
  (252, 100, 'Pęcherzyk nasienny', 'Wydzielina z fruktozą — źródło energii plemników'),
  (204, 124, 'Gruczoł krokowy (prostata)', 'Wydzielina zwiększająca ruchliwość plemników'),
  (110, 198, 'Cewka moczowa', 'Wspólna droga moczu i nasienia'))

# ---------------- ROZWÓJ ZARODKA ----------------
R('b-rozmnazanie', 'Wczesny rozwój zarodka: bruzdkowanie i gastrulacja',
  'Stadia moruli, blastuli i gastruli w przekroju (schemat ogólny, np. lancetnik) — rysunek autorski IndexLab.',
  'Z ektodermy powstają naskórek i układ nerwowy, z mezodermy — mięśnie, szkielet, układ krwionośny i wydalniczy, z endodermy — nabłonek przewodu pokarmowego i układu oddechowego, wątroba, trzustka. U pierwouste pragęba staje się otworem gębowym, u wtórouste — odbytowym.',
  tlo() + tekst(54, 260, 'morula', 'tx-m') + tekst(150, 260, 'blastula', 'tx-m') + tekst(300, 270, 'gastrula', 'tx-m')
  + k('pom', *(f'<circle class="w" cx="{54 + dx}" cy="{150 + dy}" r="11"/>' for dx, dy in ((0, 0), (-16, -10), (16, -10), (-16, 10), (16, 10), (0, -20), (0, 20))))
  + k('neu', ar([(80, 150), (100, 150)], 'neu', 2), ar([(200, 150), (222, 150)], 'neu', 2))
  + k('pom', *(f'<circle class="w" cx="{pt(150, 150, 36, a)[0]}" cy="{pt(150, 150, 36, a)[1]}" r="8"/>' for a in range(0, 360, 24)))
  + z(0, 'neu', '<circle class="w" style="fill:var(--sch-cyto)" cx="150" cy="150" r="27"/>')
  + z(1, 'nie', f'<path class="l" style="stroke-width:12;fill:none" d="{arc(300, 160, 76, 100, 440)}"/>')
  + z(3, 'cze', '<ellipse class="w" cx="262" cy="166" rx="10" ry="38"/>', '<ellipse class="w" cx="338" cy="166" rx="10" ry="38"/>')
  + z(4, 'neu', '<path style="fill:var(--sch-cyto)" d="M284 236 L284 140 Q300 112 316 140 L316 236Z"/>')
  + z(2, 'zol', '<path class="l" style="stroke-width:9;fill:none" d="M280 232 L280 140 Q300 104 320 140 L320 232"/>')
  + z(5, 'fio', '<circle class="l" style="fill:none;stroke-width:2.4;stroke-dasharray:3 3" cx="300" cy="236" r="12"/>'),
  (150, 150, 'Blastocel', 'Jama wewnątrz blastuli'),
  (300, 84, 'Ektoderma', 'Listek zewnętrzny: naskórek, układ nerwowy'),
  (320, 170, 'Endoderma', 'Listek wewnętrzny: nabłonek jelita, płuca, wątroba'),
  (262, 166, 'Mezoderma', 'Listek środkowy: mięśnie, szkielet, krew, nerki'),
  (300, 190, 'Prajelito', 'Jama otoczona endodermą — zawiązek przewodu pokarmowego'),
  (300, 236, 'Pragęba (blastopor)', 'Otwór prajelita'))

# ---------------- PRZEKRÓJ KORZENIA ----------------
R('b-gospodarka-wodna', 'Przekrój poprzeczny korzenia (strefa włośnikowa)',
  'Budowa pierwotna korzenia rośliny dwuliściennej (uproszczona) — rysunek autorski IndexLab.',
  'Woda płynie przez korę drogą apoplastyczną (ścianami) i symplastyczną (cytoplazmą). Pasemka Caspary’ego w endodermie (suberyna) zamykają drogę apoplastyczną — woda i jony muszą przejść przez błony komórek endodermy, co pozwala kontrolować pobieranie soli.',
  tlo()
  + z(0, 'zie', '<circle class="w" cx="200" cy="150" r="130"/>', *(f'<path class="l" style="stroke-width:2.4" d="M{pt(200, 150, 130, a)[0]} {pt(200, 150, 130, a)[1]} L{pt(200, 150, 150, a + 4)[0]} {pt(200, 150, 150, a + 4)[1]}"/>' for a in (200, 240, 300, 340, 20)))
  + z(1, 'neu', '<circle class="w" style="fill:var(--surface)" cx="200" cy="150" r="122"/>', *(f'<circle class="l" style="fill:none;stroke-width:1;opacity:.5" cx="{pt(200, 150, r, a)[0]}" cy="{pt(200, 150, r, a)[1]}" r="11"/>' for r in (74, 96, 112) for a in range(0, 360, 360 // int(r / 7))))
  + z(2, 'pom', '<circle class="l" style="fill:var(--kk);stroke-width:12" cx="200" cy="150" r="58"/>', *(f'<circle class="p" style="fill:var(--sch-cze);stroke:none" cx="{pt(200, 150, 58, a)[0]}" cy="{pt(200, 150, 58, a)[1]}" r="2.4"/>' for a in range(0, 360, 20)))
  + z(3, 'fio', '<circle class="l" style="fill:var(--sch-cyto);stroke-width:4" cx="200" cy="150" r="48"/>')
  + z(4, 'nie', '<path class="w" d="M200 106 L210 140 L244 150 L210 160 L200 194 L190 160 L156 150 L190 140Z"/>')
  + z(5, 'pom', *(f'<circle class="w" cx="{pt(200, 150, 28, a)[0]}" cy="{pt(200, 150, 28, a)[1]}" r="7"/>' for a in (45, 135, 225, 315))),
  (pt(200, 150, 140, 300)[0], pt(200, 150, 140, 300)[1], 'Skórka z włośnikami', 'Włośniki zwiększają powierzchnię pobierania wody'),
  (200, 54, 'Kora pierwotna', 'Miękisz — droga wody do walca osiowego'),
  (200, 92, 'Endoderma z pasemkami Caspary’ego', 'Zamyka drogę apoplastyczną'),
  (244, 150, 'Okolnica (perycykl)', 'Z niej wyrastają korzenie boczne'),
  (200, 120, 'Drewno (ksylem)', 'Ułożone promieniście — przewodzi wodę w górę'),
  (220, 130, 'Łyko (floem)', 'Między ramionami drewna — transport asymilatów'))

# ---------------- TRANSLACJA ----------------
def trna(x, y, kol, aa=True):
    o = k(kol, f'<rect class="w" x="{x - 11}" y="{y}" width="22" height="40" rx="5"/>', f'<rect class="w" x="{x - 15}" y="{y + 36}" width="30" height="12" rx="3"/>')
    if aa:
        o += k('zol', f'<circle class="w" cx="{x}" cy="{y - 10}" r="9"/>')
    return o


R('b-translacja', 'Translacja na rybosomie',
  'Etap elongacji translacji u eukariontów (uproszczony) — rysunek autorski IndexLab.',
  'Rybosom przesuwa się po mRNA w kierunku 5′→3′ o jeden kodon. Do miejsca A wchodzi aminoacylo-tRNA z antykodonem komplementarnym do kodonu, w miejscu P znajduje się tRNA z rosnącym łańcuchem, przez miejsce E tRNA opuszcza rybosom. Wiązanie peptydowe tworzy rRNA dużej podjednostki (rybozym).',
  tlo()
  + z(2, 'pom', '<ellipse class="w" style="opacity:.85" cx="200" cy="140" rx="112" ry="62"/>')
  + z(1, 'pom', '<ellipse class="w" cx="200" cy="222" rx="104" ry="22"/>')
  + k('neu', ''.join(f'<rect class="l" style="fill:var(--surface);stroke-width:1.2" x="{x}" y="198" width="54" height="14" rx="3"/>' for x in (116, 173, 230)))
  + tekst(143, 120, 'E', 'tx-b') + tekst(200, 120, 'P', 'tx-b') + tekst(257, 120, 'A', 'tx-b')
  + z(5, 'neu', trna(143, 158, 'neu', False))
  + z(4, 'zie', trna(200, 150, 'zie', True))
  + z(3, 'nie', trna(257, 150, 'nie', True))
  + z(6, 'zol', *(f'<circle class="w" cx="{x}" cy="{y}" r="9"/>' for x, y in ((186, 124), (172, 110), (164, 92), (150, 78), (136, 66))))
  + z(0, 'cze', '<path class="l" style="stroke-width:4" d="M10 236 L390 236"/>', ''.join(f'<path class="l" style="stroke-width:1.4" d="M{x} 236 L{x} 228"/>' for x in range(20, 390, 19)))
  + tekst(14, 258, '5′', 'tx-m', 'start') + tekst(386, 258, '3′', 'tx-m', 'end') + k('neu', ar([(320, 270), (370, 270)], 'neu', 2)),
  (60, 236, 'mRNA', 'Odczytywane kodon po kodonie w kierunku 5′→3′'),
  (330, 222, 'Mała podjednostka rybosomu', 'Wiąże mRNA'),
  (300, 100, 'Duża podjednostka rybosomu', 'Zawiera miejsca E, P, A; katalizuje wiązanie peptydowe'),
  (257, 176, 'Miejsce A', 'Wchodzi aminoacylo-tRNA z kolejnym aminokwasem'),
  (200, 176, 'Miejsce P', 'tRNA z rosnącym łańcuchem polipeptydowym'),
  (143, 176, 'Miejsce E', 'Wolne tRNA opuszcza rybosom'),
  (150, 78, 'Łańcuch polipeptydowy', 'Aminokwasy połączone wiązaniami peptydowymi'))


# ---------------- NABŁONKI ----------------
def nablonek(x0, y0, typ):
    o = k('pom', f'<path class="l" style="stroke-width:3" d="M{x0} {y0 + 90} L{x0 + 170} {y0 + 90}"/>')
    if typ == 'plaski':
        o += k('pom', ''.join(f'<path class="w" d="M{x0 + i * 42} {y0 + 90} L{x0 + i * 42} {y0 + 76} Q{x0 + i * 42 + 21} {y0 + 70} {x0 + i * 42 + 42} {y0 + 76} L{x0 + i * 42 + 42} {y0 + 90}Z"/><ellipse class="p" style="fill:var(--sch-fio)" cx="{x0 + i * 42 + 21}" cy="{y0 + 80}" rx="8" ry="3.5"/>' for i in range(4)))
    elif typ == 'szescienny':
        o += k('pom', ''.join(f'<rect class="w" x="{x0 + i * 34}" y="{y0 + 56}" width="34" height="34"/><circle class="p" style="fill:var(--sch-fio)" cx="{x0 + i * 34 + 17}" cy="{y0 + 73}" r="6"/>' for i in range(5)))
    elif typ == 'walcowaty':
        o += k('pom', ''.join(f'<rect class="w" x="{x0 + i * 28}" y="{y0 + 20}" width="28" height="70"/><ellipse class="p" style="fill:var(--sch-fio)" cx="{x0 + i * 28 + 14}" cy="{y0 + 74}" rx="5" ry="8"/><path class="l" style="stroke-width:1" d="M{x0 + i * 28 + 4} {y0 + 20} l0 -5 M{x0 + i * 28 + 10} {y0 + 20} l0 -5 M{x0 + i * 28 + 16} {y0 + 20} l0 -5 M{x0 + i * 28 + 22} {y0 + 20} l0 -5"/>' for i in range(6)))
    else:
        for r, (h, n) in enumerate(((22, 6), (20, 7), (14, 8), (8, 9))):
            y = y0 + 90 - sum(hh for hh, _ in ((22, 6), (20, 7), (14, 8), (8, 9))[:r + 1])
            w = 170 / n
            o += k('pom', ''.join(f'<rect class="w" x="{x0 + i * w:.1f}" y="{y}" width="{w:.1f}" height="{h}"/><ellipse class="p" style="fill:var(--sch-fio)" cx="{x0 + i * w + w / 2:.1f}" cy="{y + h / 2}" rx="{min(5, w / 3):.1f}" ry="{min(4, h / 3):.1f}"/>' for i in range(n)))
    return o


R('b-tkanki-zwierzece', 'Rodzaje tkanki nabłonkowej',
  'Nabłonki pokrywające w przekroju (schemat) — rysunek autorski IndexLab.',
  'Nabłonek jednowarstwowy płaski ułatwia dyfuzję (pęcherzyki płucne, śródbłonek naczyń), walcowaty z mikrokosmkami — wchłanianie (jelito), wielowarstwowy płaski chroni przed uszkodzeniami (naskórek, przełyk). Nabłonki nie mają naczyń krwionośnych.',
  tlo() + tekst(105, 22, 'jednowarstwowy płaski', 'tx-m') + tekst(295, 22, 'jednowarstwowy sześcienny', 'tx-m') + tekst(105, 162, 'jednowarstwowy walcowaty', 'tx-m') + tekst(295, 162, 'wielowarstwowy płaski', 'tx-m')
  + z(0, 'pom', nablonek(20, 20, 'plaski')) + z(1, 'pom', nablonek(210, 20, 'szescienny'))
  + z(2, 'pom', nablonek(20, 160, 'walcowaty')) + z(3, 'pom', nablonek(210, 160, 'wielo'))
  + z(4, 'pom', '<path class="l" style="stroke-width:3" d="M20 110 L190 110"/>'),
  (105, 96, 'Nabłonek jednowarstwowy płaski', 'Pęcherzyki płucne, śródbłonek naczyń — szybka dyfuzja'),
  (295, 93, 'Nabłonek jednowarstwowy sześcienny', 'Kanaliki nerkowe, gruczoły'),
  (105, 210, 'Nabłonek jednowarstwowy walcowaty', 'Jelito — mikrokosmki zwiększają powierzchnię wchłaniania'),
  (295, 220, 'Nabłonek wielowarstwowy płaski', 'Naskórek, jama ustna, przełyk — ochrona'),
  (40, 110, 'Błona podstawna', 'Oddziela nabłonek od tkanki łącznej'))

# ---------------- TKANKA MIĘŚNIOWA ----------------
R('b-ruch', 'Rodzaje tkanki mięśniowej',
  'Komórki i włókna trzech rodzajów tkanki mięśniowej (schemat) — rysunek autorski IndexLab.',
  'Mięśnie szkieletowe kurczą się szybko i zależnie od woli, sercowy — rytmicznie i niezależnie od woli (automatyzm), gładki — wolno i długotrwale, niezależnie od woli (ściany narządów wewnętrznych i naczyń).',
  tlo() + tekst(10, 26, 'szkieletowa', 'tx-b', 'start') + tekst(10, 120, 'sercowa', 'tx-b', 'start') + tekst(10, 216, 'gładka', 'tx-b', 'start')
  + z(0, 'cze', '<rect class="w" x="20" y="38" width="360" height="44" rx="20"/>', ''.join(f'<path class="l" style="stroke-width:1.4;opacity:.6" d="M{x} 40 L{x} 80"/>' for x in range(36, 370, 8)))
  + z(4, 'fio', *(f'<ellipse class="p" cx="{x}" cy="{y}" rx="9" ry="3.5"/>' for x, y in ((70, 41), (160, 79), (240, 41), (330, 79))))
  + z(1, 'cze', '<path class="w" d="M20 132 L130 132 L150 124 L250 124 L270 136 L380 136 L380 170 L270 170 L250 180 L150 176 L130 168 L20 168Z"/>', ''.join(f'<path class="l" style="stroke-width:1.2;opacity:.55" d="M{x} 132 L{x} 168"/>' for x in range(26, 376, 8) if abs(x - 140) > 8 and abs(x - 260) > 8), '<ellipse class="p" style="fill:var(--sch-fio)" cx="80" cy="150" rx="8" ry="5"/><ellipse class="p" style="fill:var(--sch-fio)" cx="200" cy="150" rx="8" ry="5"/><ellipse class="p" style="fill:var(--sch-fio)" cx="320" cy="152" rx="8" ry="5"/>')
  + z(3, 'neu', '<path class="l" style="stroke-width:4" d="M140 126 L140 172 M260 126 L260 176"/>')
  + z(2, 'cze', *(f'<path class="w" d="M{x} 254 Q{x + 45} 230 {x + 90} 254 Q{x + 45} 278 {x} 254Z"/><ellipse class="p" style="fill:var(--sch-fio)" cx="{x + 45}" cy="254" rx="9" ry="3.5"/>' for x in (20, 100, 180, 260))),
  (200, 60, 'Tkanka poprzecznie prążkowana szkieletowa', 'Wielojądrowe włókna (komórczaki), prążkowanie'),
  (200, 150, 'Tkanka poprzecznie prążkowana sercowa', 'Komórki rozgałęzione, 1–2 jądra położone centralnie'),
  (65, 254, 'Tkanka gładka', 'Wrzecionowate komórki z jednym jądrem, bez prążkowania'),
  (260, 150, 'Wstawka', 'Połączenie komórek mięśnia sercowego — szybkie przewodzenie pobudzenia'),
  (160, 79, 'Jądra na obwodzie włókna', 'Typowe dla mięśni szkieletowych'))

# ---------------- MIĘŚNIE ANTAGONISTYCZNE ----------------
R('b-ruch', 'Mięśnie antagonistyczne — zginanie w stawie łokciowym',
  'Ramię przy zginaniu przedramienia (widok z boku, uproszczony) — rysunek autorski IndexLab.',
  'Mięsień może tylko się kurczyć i ciągnąć kość — dlatego działa w parach antagonistycznych. Przy zginaniu kurczy się mięsień dwugłowy, a trójgłowy jest rozkurczony; przy prostowaniu odwrotnie.',
  tlo()
  + z(4, 'neu', '<path class="l" style="stroke-width:16;stroke-linecap:round" d="M90 60 L188 186"/>')
  + k('neu', '<path class="l" style="stroke-width:12;stroke-linecap:round" d="M196 192 L336 112"/>', '<path class="l" style="stroke-width:8;stroke-linecap:round" d="M200 200 L340 126"/>')
  + z(3, 'zol', '<circle class="w" cx="192" cy="192" r="16"/>')
  + z(0, 'cze', '<ellipse class="w" transform="rotate(52 156 108)" cx="156" cy="108" rx="58" ry="22"/>')
  + z(2, 'zol', '<path class="l" style="stroke-width:4;fill:none" d="M188 148 L218 172 M108 58 L118 64"/>')
  + z(1, 'nie', '<ellipse class="w" transform="rotate(52 112 146)" cx="112" cy="146" rx="56" ry="12"/>', '<path class="l" style="stroke-width:4;stroke:var(--sch-zol)" d="M146 192 L178 206"/>')
  + k('neu', ar([(240, 120), (270, 92)], 'cze', 2.4)),
  (160, 108, 'Mięsień dwugłowy ramienia', 'Kurczy się — zgina przedramię'),
  (112, 146, 'Mięsień trójgłowy ramienia', 'Rozkurczony; jego skurcz prostuje rękę'),
  (204, 160, 'Ścięgno', 'Łączy mięsień z kością'),
  (192, 192, 'Staw łokciowy', 'Punkt podparcia dźwigni'),
  (132, 112, 'Kość ramienna', 'Przyczep początkowy obu mięśni'))

# ---------------- OSTEON ----------------
R('b-ruch', 'Osteon — budowa tkanki kostnej zbitej',
  'Przekrój poprzeczny przez osteon (system Haversa) — rysunek autorski IndexLab.',
  'Osteony biegną wzdłuż długiej osi kości. Substancja międzykomórkowa zawiera kolagen (elastyczność) i sole wapnia i fosforu, głównie hydroksyapatyt (twardość). Osteocyty łączą się wypustkami w kanalikach i odżywiają przez nie z naczyń kanału osteonu.',
  tlo() + k('zol', '<rect class="w" style="stroke:none;opacity:.5" x="0" y="0" width="400" height="300"/>')
  + z(1, 'zol', *(f'<circle class="l" style="fill:none;stroke-width:{2.6 if r % 20 else 1.4}" cx="200" cy="150" r="{r}"/>' for r in range(26, 118, 12)), '<circle class="w" style="opacity:.6" cx="200" cy="150" r="116"/>')
  + z(3, 'nie', '<rect class="w" style="fill:var(--sch-cyto)" x="0" y="143" width="188" height="14"/>', '<path class="l" style="stroke-width:2;stroke:var(--sch-cze)" d="M0 150 L188 150"/>')
  + z(0, 'nie', '<circle class="w" style="fill:var(--sch-cyto)" cx="200" cy="150" r="18"/>', '<circle class="p" style="fill:var(--sch-cze);stroke:none" cx="194" cy="148" r="5"/><circle class="p" style="fill:var(--sch-nie);stroke:none" cx="206" cy="154" r="5"/>')
  + z(2, 'pom', *(f'<ellipse class="p" transform="rotate({a + 90} {pt(200, 150, r, a)[0]} {pt(200, 150, r, a)[1]})" cx="{pt(200, 150, r, a)[0]}" cy="{pt(200, 150, r, a)[1]}" rx="7" ry="3.5"/>' for r, s in ((44, 0), (68, 20), (92, 10)) for a in range(s, 360 + s, 40) if not (160 < a % 360 < 200)))
  + z(4, 'pom', *(f'<path class="l" style="stroke-width:1;opacity:.8" d="M{pt(200, 150, 72, a)[0]} {pt(200, 150, 72, a)[1]} L{pt(200, 150, 88, a)[0]} {pt(200, 150, 88, a)[1]}"/>' for a in range(25, 360, 40) if not (150 < a < 210))),
  (200, 150, 'Kanał osteonu (Haversa)', 'Biegną w nim naczynia krwionośne i nerwy'),
  (200, 50, 'Blaszki kostne', 'Koncentryczne warstwy substancji międzykomórkowej'),
  (pt(200, 150, 68, 20)[0], pt(200, 150, 68, 20)[1], 'Osteocyt w jamce', 'Dojrzała komórka kostna'),
  (60, 150, 'Kanał Volkmanna', 'Poprzeczny — łączy kanały osteonów'),
  (pt(200, 150, 80, 65)[0], pt(200, 150, 80, 65)[1], 'Kanaliki kostne', 'Wypustki osteocytów — wymiana substancji'))


# ================= CZĘŚĆ C =================
# ---------------- ELEMENTY MORFOTYCZNE KRWI ----------------
def _erytro(x, y, r=22):
    return (f'<circle class="w" cx="{x}" cy="{y}" r="{r}"/>'
            + f'<circle class="l" style="fill:none;stroke-width:1.2;opacity:.6" cx="{x}" cy="{y}" r="{r * .5:.1f}"/>')

R('b-krazenie', 'Elementy morfotyczne krwi',
  'Erytrocyty, leukocyty i płytki krwi w rozmazie (proporcje uproszczone) — rysunek autorski IndexLab.',
  'Erytrocyty ssaków nie mają jądra, mają kształt dwuwklęsłego dysku i zawierają hemoglobinę (ok. 4,5–5 mln/mm³). Leukocyty mają jądro (ok. 4–10 tys./mm³): granulocyty (np. neutrofile z płatowatym jądrem), limfocyty, monocyty. Płytki krwi to fragmenty megakariocytów — krzepnięcie.',
  tlo()
  + z(0, 'cze', _erytro(80, 90), _erytro(140, 70), _erytro(110, 150), _erytro(60, 220), _erytro(170, 240), _erytro(330, 240), _erytro(360, 80))
  + z(1, 'fio', '<circle class="w" cx="250" cy="100" r="34"/>', '<g class="k-fio"><path class="p" style="opacity:.75" d="M228 96 c0 -16 16 -16 16 -4 c4 -14 20 -12 18 2 c12 -6 18 10 6 16 c-8 6 -14 -4 -20 2 c-8 6 -20 0 -20 -16Z"/></g>')
  + z(2, 'nie', '<circle class="w" cx="250" cy="210" r="26"/>', '<circle class="p" style="opacity:.75" cx="252" cy="210" r="20"/>')
  + z(3, 'zol', '<circle class="w" cx="140" cy="200" r="5"/>', '<circle class="w" cx="158" cy="190" r="4"/>', '<circle class="w" cx="300" cy="160" r="5"/>', '<circle class="w" cx="92" cy="262" r="4"/>')
  + tekst(250, 152, 'neutrofil', 'tx-m') + tekst(250, 254, 'limfocyt', 'tx-m'),
  (140, 70, 'Erytrocyt', 'Bez jądra, dwuwklęsły; transport O₂ i CO₂ (hemoglobina)'),
  (250, 100, 'Granulocyt obojętnochłonny', 'Leukocyt z płatowatym jądrem — fagocytoza bakterii'),
  (250, 210, 'Limfocyt', 'Duże okrągłe jądro; odporność swoista (limfocyty B i T)'),
  (300, 160, 'Płytki krwi', 'Bezjądrowe fragmenty megakariocytów — krzepnięcie krwi'))

# ---------------- TKANKI PRZEWODZĄCE ----------------
R('b-tkanki-roslinne', 'Tkanki przewodzące: drewno i łyko',
  'Przekrój podłużny naczynia, cewki i rurki sitowej z komórką przyrurkową — rysunek autorski IndexLab.',
  'Drewno (ksylem) przewodzi wodę z solami mineralnymi w górę; naczynia i cewki to martwe komórki o zdrewniałych, zgrubiałych ścianach. Łyko (floem) przewodzi asymilaty (głównie sacharozę) w obu kierunkach; rurki sitowe to żywe komórki bez jądra, sterowane przez komórki przyrurkowe.',
  tlo() + tekst(110, 22, 'drewno', 'tx-b') + tekst(290, 22, 'łyko', 'tx-b')
  + z(0, 'zie', '<path class="w" d="M70 36 L110 36 L110 280 L70 280Z"/>', *[f'<path class="l" style="stroke-width:3;fill:none" d="M70 {y} L110 {y + 8}"/>' for y in range(46, 270, 18)])
  + z(1, 'zie', '<path class="w" d="M126 50 L146 36 L146 150 L126 164Z"/>', '<path class="w" d="M126 170 L146 156 L146 270 L126 284Z"/>', *[f'<circle class="l" style="fill:none;stroke-width:1.2" cx="136" cy="{y}" r="3"/>' for y in (80, 110, 200, 230)])
  + z(2, 'pom', '<rect class="w" x="250" y="36" width="44" height="118"/>', '<rect class="w" x="250" y="160" width="44" height="120"/>')
  + z(3, 'pom', '<path class="l" style="stroke-width:4;stroke-dasharray:4 4" d="M250 157 L294 157"/>')
  + z(4, 'nie', '<rect class="w" x="298" y="50" width="16" height="90"/>', '<circle class="p" cx="306" cy="96" r="5"/>', '<rect class="w" x="298" y="174" width="16" height="90"/>', '<circle class="p" cx="306" cy="218" r="5"/>')
  + ar([(200, 260), (200, 80)], 'zie') + ar([(350, 100), (350, 230)], 'pom') + tekst(200, 280, 'woda', 'tx-m') + tekst(350, 250, 'cukry', 'tx-m'),
  (90, 130, 'Naczynie', 'Człony bez poprzecznych ścian, martwe — szybki przepływ wody'),
  (136, 100, 'Cewka', 'Wydłużona martwa komórka; woda przechodzi przez jamki'),
  (272, 100, 'Rurka sitowa', 'Żywa komórka bez jądra — transport asymilatów'),
  (272, 157, 'Płytka sitowa', 'Perforowana ściana poprzeczna między członami rurki'),
  (306, 96, 'Komórka przyrurkowa', 'Z jądrem — obsługuje metabolicznie rurkę sitową'))

# ---------------- UKŁAD POKARMOWY ----------------
R('b-odzywianie', 'Układ pokarmowy człowieka',
  'Odcinki przewodu pokarmowego i gruczoły trawienne (uproszczone) — rysunek autorski IndexLab.',
  'Trawienie zaczyna się w jamie ustnej (amylaza ślinowa), białek — w żołądku (pepsyna, HCl). Najważniejsze trawienie i wchłanianie zachodzi w jelicie cienkim (enzymy trzustki, żółć z wątroby emulguje tłuszcze, kosmki). Jelito grube wchłania wodę i elektrolity.',
  tlo()
  + z(0, 'neu', '<path class="l" style="stroke-width:6;fill:none" d="M200 30 L200 96"/>')
  + z(2, 'zol', '<path class="w" d="M118 110 C150 92 200 96 206 120 C214 150 180 170 150 160 C130 150 112 132 118 110Z"/>')
  + z(1, 'cze', '<path class="w" d="M200 98 C226 92 262 98 268 124 C274 154 246 170 226 158 C214 150 214 132 204 124Z"/>')
  + z(3, 'pom', '<path class="w" d="M210 172 C240 166 270 170 280 178 C270 186 240 186 214 182Z"/>')
  + z(5, 'cze', '<path class="l" style="stroke-width:14;fill:none;opacity:.85" d="M120 270 L120 190 C120 180 130 176 140 176 L270 176 C280 176 290 182 290 192 L290 270"/>')
  + z(4, 'pom', '<path class="l" style="stroke-width:7;fill:none" d="M228 162 C180 200 250 206 190 214 C140 220 250 232 170 238 C130 242 260 252 200 256"/>')
  + z(6, 'neu', '<path class="l" style="stroke-width:10;fill:none" d="M120 270 L150 284"/>'),
  (200, 60, 'Przełyk', 'Ruchy perystaltyczne przesuwają kęs do żołądka'),
  (240, 130, 'Żołądek', 'Pepsyna i HCl — trawienie białek'),
  (150, 130, 'Wątroba', 'Wytwarza żółć (emulgacja tłuszczów); magazyn glikogenu'),
  (250, 178, 'Trzustka', 'Sok trzustkowy: amylaza, lipaza, trypsyna'),
  (190, 214, 'Jelito cienkie', 'Główne trawienie i wchłanianie (kosmki jelitowe)'),
  (290, 230, 'Jelito grube', 'Wchłanianie wody; bakterie wytwarzają witaminę K'),
  (140, 280, 'Odbytnica', 'Gromadzenie i wydalanie kału'))

# ---------------- UKŁAD ODDECHOWY ----------------
R('b-oddychanie-czl', 'Układ oddechowy i mechanizm wdechu',
  'Drogi oddechowe, płuca i przepona; strzałki pokazują ruch klatki piersiowej przy wdechu — rysunek autorski IndexLab.',
  'Wdech jest czynny: przepona kurczy się i obniża, mięśnie międzyżebrowe zewnętrzne unoszą żebra — objętość klatki rośnie, ciśnienie w płucach spada poniżej atmosferycznego i powietrze napływa. Spokojny wydech jest bierny (rozkurcz mięśni). Wymiana gazów zachodzi w pęcherzykach płucnych na drodze dyfuzji.',
  tlo()
  + z(0, 'neu', '<path class="l" style="stroke-width:8;fill:none" d="M200 24 L200 110"/>', *[f'<path class="l" style="stroke-width:2;fill:none;opacity:.5" d="M193 {y} L207 {y}"/>' for y in range(40, 108, 10)])
  + z(1, 'neu', '<path class="l" style="stroke-width:5;fill:none" d="M200 110 C190 120 170 124 160 136 M200 110 C210 120 230 124 240 136"/>')
  + z(2, 'cze', '<path class="w" style="opacity:.8" d="M186 96 C140 90 96 140 96 210 C96 238 120 244 186 230Z"/>', '<path class="w" style="opacity:.8" d="M214 96 C260 90 304 140 304 210 C304 238 280 244 214 230Z"/>')
  + z(3, 'pom', '<path class="l" style="stroke-width:5;fill:none" d="M80 250 C140 226 260 226 320 250"/>')
  + z(4, 'nie', '<circle class="w" cx="140" cy="190" r="7"/>', '<circle class="w" cx="152" cy="196" r="7"/>', '<circle class="w" cx="146" cy="206" r="7"/>')
  + ar([(200, 244), (200, 278)], 'pom') + ar([(80, 170), (60, 150)], 'zie') + ar([(320, 170), (340, 150)], 'zie')
  + tekst(200, 294, 'wdech: przepona w dół, żebra w górę', 'tx-m'),
  (200, 60, 'Tchawica', 'Chrzęstne półpierścienie zapobiegają zapadaniu się'),
  (170, 128, 'Oskrzela', 'Rozgałęziają się w oskrzeliki'),
  (260, 180, 'Płuco', 'Prawe ma 3 płaty, lewe 2'),
  (200, 236, 'Przepona', 'Przy wdechu kurczy się i obniża'),
  (146, 196, 'Pęcherzyki płucne', 'Dyfuzja O₂ do krwi i CO₂ do pęcherzyków'))

# ---------------- UKŁAD MOCZOWY ----------------
R('b-wydalanie', 'Układ moczowy i nefron',
  'Narządy układu moczowego (lewa część) i budowa nefronu (prawa część) — rysunek autorski IndexLab.',
  'Nefron: w kłębuszku nerkowym zachodzi filtracja (mocz pierwotny, ok. 150–180 l/dobę); w kanalikach — resorpcja zwrotna wody, glukozy, jonów i sekrecja. Pętla Henlego tworzy gradient stężeń w rdzeniu nerki. Powstaje ok. 1,5 l moczu ostatecznego.',
  tlo()
  + z(0, 'cze', '<path class="w" d="M60 60 C30 70 30 130 60 140 C76 140 80 120 72 100 C80 80 76 60 60 60Z"/>', '<path class="w" d="M150 60 C180 70 180 130 150 140 C134 140 130 120 138 100 C130 80 134 60 150 60Z"/>')
  + z(1, 'zol', '<path class="l" style="stroke-width:3;fill:none" d="M72 104 C80 150 90 200 96 226 M138 104 C130 150 120 200 114 226"/>')
  + z(2, 'zol', '<path class="w" d="M84 224 C84 210 126 210 126 224 C126 250 114 262 105 262 C96 262 84 250 84 224Z"/>')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:3 4;fill:none" d="M200 20 L200 290"/>')
  + z(3, 'cze', '<circle class="w" cx="240" cy="60" r="16"/>', '<path class="l" style="stroke-width:1.4;fill:none" d="M232 52 c6 6 10 -6 16 2 c-8 4 -6 12 0 14 c-6 4 -14 -2 -16 -4"/>')
  + z(4, 'nie', '<path class="l" style="stroke-width:4;fill:none" d="M256 66 C280 70 264 92 290 96 C300 98 306 110 300 120"/>')
  + z(5, 'fio', '<path class="l" style="stroke-width:4;fill:none" d="M300 120 L300 260 C300 274 324 274 324 260 L324 130"/>')
  + z(6, 'nie', '<path class="l" style="stroke-width:4;fill:none" d="M324 130 C340 110 320 90 350 80"/>')
  + z(7, 'zol', '<path class="l" style="stroke-width:5;fill:none" d="M350 60 L370 60 L370 280"/>')
  + k('neu', tekst(312, 290, 'rdzeń', 'tx-m', 'end')),
  (52, 100, 'Nerka', 'Filtruje krew; ok. 1 mln nefronów'),
  (90, 170, 'Moczowód', 'Odprowadza mocz do pęcherza (perystaltyka)'),
  (105, 240, 'Pęcherz moczowy', 'Gromadzi mocz; dalej cewka moczowa'),
  (240, 60, 'Kłębuszek i torebka Bowmana', 'Filtracja osocza — mocz pierwotny'),
  (278, 84, 'Kanalik kręty I rzędu', 'Resorpcja glukozy, aminokwasów, jonów i wody'),
  (312, 200, 'Pętla Henlego', 'Zagęszczanie moczu — gradient osmotyczny rdzenia'),
  (338, 100, 'Kanalik kręty II rzędu', 'Regulowana resorpcja Na⁺ (aldosteron)'),
  (370, 180, 'Kanalik zbiorczy', 'Resorpcja wody zależna od ADH'))

# ---------------- OBIEG AZOTU ----------------
_nb = lambda i, kol, x, y, t, w=100: z(i, kol, f'<rect class="w" x="{x - w / 2}" y="{y - 18}" width="{w}" height="36" rx="10"/>') + tekst(x, y + 5, t, 'tx-b')
R('b-ekosystem', 'Obieg azotu w przyrodzie',
  'Formy azotu i procesy z udziałem bakterii — rysunek autorski IndexLab.',
  'Azot cząsteczkowy (N₂) wiążą bakterie (np. brodawkowe Rhizobium w symbiozie z bobowatymi, sinice). Destruenci rozkładają związki organiczne do NH₄⁺ (amonifikacja), bakterie nitryfikacyjne utleniają NH₄⁺ → NO₂⁻ → NO₃⁻, a denitryfikatory w warunkach beztlenowych redukują NO₃⁻ do N₂. Rośliny pobierają głównie NO₃⁻ i NH₄⁺.',
  tlo()
  + _nb(0, 'nie', 200, 40, 'N₂ w atmosferze', 150) + _nb(1, 'zie', 330, 150, 'białka roślin', 110)
  + _nb(2, 'pom', 200, 260, 'NH₄⁺', 90) + _nb(3, 'fio', 70, 150, 'NO₃⁻', 90)
  + ar([(240, 58), (320, 130)], 'zie') + ar([(310, 168), (240, 246)], 'neu') + ar([(156, 260), (90, 172)], 'pom')
  + ar([(78, 130), (150, 60)], 'cze') + ar([(116, 150), (270, 150)], 'zie') + ar([(196, 60), (196, 240)], 'zie')
  + tekst(296, 86, 'wiązanie', 'tx-m', 'start') + tekst(282, 224, 'amonifikacja', 'tx-m', 'start')
  + tekst(80, 222, 'nitryfikacja', 'tx-m') + tekst(80, 86, 'denitryfikacja', 'tx-m') + tekst(194, 142, 'pobieranie', 'tx-m'),
  (275, 22, 'N₂ atmosferyczny', 'Ok. 78% powietrza — niedostępny dla większości organizmów'),
  (385, 132, 'Związki organiczne', 'Białka i kwasy nukleinowe roślin i zwierząt'),
  (245, 242, 'Jony amonowe', 'Powstają w amonifikacji i wiązaniu azotu'),
  (115, 132, 'Azotany', 'Produkt nitryfikacji — główna forma pobierana przez rośliny'))

# ---------------- DRAPIEŻNIK–OFIARA ----------------
_ofX = lambda t: 50 + t * 3.3
R('b-populacje', 'Cykliczne zmiany liczebności drapieżnika i ofiary',
  'Wykres liczebności populacji ofiary i drapieżnika w czasie (model) — rysunek autorski IndexLab.',
  'Wzrost liczebności ofiar zwiększa bazę pokarmową drapieżników — ich liczebność rośnie z opóźnieniem. Więcej drapieżników zmniejsza liczebność ofiar, potem spada liczebność drapieżników. Szczyty drapieżnika przypadają po szczytach ofiary (np. zając bielak i ryś kanadyjski).',
  osie()
  + z(0, 'zie', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(lambda t: 1 + .8 * math.sin(t / 16), 0, 100, _ofX, lambda f: 262 - f * 110)}"/>')
  + z(1, 'cze', f'<path class="l" style="stroke-width:3;fill:none" d="{krzywa(lambda t: .9 + .45 * math.sin(t / 16 - 1.2), 0, 100, _ofX, lambda f: 262 - f * 110)}"/>')
  + tekst(_ofX(25), 52, 'ofiara', 'tx-m') + tekst(_ofX(44), 140, 'drapieżnik', 'tx-m'),
  (_ofX(16 * math.pi / 2), 262 - 1.8 * 110, 'Szczyt liczebności ofiar', 'Obfitość pokarmu dla drapieżników'),
  (_ofX(16 * (math.pi / 2 + 1.2)), 262 - 1.35 * 110, 'Szczyt liczebności drapieżników', 'Następuje z opóźnieniem po szczycie ofiar'))

# ---------------- SUKCESJA ----------------
def _drzewo(x, y, h, kol='zie'):
    return k('pom', f'<path class="l" style="stroke-width:3" d="M{x} {y} L{x} {y - h * .4}"/>') + k(kol, f'<ellipse class="w" cx="{x}" cy="{y - h * .65}" rx="{h * .28:.0f}" ry="{h * .35:.0f}"/>')

R('b-ekosystem', 'Sukcesja wtórna na porzuconym polu',
  'Kolejne stadia sukcesji ekologicznej od pola do lasu — rysunek autorski IndexLab.',
  'Sukcesja wtórna zachodzi na terenie z zachowaną glebą (porzucone pole, pogorzelisko) — przebiega szybciej niż pierwotna (np. na skale, wydmie). Kolejne stadia zmieniają warunki dla następnych; rośnie różnorodność i biomasa, aż do względnie stabilnego zbiorowiska końcowego (klimaksu).',
  tlo() + k('pom', '<rect class="w" x="10" y="240" width="380" height="20"/>')
  + z(0, 'zol', *[f'<path class="l" style="stroke-width:2" d="M{x} 240 L{x + 3} 224"/>' for x in range(20, 96, 8)])
  + z(1, 'zie', *[f'<ellipse class="w" cx="{x}" cy="226" rx="8" ry="14"/>' for x in (112, 130, 150, 168)])
  + '<g data-z="2">' + _drzewo(212, 240, 50, 'zie') + _drzewo(236, 240, 40, 'zie') + '</g>'
  + '<g data-z="3">' + _drzewo(300, 240, 110, 'zie') + _drzewo(340, 240, 130, 'zie') + _drzewo(372, 240, 100, 'zie') + '</g>'
  + ar([(20, 284), (380, 284)]) + tekst(56, 214, 'zioła', 'tx-m') + tekst(140, 200, 'krzewy', 'tx-m') + tekst(224, 174, 'drzewa pionierskie', 'tx-m') + tekst(336, 90, 'las (klimaks)', 'tx-m'),
  (56, 232, 'Rośliny jednoroczne i byliny', 'Szybko kolonizują odsłoniętą glebę'),
  (140, 226, 'Krzewy', 'Zacieniają glebę, zmieniają mikroklimat'),
  (224, 200, 'Drzewa pionierskie', 'Np. brzoza, sosna — światłożądne'),
  (340, 160, 'Las klimaksowy', 'Np. buk, dąb — stabilne zbiorowisko końcowe'))

# ---------------- CYKL PAPROCI ----------------
R('b-rozmnazanie-roslin', 'Cykl rozwojowy paproci',
  'Przemiana pokoleń u paproci: sporofit (2n) i przedrośle (n) — rysunek autorski IndexLab.',
  'U paproci dominuje sporofit (2n). W zarodniach na spodniej stronie liści zachodzi mejoza — powstają zarodniki (n). Z zarodnika wyrasta przedrośle (gametofit, n) z rodniami i plemniami. Plemniki płyną w wodzie do komórki jajowej; z zygoty (2n) rozwija się nowy sporofit.',
  tlo() + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4" d="M20 150 L380 150"/>') + tekst(30, 140, '2n', 'tx-b', 'start') + tekst(30, 170, 'n', 'tx-b', 'start')
  + z(0, 'zie', '<path class="l" style="stroke-width:3;fill:none" d="M90 130 C80 90 70 60 50 40 M90 130 C96 90 110 60 130 40 M90 130 L90 104"/>', *[f'<ellipse class="w" cx="{x}" cy="{y}" rx="9" ry="4"/>' for x, y in ((60, 54), (68, 70), (76, 88), (118, 54), (110, 70), (102, 88))], '<path class="l" style="stroke-width:3" d="M90 130 L90 140"/>')
  + z(1, 'pom', '<circle class="w" cx="220" cy="70" r="16"/>', *[f'<circle class="p" cx="{x}" cy="{y}" r="2.6"/>' for x, y in ((214, 64), (224, 64), (219, 74), (228, 76))])
  + z(2, 'pom', '<circle class="w" cx="330" cy="190" r="6"/>')
  + z(3, 'zie', '<path class="w" d="M200 250 C170 250 160 214 190 204 C196 214 204 214 210 204 C240 214 230 250 200 250Z"/>')
  + z(4, 'fio', '<circle class="w" cx="92" cy="212" r="10"/>')
  + ar([(110, 50), (198, 64)]) + tekst(160, 50, 'mejoza', 'tx-m') + ar([(240, 84), (322, 178)]) + ar([(318, 200), (238, 224)])
  + ar([(170, 228), (106, 214)]) + tekst(140, 250, 'zapłodnienie', 'tx-m') + ar([(90, 200), (90, 146)]),
  (90, 80, 'Sporofit (2n)', 'Dominujące pokolenie: liście, kłącze, korzenie'),
  (220, 70, 'Kupka zarodni', 'Na spodzie liścia; mejoza daje zarodniki (n)'),
  (330, 190, 'Zarodnik (n)', 'Rozprzestrzeniany przez wiatr; kiełkuje w przedrośle'),
  (200, 228, 'Przedrośle — gametofit (n)', 'Sercowata płytka z rodniami i plemniami'),
  (92, 212, 'Zygota (2n)', 'Powstaje po zapłodnieniu w obecności wody'))

# ---------------- BUDOWA GRZYBA ----------------
R('b-grzyby', 'Budowa grzyba kapeluszowego',
  'Owocnik i grzybnia grzyba podstawkowego — rysunek autorski IndexLab.',
  'Właściwym ciałem grzyba jest grzybnia (strzępki) w podłożu. Owocnik zbudowany jest ze ściśle splecionych strzępek. Na blaszkach (lub w rurkach) hymenoforu powstają podstawki z zarodnikami. Wiele grzybów tworzy mikoryzę z korzeniami drzew.',
  tlo() + k('pom', '<rect class="w" style="opacity:.5" x="0" y="190" width="400" height="110"/>')
  + z(0, 'pom', '<path class="w" d="M110 120 C110 50 290 50 290 120Z"/>')
  + z(1, 'nie', *[f'<path class="l" style="stroke-width:1.6" d="M{x} 120 L{x + (200 - x) * .1:.0f} 132"/>' for x in range(122, 282, 10)])
  + z(2, 'neu', '<path class="w" d="M188 124 L212 124 L216 192 L184 192Z"/>')
  + z(3, 'neu', '<path class="l" style="stroke-width:5;fill:none" d="M186 152 C196 158 206 158 214 152"/>')
  + z(4, 'zol', '<path class="l" style="stroke-width:1.4;fill:none" d="M200 192 C160 220 120 210 60 250 M200 192 C230 230 300 210 350 260 M180 200 C170 240 140 260 120 290 M220 200 C240 250 270 260 290 290 M100 222 C80 200 50 210 30 200"/>'),
  (200, 80, 'Kapelusz', 'Część owocnika ze ściśle splecionych strzępek'),
  (250, 126, 'Blaszki (hymenofor)', 'Pokryte podstawkami z zarodnikami'),
  (200, 176, 'Trzon', 'Unosi kapelusz nad podłoże'),
  (186, 152, 'Pierścień', 'Pozostałość osłonki młodego owocnika'),
  (300, 230, 'Grzybnia', 'Właściwe ciało grzyba — sieć strzępek w podłożu'))


# ================= CZĘŚĆ D =================
# ---------------- TASIEMIEC ----------------
R('b-bezkregowce', 'Budowa tasiemca uzbrojonego',
  'Skoleks, szyjka i proglotydy tasiemca (proporcje skrócone) — rysunek autorski IndexLab.',
  'Tasiemiec (płaziniec) jest pasożytem jelita człowieka (żywiciel ostateczny); żywicielem pośrednim jest świnia (wągier w mięśniach). Nie ma układu pokarmowego — pokarm wchłania całą powierzchnią ciała. Ciało to łańcuch członów (proglotydów); dojrzałe, wypełnione jajami, odrywają się z kałem. Jest obojnakiem.',
  tlo()
  + z(0, 'pom', '<circle class="w" cx="40" cy="150" r="14"/>', *[f'<circle class="l" style="fill:none;stroke-width:1.6" cx="{x}" cy="{y}" r="4"/>' for x, y in ((36, 142), (36, 158))], '<path class="l" style="stroke-width:1.4" d="M26 144 l-6 -2 M26 150 l-7 0 M26 156 l-6 2"/>')
  + z(1, 'pom', '<rect class="w" x="54" y="146" width="30" height="8"/>')
  + z(2, 'zol', *[f'<rect class="w" x="{84 + i * 16}" y="{150 - (4 + i * 1.2)}" width="16" height="{8 + i * 2.4}"/>' for i in range(8)])
  + z(3, 'fio', *[f'<rect class="w" x="{212 + i * 28}" y="{150 - (16 + i * 2)}" width="26" height="{32 + i * 4}" rx="2"/>' for i in range(4)], *[f'<circle class="l" style="fill:none;stroke-width:1.4" cx="{225 + i * 28}" cy="150" r="5"/>' for i in range(4)])
  + z(4, 'cze', '<rect class="w" x="330" y="120" width="40" height="64" rx="3"/>', *[f'<circle class="p" cx="{x}" cy="{y}" r="2.4"/>' for x in (338, 346, 354, 362) for y in (134, 146, 158, 170)])
  + tekst(40, 186, 'skoleks', 'tx-m') + tekst(350, 206, 'człon dojrzały', 'tx-m'),
  (40, 150, 'Skoleks (główka)', 'Przyssawki i haczyki — przyczepianie do ściany jelita'),
  (68, 150, 'Szyjka', 'Strefa wzrostu — powstają nowe człony'),
  (150, 130, 'Młode proglotydy', 'Rozwijają się narządy rozrodcze'),
  (254, 150, 'Człony obojnacze', 'Zawierają jądra i jajniki'),
  (350, 152, 'Człon dojrzały', 'Macica wypełniona jajami; odrywa się i wydostaje z kałem'))

# ---------------- PAJĄK ----------------
R('b-bezkregowce', 'Budowa zewnętrzna pająka',
  'Pająk w widoku od strony grzbietowej (uproszczony) — rysunek autorski IndexLab.',
  'Pajęczaki mają ciało podzielone na głowotułów i odwłok, 4 pary odnóży krocznych, nie mają czułków. Przed odnóżami leżą szczękoczułki (z gruczołem jadowym) i nogogłaszczki. Oddychają płucotchawkami i/lub tchawkami; na odwłoku znajdują się kądziołki przędne.',
  tlo()
  + z(2, 'neu', *[f'<path class="l" style="stroke-width:3;fill:none" d="M{200 + s * 18} {110 + i * 12} L{200 + s * (70 + i * 6)} {80 + i * 22} L{200 + s * (100 + i * 10)} {110 + i * 40}"/>' for i in range(4) for s in (-1, 1)])
  + z(0, 'pom', '<ellipse class="w" cx="200" cy="124" rx="30" ry="34"/>', *[f'<circle class="p" cx="{x}" cy="102" r="2.4"/>' for x in (192, 200, 208)])
  + z(1, 'fio', '<ellipse class="w" cx="200" cy="210" rx="42" ry="52"/>')
  + z(3, 'cze', '<path class="l" style="stroke-width:4;fill:none" d="M192 92 L188 76 M208 92 L212 76"/>')
  + z(4, 'zol', '<path class="l" style="stroke-width:3;fill:none" d="M184 98 C170 80 172 68 176 62 M216 98 C230 80 228 68 224 62"/>')
  + z(5, 'neu', '<circle class="w" cx="200" cy="266" r="5"/>'),
  (200, 136, 'Głowotułów', 'Oczy proste, odnóża; zrośnięte głowa i tułów'),
  (200, 210, 'Odwłok', 'Płucotchawki, gruczoły przędne, narządy rozrodcze'),
  (90, 210, 'Odnóża kroczne', 'Cztery pary — cecha pajęczaków'),
  (188, 76, 'Szczękoczułki', 'Z gruczołem jadowym — chwytanie i uśmiercanie ofiary'),
  (226, 66, 'Nogogłaszczki', 'Narządy dotyku; u samców narząd kopulacyjny'),
  (200, 278, 'Kądziołki przędne', 'Wytwarzają nić pajęczą'))

# ---------------- ŚLIMAK ----------------
R('b-bezkregowce', 'Budowa ślimaka winniczka',
  'Winniczek w widoku z boku — rysunek autorski IndexLab.',
  'Ciało mięczaka dzieli się na głowę, nogę i worek trzewiowy okryty płaszczem, który wytwarza muszlę. Winniczek oddycha płucem (jama płaszczowa), ma tarkę (radulę) do zeskrobywania pokarmu, jest obojnakiem. Oczy na końcach dłuższej pary czułków.',
  tlo()
  + z(2, 'pom', '<path class="w" d="M60 230 C60 206 100 200 160 204 L330 210 C350 212 350 232 330 234 L80 240 C66 240 60 236 60 230Z"/>')
  + z(0, 'zol', '<circle class="w" cx="220" cy="140" r="70"/>', '<path class="l" style="stroke-width:2;fill:none" d="M220 140 m0 -50 a50 50 0 1 1 -1 0 M220 140 m0 -30 a30 30 0 1 1 -1 0 M220 140 m0 -12 a12 12 0 1 1 -1 0"/>')
  + z(1, 'pom', '<path class="w" d="M64 210 C60 190 80 180 100 188 L110 206Z"/>')
  + z(3, 'neu', '<path class="l" style="stroke-width:3" d="M78 188 L56 132 M88 190 L84 150"/>', '<circle class="p" cx="56" cy="130" r="4"/>')
  + z(4, 'cze', '<circle class="w" cx="160" cy="196" r="6"/>'),
  (220, 120, 'Muszla', 'Wytwarzana przez płaszcz; skręcona'),
  (84, 198, 'Głowa', 'Z otworem gębowym i tarką (radulą)'),
  (220, 222, 'Noga', 'Umięśniona — pełzanie na warstwie śluzu'),
  (56, 130, 'Czułki z oczami', 'Dłuższa para ma oczy na końcach'),
  (160, 196, 'Otwór oddechowy', 'Prowadzi do jamy płaszczowej pełniącej funkcję płuca'))

# ---------------- RAK ----------------
R('b-bezkregowce', 'Budowa zewnętrzna raka rzecznego',
  'Skorupiak w widoku grzbietowym (uproszczony) — rysunek autorski IndexLab.',
  'Ciało skorupiaka: głowotułów okryty pancerzem (karapaksem) i odwłok zakończony wachlarzem ogonowym. Dwie pary czułków, 5 par odnóży krocznych (pierwsza z dużymi szczypcami). Oddycha skrzelami ukrytymi pod pancerzem; pancerz wysycony węglanem wapnia, okresowo zrzucany (linienie).',
  tlo()
  + z(3, 'neu', '<path class="l" style="stroke-width:1.6;fill:none" d="M180 66 C160 30 120 20 90 26 M220 66 C240 30 280 20 310 26 M190 66 L176 44 M210 66 L224 44"/>')
  + z(2, 'cze', '<path class="w" d="M184 84 C150 70 120 60 110 40 C104 30 128 26 132 38 C140 50 160 62 186 74Z"/>', '<path class="w" d="M216 84 C250 70 280 60 290 40 C296 30 272 26 268 38 C260 50 240 62 214 74Z"/>')
  + k('neu', *[f'<path class="l" style="stroke-width:2.4;fill:none" d="M{200 + s * 24} {100 + i * 16} L{200 + s * 60} {104 + i * 18}"/>' for i in range(4) for s in (-1, 1)])
  + z(0, 'cze', '<path class="w" d="M176 70 L224 70 C232 110 230 150 218 168 L182 168 C170 150 168 110 176 70Z"/>')
  + z(1, 'pom', *[f'<rect class="w" x="{184 + i}" y="{170 + i * 18}" width="{32 - 2 * i}" height="16" rx="4"/>' for i in range(5)])
  + z(4, 'pom', '<path class="w" d="M190 260 L176 290 L224 290 L210 260Z"/>'),
  (200, 120, 'Głowotułów', 'Okryty pancerzem; pod nim skrzela'),
  (200, 214, 'Odwłok', 'Człony z odnóżami pływnymi'),
  (120, 40, 'Szczypce', 'Pierwsza para odnóży krocznych — chwytanie, obrona'),
  (100, 26, 'Czułki', 'Dwie pary — narządy zmysłów'),
  (200, 278, 'Wachlarz ogonowy', 'Szybka ucieczka do tyłu'))

# ---------------- WORKI POWIETRZNE ----------------
R('b-kregowce', 'Płuca i worki powietrzne ptaka',
  'Układ oddechowy ptaka: płuca i worki powietrzne (uproszczone, widok z boku) — rysunek autorski IndexLab.',
  'Ptaki mają małe, nierozciągliwe płuca i worki powietrzne. Dzięki nim powietrze przepływa przez płuca jednokierunkowo zarówno przy wdechu, jak i przy wydechu (podwójne oddychanie) — wymiana gazów jest bardzo wydajna, co wspiera lot. Worki zmniejszają też gęstość ciała i odprowadzają ciepło.',
  tlo()
  + z(0, 'neu', '<path class="l" style="stroke-width:5;fill:none" d="M60 60 C100 60 140 80 170 110"/>')
  + z(1, 'cze', '<path class="w" d="M160 96 C200 84 250 90 260 110 C250 130 200 136 160 124Z"/>')
  + z(2, 'nie', '<ellipse class="w" style="opacity:.8" cx="250" cy="190" rx="70" ry="44"/>', '<ellipse class="w" style="opacity:.8" cx="310" cy="130" rx="36" ry="30"/>')
  + z(3, 'zie', '<ellipse class="w" style="opacity:.8" cx="140" cy="170" rx="44" ry="36"/>', '<ellipse class="w" style="opacity:.8" cx="120" cy="100" rx="22" ry="16"/>')
  + ar([(270, 100), (330, 100)], 'cze') + ar([(170, 140), (190, 116)], 'cze') + tekst(200, 270, 'powietrze płynie przez płuca w jednym kierunku', 'tx-m'),
  (90, 62, 'Tchawica', 'Doprowadza powietrze do płuc i worków'),
  (210, 110, 'Płuca', 'Sztywne, z kapilarami powietrznymi — przepływ jednokierunkowy'),
  (250, 190, 'Worki tylne', 'Przy wdechu napełniają się świeżym powietrzem'),
  (140, 170, 'Worki przednie', 'Gromadzą powietrze zużyte, które opuszcza je przy wydechu'))

# ---------------- PCR ----------------
_pcr = [(50, 230), (70, 40), (100, 40), (110, 180), (140, 180), (146, 110), (176, 110), (186, 40), (216, 40), (226, 180), (256, 180), (262, 110), (292, 110), (302, 40), (332, 40), (342, 180), (372, 180)]
R('b-techniki', 'Profil temperatur w cyklach PCR',
  'Zmiany temperatury w kolejnych cyklach reakcji PCR — rysunek autorski IndexLab.',
  'Cykl PCR: denaturacja (ok. 94–95°C — rozdzielenie nici), przyłączanie starterów (ok. 50–65°C), wydłużanie (72°C — termostabilna polimeraza Taq). Każdy cykl w przybliżeniu podwaja liczbę kopii fragmentu DNA — po n cyklach ok. 2ⁿ kopii.',
  osie('czas', 'temperatura (°C)')
  + k('neu', '<path class="l" style="stroke-width:3;fill:none" d="M' + ' L'.join(f'{x} {y}' for x, y in _pcr) + '"/>')
  + z(0, 'cze', '<path class="l" style="stroke-width:5" d="M70 40 L100 40 M186 40 L216 40 M302 40 L332 40"/>')
  + z(1, 'nie', '<path class="l" style="stroke-width:5" d="M110 180 L140 180 M226 180 L256 180 M342 180 L372 180"/>')
  + z(2, 'zie', '<path class="l" style="stroke-width:5" d="M146 110 L176 110 M262 110 L292 110"/>')
  + tekst(44, 44, '95', 'tx-m', 'end') + tekst(44, 114, '72', 'tx-m', 'end') + tekst(44, 184, '55', 'tx-m', 'end')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:3 4" d="M70 200 L70 250 M186 200 L186 250"/>') + tekst(128, 248, '1 cykl', 'tx-m'),
  (85, 40, 'Denaturacja', 'Ok. 95°C — pękają wiązania wodorowe, nici się rozdzielają'),
  (125, 180, 'Przyłączanie starterów', 'Ok. 55°C — startery wiążą się komplementarnie'),
  (161, 110, 'Wydłużanie (elongacja)', '72°C — polimeraza Taq syntetyzuje nowe nici'))

# ---------------- CRISPR ----------------
R('b-techniki', 'Edycja genomu metodą CRISPR-Cas9',
  'Kompleks Cas9 z sgRNA rozpoznający docelowy fragment DNA — rysunek autorski IndexLab.',
  'Nukleaza Cas9 kierowana jest przez RNA prowadzący (sgRNA), komplementarny do ok. 20 nukleotydów celu; obok celu musi leżeć krótka sekwencja PAM. Cas9 tnie obie nici DNA. Naprawa przez łączenie końców (NHEJ) często wyłącza gen; naprawa homologiczna z matrycą pozwala wprowadzić zamierzoną zmianę.',
  tlo()
  + z(0, 'pom', '<ellipse class="w" style="opacity:.75" cx="200" cy="140" rx="110" ry="70"/>')
  + k('neu', '<path class="l" style="stroke-width:4" d="M20 120 L380 120 M20 160 L380 160"/>')
  + z(1, 'fio', '<path class="l" style="stroke-width:4;fill:none" d="M140 144 L260 144 C280 144 290 180 270 200 C250 220 230 196 250 186"/>')
  + z(2, 'cze', '<rect class="w" x="266" y="112" width="30" height="16" rx="3"/>')
  + z(3, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M226 100 L234 116 L226 124 M226 180 L234 164 L226 156"/>')
  + tekst(200, 66, 'Cas9', 'tx-b'),
  (200, 90, 'Nukleaza Cas9', 'Enzym przecinający obie nici DNA'),
  (180, 144, 'sgRNA (RNA prowadzący)', 'Komplementarny do docelowej sekwencji — wskazuje miejsce cięcia'),
  (281, 112, 'Sekwencja PAM', 'Krótki motyw (np. NGG) wymagany do rozpoznania celu'),
  (234, 140, 'Miejsce cięcia', 'Dwuniciowe pęknięcie naprawiane przez komórkę'))

# ---------------- CIŚNIENIE I PRĘDKOŚĆ KRWI ----------------
_odc = [('aorta', 50), ('tętnice', 110), ('tętniczki', 170), ('naczynia włosowate', 230), ('żyłki', 290), ('żyły', 350)]
R('b-krazenie', 'Ciśnienie i prędkość krwi w naczyniach',
  'Zmiany ciśnienia, prędkości przepływu i łącznego przekroju w kolejnych naczyniach krążenia dużego — rysunek autorski IndexLab.',
  'Ciśnienie krwi spada wraz z oddalaniem się od serca, najsilniej w tętniczkach. Łączny przekrój naczyń włosowatych jest największy, dlatego prędkość przepływu jest w nich najmniejsza — sprzyja to wymianie substancji. W żyłach prędkość znów rośnie, a ciśnienie jest niskie (zastawki, pompa mięśniowa).',
  osie('', '')
  + z(0, 'cze', '<path class="l" style="stroke-width:3;fill:none" d="M50 50 L70 70 L80 40 L90 70 L100 44 L110 74 L130 80 L170 150 L230 210 L290 236 L370 246"/>')
  + z(1, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M50 70 C110 90 170 200 230 236 C290 200 330 150 370 130"/>')
  + z(2, 'zie', '<path class="w" style="opacity:.35" d="M50 260 C150 258 180 240 230 70 C280 240 310 258 370 260Z"/>')
  + ''.join(tekst(x + 10, 278, n, 'tx-m') for n, x in _odc if n not in ('naczynia włosowate', 'tętniczki')) + tekst(168, 278, 'tętniczki', 'tx-m') + tekst(250, 278, 'włosowate', 'tx-m')
  + tekst(120, 34, 'ciśnienie', 'tx-m') + tekst(330, 120, 'prędkość', 'tx-m') + tekst(270, 90, 'przekrój łączny', 'tx-m'),
  (110, 74, 'Ciśnienie krwi', 'Najwyższe w aorcie (skurczowe i rozkurczowe), maleje w kierunku żył'),
  (230, 236, 'Prędkość przepływu', 'Najmniejsza w naczyniach włosowatych'),
  (230, 110, 'Łączny przekrój naczyń', 'Największy w naczyniach włosowatych'))

# ---------------- REGULACJA GLUKOZY ----------------
R('b-hormony', 'Regulacja stężenia glukozy we krwi',
  'Antagonistyczne działanie insuliny i glukagonu (ujemne sprzężenie zwrotne) — rysunek autorski IndexLab.',
  'Po posiłku stężenie glukozy rośnie — komórki β wysp trzustki wydzielają insulinę: wzrasta pobieranie glukozy przez komórki i synteza glikogenu w wątrobie i mięśniach. Przy niskim stężeniu komórki α wydzielają glukagon: rozkład glikogenu w wątrobie i glukoneogeneza. Norma na czczo ok. 70–99 mg/dl.',
  tlo()
  + z(0, 'neu', '<rect class="w" x="140" y="126" width="120" height="48" rx="12"/>') + tekst(200, 146, 'glukoza we krwi', 'tx-b') + tekst(200, 164, '70–99 mg/dl', 'tx-m')
  + z(1, 'zol', '<ellipse class="w" cx="70" cy="60" rx="50" ry="24"/>', '<ellipse class="w" cx="70" cy="240" rx="50" ry="24"/>') + tekst(70, 64, 'trzustka β', 'tx-m') + tekst(70, 244, 'trzustka α', 'tx-m')
  + z(2, 'nie', '<rect class="w" x="262" y="36" width="132" height="48" rx="10"/>') + tekst(328, 56, 'insulina', 'tx-b') + tekst(328, 74, 'glukoza → glikogen', 'tx-m')
  + z(3, 'cze', '<rect class="w" x="262" y="216" width="132" height="48" rx="10"/>') + tekst(328, 236, 'glukagon', 'tx-b') + tekst(328, 254, 'glikogen → glukoza', 'tx-m')
  + ar([(160, 124), (100, 84)], 'nie') + tekst(100, 112, 'wzrost', 'tx-m') + ar([(122, 60), (266, 60)], 'nie') + ar([(325, 88), (250, 122)], 'nie')
  + ar([(160, 176), (100, 216)], 'cze') + tekst(100, 194, 'spadek', 'tx-m') + ar([(122, 240), (266, 240)], 'cze') + ar([(325, 212), (250, 178)], 'cze'),
  (258, 126, 'Stężenie glukozy', 'Wielkość regulowana; odchylenie uruchamia odpowiedź'),
  (116, 40, 'Wyspy trzustkowe', 'Komórki β — insulina; komórki α — glukagon'),
  (392, 36, 'Insulina', 'Obniża stężenie glukozy'),
  (392, 216, 'Glukagon', 'Podwyższa stężenie glukozy'))

# ---------------- KOSMEK JELITOWY ----------------
R('b-odzywianie', 'Budowa kosmka jelitowego',
  'Kosmek jelita cienkiego w przekroju podłużnym — rysunek autorski IndexLab.',
  'Kosmki i mikrokosmki ogromnie zwiększają powierzchnię wchłaniania. Monosacharydy i aminokwasy przechodzą do naczyń włosowatych krwionośnych (dalej żyłą wrotną do wątroby), a produkty trawienia tłuszczów — do naczynia chłonnego (chłonka).',
  tlo()
  + z(0, 'pom', '<path class="w" d="M120 280 L120 90 C120 20 280 20 280 90 L280 280Z"/>', *[f'<path class="l" style="stroke-width:1" d="M{x} 280 L{x} {90 if 130 < x < 270 else 120}"/>' for x in ()])
  + z(1, 'pom', *[f'<path class="l" style="stroke-width:1.4" d="M{200 + 80 * math.cos(math.radians(a)):.0f} {90 - 60 * math.sin(math.radians(a)):.0f} l{6 * math.cos(math.radians(a)):.1f} {-6 * math.sin(math.radians(a)):.1f}"/>' for a in range(0, 181, 10)])
  + z(2, 'cze', '<path class="l" style="stroke-width:3;fill:none" d="M150 280 L150 100 C150 60 250 60 250 100 L250 280"/>', '<path class="l" style="stroke-width:1.6;fill:none" d="M156 120 L244 130 M156 160 L244 170 M156 200 L244 210"/>')
  + z(3, 'zol', '<path class="l" style="stroke-width:6;fill:none" d="M200 280 L200 80"/>'),
  (200, 50, 'Nabłonek jednowarstwowy walcowaty', 'Komórki wchłaniające z mikrokosmkami'),
  (270, 40, 'Mikrokosmki', 'Rąbek szczoteczkowy — dalsze zwiększenie powierzchni'),
  (150, 240, 'Naczynia włosowate krwionośne', 'Wchłanianie cukrów prostych i aminokwasów'),
  (200, 180, 'Naczynie chłonne', 'Wchłanianie produktów trawienia tłuszczów'))
