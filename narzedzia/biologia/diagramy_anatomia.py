# Rysunki anatomiczne w stylu v2 (minimalistyczne, kolory z tokenów, klikalne struktury data-z).
# NOWE[tytuł] = dict(svg, znaczniki=[(x, y, x, y, nazwa, opis)]) — numer znacznika = data-z struktury.
import math
from styl_schematow import strzalka, tekst


def z(i, kolor, *el):
    return f'<g class="k-{kolor}" data-z="{i}">' + ''.join(el) + '</g>'


def k(kolor, *el):
    return f'<g class="k-{kolor}">' + ''.join(el) + '</g>'


def arc(cx, cy, r, a0, a1):
    a0r, a1r = math.radians(a0), math.radians(a1)
    x0, y0 = cx + r * math.cos(a0r), cy + r * math.sin(a0r)
    x1, y1 = cx + r * math.cos(a1r), cy + r * math.sin(a1r)
    big = 1 if abs(a1 - a0) > 180 else 0
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 1 {x1:.1f} {y1:.1f}'


def pt(cx, cy, r, a):
    return round(cx + r * math.cos(math.radians(a)), 1), round(cy + r * math.sin(math.radians(a)), 1)


def zn(*lst):
    return [(x, y, x, y, n, d) for x, y, n, d in lst]


NOWE = {}

# ---------- neuron ----------
_dendryty = ''.join(f'<path class="l" style="stroke-width:{w}" d="{d}"/>' for d, w in (
    ('M64 128 L34 100 L14 96', 3.2), ('M34 100 L28 78', 2.2), ('M60 166 L30 194 L12 198', 3.2), ('M30 194 L30 216', 2.2),
    ('M86 114 L82 70 L64 54', 3.2), ('M82 70 L98 48', 2.2), ('M88 188 L94 236 L80 256', 3.2), ('M94 236 L112 256', 2.2)))
_neuron = (
    z(0, 'fio', _dendryty)
    + z(6, 'neu', '<path class="l" style="stroke-width:3.2" d="M134 150 L336 150"/>')
    + z(1, 'fio', '<path class="w" d="M70 112 Q100 108 118 138 L120 162 Q106 192 80 190 Q52 186 50 150 Q50 118 70 112 Z"/>')
    + z(2, 'fio', '<circle class="p" style="opacity:.55" cx="80" cy="148" r="13"/>', '<circle class="c" cx="83" cy="145" r="3.5"/>')
    + z(3, 'fio', '<path class="w" d="M118 138 L140 146 L140 154 L120 162 Z"/>')
    + z(4, 'zol', *(f'<rect class="w" x="{x}" y="140" width="44" height="20" rx="10"/>' for x in (156, 208, 260)))
    + z(5, 'neu', '<rect x="200" y="136" width="8" height="28" style="fill:transparent"/>', '<path class="l" style="stroke-width:1.2" d="M204 134 L204 140 M204 160 L204 166"/>')
    + z(7, 'fio', '<path class="l" style="stroke-width:2.6" d="M336 150 L366 118 M336 150 L378 150 M336 150 L366 182"/>',
        *(f'<circle class="w" cx="{x}" cy="{y}" r="7"/>' for x, y in ((368, 116), (382, 150), (368, 184))))
)
NOWE['Budowa neuronu'] = dict(svg=_neuron, znaczniki=zn(
    (30, 98, 'Dendryt', 'przewodzi impulsy do ciała komórki'),
    (102, 170, 'Ciało komórki (perykarion)', 'zawiera jądro i większość organelli'),
    (78, 150, 'Jądro komórkowe', 'zawiera DNA neuronu'),
    (130, 150, 'Wzgórek aksonu', 'tu powstaje potencjał czynnościowy'),
    (230, 150, 'Osłonka mielinowa', 'izoluje akson, przyspiesza przewodzenie'),
    (204, 150, 'Przewężenie Ranviera', 'przewodzenie skokowe'),
    (320, 150, 'Akson (neuryt)', 'przewodzi impulsy od ciała komórki'),
    (382, 150, 'Zakończenie aksonu (kolbka synaptyczna)', 'uwalnianie neuroprzekaźnika')))

# ---------- synapsa ----------
_ves = [(160, 112), (196, 100), (232, 118), (178, 142), (216, 146)]
_syn = (
    z(0, 'fio', '<path class="w" d="M170 6 L170 58 Q100 68 100 128 Q100 174 200 178 Q300 174 300 128 Q300 68 230 58 L230 6 Z"/>')
    + z(5, 'neu', '<rect x="60" y="181" width="280" height="32" style="fill:transparent"/>')
    + k('nie', '<rect class="w" x="40" y="216" width="320" height="80" rx="14" style="stroke:none"/>')
    + z(7, 'nie', '<path class="l" style="stroke-width:4" d="M44 216 L356 216"/>')
    + z(2, 'pom', '<g transform="rotate(25 258 88)"><ellipse class="w" cx="258" cy="88" rx="24" ry="11"/><path class="l" style="stroke-width:1.2" d="M240 88 l5 -7 l5 14 l5 -14 l5 14 l5 -14 l5 14 l5 -7"/></g>')
    + z(1, 'fio', *(f'<circle class="w" cx="{x}" cy="{y}" r="10"/>' + ''.join(f'<circle class="p" cx="{x + dx}" cy="{y + dy}" r="1.6"/>' for dx, dy in ((-3, -2), (3, -1), (0, 3))) for x, y in _ves))
    + z(3, 'zie', *(f'<rect class="w" x="{x - 7}" y="170" width="5" height="15" rx="1.5"/><rect class="w" x="{x + 2}" y="170" width="5" height="15" rx="1.5"/>' for x in (138, 262)))
    + k('zie', *(f'<circle class="p" cx="{x}" cy="{y}" r="2.2"/>' for x, y in ((130, 196), (138, 202), (272, 198), (264, 204))))
    + z(4, 'fio', '<path class="w" d="M184 176 Q200 192 216 176"/>', *(f'<circle class="p" cx="{x}" cy="{y}" r="2.2"/>' for x, y in ((192, 192), (204, 197), (198, 205), (212, 190), (186, 204), (208, 207))))
    + z(6, 'zie', *(f'<path class="l" style="stroke-width:3" d="M{x - 6} 208 L{x - 6} 216 L{x + 6} 216 L{x + 6} 208"/>' for x in (176, 204, 232)))
)
NOWE['Synapsa chemiczna'] = dict(svg=_syn, znaczniki=zn(
    (130, 80, 'Kolbka presynaptyczna', 'zakończenie aksonu'),
    (160, 112, 'Pęcherzyk synaptyczny', 'zawiera neuroprzekaźnik'),
    (258, 88, 'Mitochondrium', 'dostarcza ATP do uwalniania przekaźnika'),
    (262, 177, 'Kanał wapniowy', 'napływ Ca²⁺ uruchamia egzocytozę'),
    (200, 198, 'Neuroprzekaźnik', 'np. acetylocholina'),
    (90, 197, 'Szczelina synaptyczna', 'przestrzeń między błonami, przez którą dyfunduje przekaźnik'),
    (232, 212, 'Receptor błony postsynaptycznej', 'wiąże neuroprzekaźnik, otwiera kanały jonowe'),
    (310, 216, 'Błona postsynaptyczna', 'zawiera receptory dla neuroprzekaźnika')))

# ---------- oko (przekrój poziomy, światło z lewej) ----------
C = (232, 150)
_oko = (
    z(11, 'zol', '<path class="l" style="stroke-width:22" d="M318 186 L398 206"/>', '<path class="l" style="stroke:var(--kk);stroke-width:16" d="M318 186 L398 206"/>')
    + z(5, 'neu', f'<circle class="c" cx="{C[0]}" cy="{C[1]}" r="92"/>')
    + z(8, 'neu', f'<path class="l" style="stroke-width:5;stroke:var(--text-2)" d="{arc(*C, 106, -142, 142)}"/>')
    + z(7, 'pom', f'<path class="l" style="stroke-width:4.5" d="{arc(*C, 100, -138, 138)}"/>')
    + z(6, 'fio', f'<path class="l" style="stroke-width:4.5" d="{arc(*C, 95, -132, 15)}"/>', f'<path class="l" style="stroke-width:4.5" d="{arc(*C, 95, 27, 132)}"/>')
    + z(9, 'zol', f'<circle class="p" cx="{pt(*C, 95, -4)[0]}" cy="{pt(*C, 95, -4)[1]}" r="5.5"/>')
    + z(10, 'fio', f'<circle class="w" cx="{pt(*C, 95, 21)[0]}" cy="{pt(*C, 95, 21)[1]}" r="6.5"/>')
    + z(0, 'nie', f'<path class="l" style="stroke-width:3" d="M{pt(*C, 106, -142)[0]} {pt(*C, 106, -142)[1]} Q96 150 {pt(*C, 106, 142)[0]} {pt(*C, 106, 142)[1]}"/>')
    + k('neu', '<path class="l" style="stroke-width:.9;opacity:.6" d="M160 92 L172 118 M160 208 L172 182"/>')
    + z(4, 'pom', '<path class="w" d="M150 84 L168 92 L156 100 Z"/>', '<path class="w" d="M150 216 L168 208 L156 200 Z"/>')
    + z(1, 'zie', '<path class="l" style="stroke-width:5" d="M152 98 L152 133 M152 167 L152 202"/>')
    + z(2, 'neu', '<rect x="144" y="135" width="14" height="30" style="fill:transparent"/>')
    + z(3, 'nie', '<ellipse class="w" cx="172" cy="150" rx="13" ry="33"/>')
    + k('zol', f'<path class="l" style="stroke-width:1.2;stroke-dasharray:4 3" d="M20 128 L172 140 L{pt(*C, 93, -4)[0]} {pt(*C, 93, -4)[1]} M20 172 L172 160 L{pt(*C, 93, -4)[0]} {pt(*C, 93, -4)[1]}"/>')
    + tekst(20, 118, 'światło', 'tx-m', 'start')
)
NOWE['Budowa oka'] = dict(svg=_oko, znaczniki=zn(
    (106, 150, 'Rogówka', 'przezroczysta, załamuje światło'),
    (152, 112, 'Tęczówka', 'reguluje ilość światła'),
    (151, 150, 'Źrenica', 'otwór w tęczówce'),
    (176, 176, 'Soczewka', 'akomodacja — ostre widzenie'),
    (158, 90, 'Ciało rzęskowe', 'zmienia kształt soczewki'),
    (250, 200, 'Ciało szkliste', 'galaretowata masa wypełniająca gałkę oczną'),
    (*pt(*C, 95, -60), 'Siatkówka', 'fotoreceptory: pręciki i czopki'),
    (*pt(*C, 100, -88), 'Naczyniówka', 'odżywia siatkówkę'),
    (*pt(*C, 106, -116), 'Twardówka', 'ochrona i nadanie kształtu'),
    (*pt(*C, 95, -4), 'Plamka żółta', 'najwięcej czopków — najostrzejsze widzenie'),
    (*pt(*C, 95, 21), 'Tarcza nerwu wzrokowego (plamka ślepa)', 'brak fotoreceptorów'),
    (372, 199, 'Nerw wzrokowy', 'przewodzi impulsy do mózgu')))


# ---------- nefron ----------
def wezyk(x0, y0, x1, y1, n=4, a=9):
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    return f'M{x0} {y0} ' + ' '.join(f'q{dx / 2 - dy / 2 * 0:.1f} {dy / 2 + (-1) ** i * a:.1f} {dx:.1f} {dy:.1f}' for i in range(n))


_nef = (
    k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:5 4;opacity:.6" d="M4 150 L300 150"/>')
    + tekst(296, 142, 'kora', 'tx-m', 'end') + tekst(296, 168, 'rdzeń', 'tx-m', 'end')
    + z(7, 'neu', '<path class="l" style="stroke-width:16" d="M330 14 L330 292"/>', '<path class="l" style="stroke:var(--kk);stroke-width:11" d="M330 14 L330 292"/>')
    + z(4, 'zie', f'<path class="l" style="stroke-width:8" d="{wezyk(112, 74, 182, 96)}"/>')
    + z(5, 'nie', '<path class="l" style="stroke-width:8" d="M182 96 L182 252 Q182 270 196 270 Q210 270 210 252 L210 112"/>')
    + z(6, 'pom', f'<path class="l" style="stroke-width:8" d="{wezyk(210, 112, 322, 90)}"/>')
    + z(1, 'zol', '<circle class="w" cx="80" cy="72" r="34"/>', '<circle class="c" cx="80" cy="72" r="26"/>')
    + z(2, 'cze', '<path class="l" style="stroke-width:7" d="M4 58 L56 66"/>')
    + z(3, 'cze', '<path class="l" style="stroke-width:4.5" d="M56 80 L4 92"/>')
    + z(0, 'cze', '<path class="l" style="stroke-width:2.2" d="M56 66 C70 46 96 46 98 62 C100 78 70 74 74 86 C78 98 100 96 96 84 C92 70 66 92 56 80"/>')
)
NOWE['Budowa nefronu'] = dict(svg=_nef, znaczniki=zn(
    (82, 64, 'Kłębuszek nerkowy', 'sieć naczyń włosowatych — filtracja'),
    (80, 40, 'Torebka Bowmana', 'zbiera przesącz (mocz pierwotny)'),
    (24, 61, 'Tętniczka doprowadzająca', 'doprowadza krew do kłębuszka'),
    (24, 88, 'Tętniczka odprowadzająca', 'węższa — utrzymuje wysokie ciśnienie w kłębuszku'),
    (146, 86, 'Kanalik kręty I rzędu', 'resorpcja glukozy, aminokwasów, jonów i wody'),
    (182, 210, 'Pętla Henlego', 'zagęszczanie moczu'),
    (266, 100, 'Kanalik kręty II rzędu', 'sekrecja i resorpcja jonów (aldosteron)'),
    (330, 220, 'Kanalik zbiorczy', 'resorpcja wody pod wpływem ADH')))

# ---------- kosmek jelitowy ----------
def obrys(r_off):
    """Kontur kosmka: boki pionowe, zaokrąglony wierzchołek; r_off — odsunięcie do środka."""
    L, R, top_c, rr = 92 + r_off, 308 - r_off, 118, 108 - r_off
    return f'M{L} 292 L{L} {top_c} A{rr} {rr} 0 0 1 {R} {top_c} L{R} 292'


_mv = ''
for i in range(0, 46):
    t = i / 45
    if t < 0.3:
        x, y, nx, ny = 92, 292 - (292 - 118) * t / 0.3, -1, 0
    elif t < 0.7:
        a = math.pi + math.pi * (t - 0.3) / 0.4
        x, y, nx, ny = 200 + 108 * math.cos(a), 118 + 108 * math.sin(a), math.cos(a), math.sin(a)
    else:
        x, y, nx, ny = 308, 118 + (292 - 118) * (t - 0.7) / 0.3, 1, 0
    _mv += f'M{x:.1f} {y:.1f} l{nx * 6:.1f} {ny * 6:.1f} '
_kos = (
    z(1, 'pom', f'<path class="l" style="stroke-width:1.4" d="{_mv}"/>')
    + z(0, 'pom', f'<path class="w" d="{obrys(0)}"/>')
    + k('neu', f'<path class="c" style="stroke:var(--k);stroke-width:1" d="{obrys(20)}"/>')
    + k('pom', *(f'<ellipse class="p" style="opacity:.5" cx="{x}" cy="{y}" rx="3" ry="4.5"/>' for x, y in ((102, 270), (102, 236), (102, 160), (102, 130), (298, 260), (298, 220), (298, 170), (298, 130), (200, 20), (150, 36), (250, 36))))
    + z(2, 'neu', '<ellipse class="w" style="fill:var(--surface)" cx="102" cy="198" rx="8" ry="15"/>', *(f'<circle class="p" style="opacity:.45" cx="{102 + dx}" cy="{198 + dy}" r="1.4"/>' for dx, dy in ((-2, -6), (2, -2), (-1, 3), (2, 7))))
    + z(3, 'cze', '<path class="l" style="stroke-width:1.8" d="M150 250 Q200 240 250 250 M150 200 Q200 190 250 200 M150 150 Q200 140 250 150 M150 112 Q200 60 250 112"/>')
    + z(5, 'cze', '<path class="l" style="stroke-width:6" d="M150 292 L150 112"/>')
    + z(6, 'nie', '<path class="l" style="stroke-width:6" d="M250 112 L250 292"/>')
    + z(4, 'zol', '<path class="l" style="stroke-width:14" d="M200 292 L200 98"/>', '<path class="l" style="stroke:var(--kk);stroke-width:9" d="M200 292 L200 98"/>')
)
NOWE['Kosmek jelitowy'] = dict(svg=_kos, znaczniki=zn(
    (100, 140, 'Nabłonek jednowarstwowy walcowaty', 'wchłanianie'),
    (86, 250, 'Mikrokosmki (rąbek szczoteczkowy)', 'zwiększają powierzchnię wchłaniania'),
    (102, 198, 'Komórka kubkowa', 'wydziela śluz'),
    (176, 194, 'Sieć naczyń włosowatych', 'wchłanianie cukrów i aminokwasów'),
    (200, 230, 'Naczynie chłonne (limfatyczne)', 'wchłanianie tłuszczów'),
    (150, 270, 'Tętniczka', 'doprowadza krew do kosmka'),
    (250, 270, 'Żyłka', 'krew płynie do żyły wrotnej wątroby')))

# ---------- pęcherzyk płucny ----------
A = (200, 158)
_kap = arc(*A, 113, -25, 115)
_pec = (
    z(0, 'neu', '<path class="l" style="stroke-width:26" d="M22 14 L138 92"/>', '<path class="l" style="stroke:var(--kk);stroke-width:19" d="M22 14 L138 92"/>')
    + z(1, 'nie', f'<circle class="w" cx="{A[0]}" cy="{A[1]}" r="96"/>')
    + z(2, 'neu', f'<circle class="c" cx="{A[0]}" cy="{A[1]}" r="89"/>')
    + z(3, 'cze', f'<path class="l" style="stroke-width:26" d="{_kap}"/>', f'<path class="l" style="stroke:var(--kk);stroke-width:20" d="{_kap}"/>')
    + z(4, 'cze', *(f'<ellipse class="p" transform="rotate({a + 90} {pt(*A, 113, a)[0]} {pt(*A, 113, a)[1]})" cx="{pt(*A, 113, a)[0]}" cy="{pt(*A, 113, a)[1]}" rx="7" ry="4"/>' for a in (5, 40, 75)))
    + z(5, 'zie', strzalka([(212, 170), (262, 214)], 'zie', 3))
)
NOWE['Pęcherzyk płucny i naczynie włosowate'] = dict(svg=_pec, znaczniki=zn(
    (60, 40, 'Oskrzelik', 'doprowadza powietrze'),
    (*pt(*A, 92.5, -100), 'Ściana pęcherzyka', 'nabłonek jednowarstwowy płaski — krótka droga dyfuzji'),
    (176, 140, 'Światło pęcherzyka', 'powietrze bogate w O₂'),
    (*pt(*A, 113, 95), 'Naczynie włosowate', 'ściana z jednej warstwy komórek'),
    (*pt(*A, 113, 40), 'Erytrocyt', 'transportuje tlen związany z hemoglobiną'),
    (237, 192, 'Kierunek dyfuzji tlenu', 'z pęcherzyka do krwi')))
