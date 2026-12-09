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


# =================== porcja 2 ===================
def nawias(x0, x1, y, dol=True):
    s = 6 if dol else -6
    return f'<path class="l" style="stroke-width:1.8" d="M{x0} {y - s} L{x0} {y} L{x1} {y} L{x1} {y - s}"/>'


# ---------- sarkomer ----------
_akt = ''.join(f'<path class="l" style="stroke-width:2.4" d="M40 {y} L172 {y} M360 {y} L228 {y}"/>' for y in (48, 96, 144, 192))
_mio = ''
for y in (72, 120, 168):
    _mio += f'<path class="l" style="stroke-width:7" d="M110 {y} L290 {y}"/>'
    for x in range(116, 186, 10):
        _mio += f'<path class="l" style="stroke-width:1.6" d="M{x} {y - 3} l-5 -9 M{x} {y + 3} l-5 9"/>'
    for x in range(224, 290, 10):
        _mio += f'<path class="l" style="stroke-width:1.6" d="M{x} {y - 3} l5 -9 M{x} {y + 3} l5 9"/>'
_zig = lambda x: f'M{x} 34 ' + ' '.join(f'L{x + (6 if i % 2 else -6)} {34 + 10 * (i + 1)}' for i in range(17))
_sar = (
    z(1, 'zie', _akt)
    + z(2, 'fio', _mio)
    + z(0, 'neu', f'<path class="l" style="stroke-width:3" d="{_zig(40)}"/><path class="l" style="stroke-width:3" d="{_zig(360)}"/>')
    + z(3, 'neu', '<path class="l" style="stroke-width:2.2;stroke-dasharray:5 3" d="M200 34 L200 206"/>')
    + z(6, 'neu', nawias(170, 230, 20, False))
    + z(4, 'neu', nawias(110, 290, 222))
    + z(5, 'neu', nawias(290, 360, 222), nawias(40, 110, 222))
)
NOWE['Budowa sarkomeru'] = dict(viewBox='0 0 400 240', svg=_sar, znaczniki=zn(
    (40, 60, 'Linia Z', 'granica sarkomeru, zakotwiczenie aktyny'),
    (76, 96, 'Filament aktynowy (cienki)', 'w skurczu wsuwa się między filamenty miozyny'),
    (140, 120, 'Filament miozynowy (gruby)', 'główki miozyny tworzą mostki poprzeczne'),
    (200, 144, 'Linia M', 'środek sarkomeru'),
    (200, 222, 'Prążek A (anizotropowy)', 'długość filamentów miozyny — nie zmienia się przy skurczu'),
    (325, 222, 'Prążek I (izotropowy)', 'tylko aktyna — skraca się przy skurczu'),
    (200, 20, 'Strefa H', 'tylko miozyna — zanika przy pełnym skurczu')))

# ---------- staw ----------
H = (200, 130)
_staw = (
    z(4, 'zol', '<path class="w" style="stroke:none" d="M150 50 C96 80 96 230 128 248 L272 248 C304 230 304 80 250 50 Z"/>')
    + z(1, 'neu', '<path class="w" style="fill:var(--sch-neu-s)" d="M131 170 A80 80 0 0 0 269 170 L284 174 L270 300 L130 300 L116 174 Z"/>')
    + z(0, 'neu', '<path class="w" style="fill:var(--sch-neu-s)" d="M168 -2 L168 82 A58 58 0 1 0 232 82 L232 -2"/>')
    + z(2, 'nie', f'<path class="l" style="stroke-width:6" d="{arc(*H, 61, 160, 20).replace("0 0 1", "0 0 0")}"/>',
        f'<path class="l" style="stroke-width:6" d="{arc(*H, 77, 150, 30).replace("0 0 1", "0 0 0")}"/>')
    + z(3, 'pom', '<path class="l" style="stroke-width:3" d="M150 50 C96 80 96 230 128 248 M250 50 C304 80 304 230 272 248"/>')
    + z(5, 'zie', '<path class="l" style="stroke-width:6" d="M122 36 C68 100 70 212 112 270"/>')
)
NOWE['Budowa stawu'] = dict(svg=_staw, znaczniki=zn(
    (200, 112, 'Głowa stawowa', 'wypukła powierzchnia kości'),
    (200, 262, 'Panewka stawowa', 'wklęsła powierzchnia kości, w którą wchodzi głowa'),
    (*pt(*H, 61, 90), 'Chrząstka stawowa', 'zmniejsza tarcie, amortyzuje'),
    (300, 150, 'Torebka stawowa', 'zamyka jamę stawową'),
    (*pt(*H, 69, 40), 'Jama stawowa z mazią', 'maź zmniejsza tarcie'),
    (76, 150, 'Więzadło', 'wzmacnia staw')))

# ---------- przekroje naczyń ----------
_nacz = (
    k('neu', '<circle class="w" style="fill:var(--sch-neu-s)" cx="78" cy="100" r="60"/>')
    + z(0, 'cze', '<circle class="w" cx="78" cy="100" r="53"/>', '<circle class="l" style="stroke-width:.8;opacity:.5;stroke-dasharray:3 4" cx="78" cy="100" r="42"/>')
    + z(1, 'neu', '<circle class="c" style="stroke:var(--sch-cze);stroke-width:2" cx="78" cy="100" r="28"/>')
    + z(3, 'nie', '<path class="w" d="M162 100 C162 52 205 44 236 46 C278 48 304 64 302 100 C300 140 270 154 232 154 C196 154 162 146 162 100 Z"/>')
    + z(2, 'neu', '<path class="c" style="stroke:var(--sch-nie);stroke-width:1.4" d="M171 100 C171 60 207 54 236 55 C272 57 293 70 292 100 C291 134 266 145 232 145 C200 145 171 138 171 100 Z"/>')
    + z(4, 'cze', '<circle class="l" style="stroke-width:2" cx="352" cy="100" r="17"/>', '<ellipse class="p" style="opacity:.6" cx="352" cy="84" rx="5" ry="2.4"/>')
    + k('cze', '<ellipse class="w" cx="352" cy="102" rx="9" ry="6"/>')
    + tekst(78, 190, 'tętnica', 'tx-m') + tekst(232, 190, 'żyła', 'tx-m') + tekst(352, 190, 'n. włosowate', 'tx-m')
)
NOWE['Przekroje naczyń krwionośnych'] = dict(viewBox='0 0 400 205', svg=_nacz, znaczniki=zn(
    (78, 59, 'Gruba warstwa mięśniowa tętnicy', 'wytrzymuje wysokie ciśnienie'),
    (78, 100, 'Wąskie światło tętnicy', 'krew płynie pod wysokim ciśnieniem'),
    (232, 100, 'Szerokie światło żyły', 'niskie ciśnienie, zastawki zapobiegają cofaniu'),
    (232, 50, 'Cienka ściana żyły', 'mało tkanki mięśniowej'),
    (352, 83, 'Ściana z jednej warstwy śródbłonka', 'wymiana substancji z tkankami')))

# ---------- przeciwciało ----------
_hc = 'M190 284 L190 162 L122 72 M210 284 L210 162 L278 72'
_lc = 'M166 170 L104 90 M234 170 L296 90'
_prz = (
    z(5, 'cze', '<path class="w" d="M70 46 C70 26 96 16 112 24 C122 30 118 44 110 50 L118 58 C126 64 118 76 104 72 C88 70 70 64 70 46 Z"/>')
    + z(0, 'nie', f'<path class="l" style="stroke-width:15" d="{_hc}"/>', f'<path class="l" style="stroke:var(--kk);stroke-width:10" d="{_hc}"/>')
    + z(1, 'zol', f'<path class="l" style="stroke-width:13" d="{_lc}"/>', f'<path class="l" style="stroke:var(--kk);stroke-width:8" d="{_lc}"/>')
    + z(2, 'fio', *(f'<path class="l" style="stroke-width:{w}" d="{d}"/>' for d, w in (('M136 90 L122 72', 15), ('M118 108 L104 90', 13), ('M264 90 L278 72', 15), ('M282 108 L296 90', 13))))
    + z(4, 'neu', '<rect x="178" y="200" width="44" height="88" rx="8" style="fill:transparent;stroke:var(--text-2);stroke-width:1.2;stroke-dasharray:4 3"/>')
    + z(3, 'pom', '<path class="l" style="stroke-width:3" d="M196 176 L204 176 M196 190 L204 190 M172 146 L180 140 M228 146 L220 140"/>')
)
NOWE['Budowa przeciwciała'] = dict(svg=_prz, znaczniki=zn(
    (160, 120, 'Łańcuch ciężki', 'dwa jednakowe łańcuchy ciężkie tworzą trzon i część ramion'),
    (128, 140, 'Łańcuch lekki', 'dwa jednakowe łańcuchy lekkie w ramionach'),
    (282, 80, 'Miejsce wiązania antygenu', 'część zmienna — inna w każdym przeciwciele'),
    (200, 183, 'Mostki disiarczkowe', 'łączą łańcuchy'),
    (200, 260, 'Część stała', 'wspólna dla przeciwciał danej klasy'),
    (88, 44, 'Antygen', 'cząsteczka rozpoznawana przez przeciwciało')))

# ---------- plemnik ----------
_ogon = 'M200 80 ' + ' '.join(f'Q{212 + 25 * i} {80 + (14 if i % 2 == 0 else -14)} {225 + 25 * i} 80' for i in range(7))
_ple = (
    z(5, 'neu', f'<path class="l" style="stroke-width:3" d="{_ogon}"/>')
    + z(2, 'nie', '<ellipse class="w" cx="80" cy="80" rx="44" ry="29"/>')
    + z(1, 'fio', '<ellipse class="p" style="opacity:.5" cx="88" cy="80" rx="28" ry="18"/>')
    + z(0, 'zol', '<path class="w" d="M86 52 C50 50 34 66 36 80 C34 94 50 110 86 108 C64 100 56 90 56 80 C56 70 64 60 86 52 Z"/>')
    + z(3, 'neu', '<rect class="w" x="123" y="73" width="12" height="14" rx="3"/>')
    + z(4, 'pom', '<rect class="w" x="135" y="71" width="66" height="18" rx="8"/>', '<path class="l" style="stroke-width:1.3" d="' + ''.join(f'M{x} 72 l-6 16 ' for x in range(146, 200, 8)) + '"/>')
)
NOWE['Budowa plemnika'] = dict(viewBox='0 0 400 160', svg=_ple, znaczniki=zn(
    (46, 80, 'Akrosom', 'enzymy rozpuszczające osłonki komórki jajowej'),
    (92, 80, 'Jądro', 'haploidalny materiał genetyczny'),
    (98, 104, 'Główka', 'zawiera jądro i akrosom'),
    (129, 80, 'Szyjka', 'centriola'),
    (168, 80, 'Wstawka', 'mitochondria — energia do ruchu'),
    (300, 80, 'Witka (ogonek)', 'ruch')))

# ---------- skóra ----------
_ep = 'M0 26 L400 26 L400 56 ' + ' '.join(f'Q{400 - 25 * i - 12.5} {66 if i % 2 else 46} {400 - 25 * (i + 1)} 56' for i in range(16)) + ' Z'
_tl = ''.join(f'<circle class="w" cx="{x}" cy="{y}" r="12"/>' for y in (218, 242, 266, 290) for x in range(14 + (12 if y % 48 else 0), 400, 26) if math.hypot(x - 80, y - 248) > 34 and math.hypot(x - 300, y - 188) > 30)
_pot = 'M300 26 L300 150 ' + ' '.join(f'a8 8 0 1 {i % 2} {(-1) ** i * 10} 8' for i in range(6))
_sk = (
    k('neu', '<rect class="c" x="0" y="56" width="400" height="150"/>')
    + z(1, 'neu', '<rect x="0" y="60" width="400" height="140" style="fill:transparent"/>')
    + z(2, 'zol', '<rect x="0" y="200" width="400" height="100" style="fill:var(--sch-zol-s);opacity:.55"/>', _tl)
    + z(0, 'pom', f'<path class="w" d="{_ep}"/>')
    + z(8, 'cze', '<path class="l" style="stroke-width:6" d="M0 176 C50 164 90 186 140 170 C190 156 230 178 270 168"/>')
    + z(4, 'pom', '<path class="w" d="M146 40 L140 176 C140 196 186 196 184 176 L170 40 Z"/>')
    + z(3, 'neu', '<path class="l" style="stroke-width:3" d="M150 2 L158 30 L162 182"/>', '<ellipse class="p" style="opacity:.75" cx="162" cy="182" rx="9" ry="7"/>')
    + z(5, 'zol', '<path class="w" d="M142 92 C120 84 112 106 122 112 C110 122 124 136 140 128 Z"/>')
    + z(6, 'cze', '<path class="l" style="stroke-width:5" d="M178 138 L232 64"/>')
    + z(7, 'nie', '<path class="l" style="stroke-width:2.6" d="M300 26 L300 166"/>', *(f'<circle class="w" style="stroke-width:2" cx="{x}" cy="{y}" r="8"/>' for x, y in ((292, 174), (308, 176), (298, 188), (288, 196), (306, 196))))
    + z(9, 'fio', *(f'<ellipse class="{"w" if r == 22 else "l"}" style="stroke-width:1.2" cx="80" cy="248" rx="{r}" ry="{r * .7:.1f}"/>' for r in (22, 16, 10, 4)))
    + z(10, 'fio', '<ellipse class="w" cx="250" cy="52" rx="5" ry="8"/>')
)
NOWE['Budowa skóry'] = dict(svg=_sk, znaczniki=zn(
    (40, 40, 'Naskórek', 'nabłonek wielowarstwowy płaski rogowaciejący'),
    (60, 120, 'Skóra właściwa', 'tkanka łączna z naczyniami, receptorami, gruczołami'),
    (360, 260, 'Tkanka podskórna', 'tłuszcz — izolacja i magazyn energii'),
    (152, 10, 'Włos', 'zbudowany z martwych, zrogowaciałych komórek'),
    (144, 160, 'Mieszek włosowy', 'otacza korzeń włosa'),
    (124, 108, 'Gruczoł łojowy', 'natłuszcza włos i naskórek'),
    (210, 94, 'Mięsień przywłośny', 'stroszy włos („gęsia skórka”)'),
    (300, 182, 'Gruczoł potowy', 'termoregulacja i wydalanie'),
    (50, 170, 'Naczynie krwionośne', 'termoregulacja przez zwężanie i rozszerzanie'),
    (80, 248, 'Ciałko blaszkowate', 'receptor ucisku i wibracji'),
    (250, 52, 'Ciałko dotykowe', 'receptor dotyku')))


# =================== porcja 3: komórka ===================
def chl(cx, cy, rx=22, ry=10, rot=0):
    st = ''.join(f'<rect class="p" x="{cx - rx + 7 + i * 9}" y="{cy - 4}" width="5" height="8" rx="1.5"/>' for i in range(int((2 * rx - 10) / 9)))
    return f'<g transform="rotate({rot} {cx} {cy})"><ellipse class="w" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/><line class="l" style="stroke-width:1" x1="{cx - rx + 5}" y1="{cy}" x2="{cx + rx - 5}" y2="{cy}"/>{st}</g>'


def mt(cx, cy, rx=20, ry=9, rot=0):
    n = int((2 * rx - 12) / 6)
    d = f'M{cx - rx + 6} {cy}' + ''.join(f' l3 {(-1) ** i * (ry - 3)} l3 {(-1) ** (i + 1) * (ry - 3)}' for i in range(n))
    return f'<g transform="rotate({rot} {cx} {cy})"><ellipse class="w" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/><path class="l" style="stroke-width:1.1" d="{d}"/></g>'


def gol(x, y, n=4, w=40):
    return ''.join(f'<path class="l" style="stroke-width:5" d="M{x - w / 2 + i * 3} {y + i * 8} Q{x} {y - 10 + i * 8} {x + w / 2 - i * 3} {y + i * 8}"/>' for i in range(n))


# ---------- komórka roślinna ----------
_ro = (
    z(0, 'zie', '<rect class="w" x="16" y="16" width="368" height="268" rx="14"/>')
    + k('neu', '<rect class="c" x="30" y="30" width="340" height="240" rx="8"/>')
    + z(1, 'neu', '<rect class="l" style="stroke-width:1.6;fill:none" x="32" y="32" width="336" height="236" rx="7"/>')
    + z(6, 'neu', *(f'<path class="l" style="stroke-width:2.2" d="M{x} 12 L{x} 34"/>' for x in (214, 226)), '<rect x="206" y="10" width="28" height="26" style="fill:transparent"/>')
    + z(2, 'nie', '<rect class="w" x="118" y="70" width="214" height="158" rx="42"/>')
    + z(3, 'fio', '<circle class="w" cx="74" cy="214" r="30"/>', '<circle class="p" cx="80" cy="208" r="9"/>')
    + z(4, 'zie', chl(80, 58), chl(198, 48), chl(296, 48), chl(352, 150, rot=90), chl(222, 254), chl(300, 254), chl(52, 104, rot=90))
    + z(5, 'pom', mt(78, 150, rot=80))
    + z(7, 'zol', gol(142, 250))
)
NOWE['Komórka roślinna'] = dict(svg=_ro, znaczniki=zn(
    (100, 23, 'Ściana komórkowa', 'celulozowa, nadaje kształt i chroni przed pęknięciem'),
    (32, 180, 'Błona komórkowa', 'przylega do ściany, wybiórczo przepuszczalna'),
    (225, 150, 'Wakuola', 'magazyn wody i substancji, utrzymuje turgor'),
    (66, 222, 'Jądro komórkowe', 'zawiera DNA, steruje życiem komórki'),
    (198, 48, 'Chloroplast', 'fotosynteza'),
    (78, 150, 'Mitochondrium', 'oddychanie komórkowe, produkcja ATP'),
    (220, 22, 'Plazmodesmy', 'połączenia cytoplazmy sąsiednich komórek'),
    (142, 254, 'Aparat Golgiego', 'pakowanie substancji, m.in. do budowy ściany')))

# ---------- komórka bakteryjna ----------
_rr = lambda i: f'x="{60 + i}" y="{60 + i}" width="{270 - 2 * i}" height="{140 - 2 * i}" rx="{70 - i}"'
_fimb = ''.join(f'<path class="l" style="stroke-width:1.2" d="M{x} {y0} L{x + dx} {y0 + dy}"/>' for x, y0, dx, dy in
                ((120, 66, -4, -16), (150, 61, 0, -16), (180, 60, 2, -16), (210, 60, 4, -16), (240, 61, 4, -16), (130, 194, -4, 16), (170, 200, 0, 16), (210, 200, 2, 16), (250, 198, 4, 16)))
_bak = (
    z(7, 'neu', _fimb)
    + z(6, 'neu', '<path class="l" style="stroke-width:2.4" d="M328 130 Q340 114 352 130 T376 130 T398 128"/>')
    + z(0, 'zol', f'<rect class="w" {_rr(0)}/>')
    + z(1, 'zie', f'<rect class="w" {_rr(10)}/>')
    + k('neu', f'<rect class="c" {_rr(18)}/>')
    + z(2, 'nie', f'<rect class="l" style="stroke-width:2;fill:none" {_rr(18)}/>')
    + z(3, 'fio', '<path class="l" style="stroke-width:2" d="M140 120 C150 96 190 100 200 116 C212 136 172 148 160 136 C146 122 196 112 214 126 C230 140 200 160 180 152 C160 146 130 150 140 120 Z"/>')
    + z(4, 'fio', '<circle class="l" style="stroke-width:2" cx="262" cy="156" r="10"/>')
    + z(5, 'neu', *(f'<circle class="p" cx="{x}" cy="{y}" r="2.4"/>' for x, y in ((236, 104), (248, 98), (256, 112), (110, 160), (124, 170), (226, 172), (290, 118), (300, 132))))
)
NOWE['Komórka bakteryjna'] = dict(viewBox='0 0 400 260', svg=_bak, znaczniki=zn(
    (65, 130, 'Otoczka śluzowa', 'ochrona przed wysychaniem i fagocytozą'),
    (190, 194, 'Ściana komórkowa', 'z mureiny (peptydoglikanu)'),
    (190, 78, 'Błona komórkowa', 'tu zachodzi m.in. oddychanie u bakterii'),
    (176, 128, 'Nukleoid', 'koliste DNA, brak otoczki jądrowej'),
    (262, 156, 'Plazmid', 'małe koliste DNA, np. geny oporności'),
    (248, 98, 'Rybosomy 70S', 'synteza białek'),
    (372, 128, 'Rzęska (wić)', 'ruch'),
    (150, 52, 'Fimbrie (pile)', 'przyczepianie się, koniugacja')))

# ---------- jądro komórkowe ----------
J = (168, 150)
_pory = [0, 45, 90, 135, 180, 225, 270, 315]
_otoczka = ''.join(f'<path class="l" style="stroke-width:2.4" d="{arc(*J, r, a + 5, a + 40)}"/>' for r in (95, 87) for a in _pory)
_er = ''
for r in (106, 118, 130):
    _er += f'<path class="l" style="stroke-width:3" d="{arc(*J, r, -45, 45)}"/>'
_rib = ''.join(f'<circle class="p" cx="{pt(*J, r + 4, a)[0]}" cy="{pt(*J, r + 4, a)[1]}" r="1.8"/>' for r in (106, 118, 130) for a in range(-40, 44, 9))
_jad = (
    z(5, 'nie', _er) + k('neu', _rib)
    + z(4, 'fio', f'<circle class="w" style="stroke:none;opacity:.6" cx="{J[0]}" cy="{J[1]}" r="86"/>')
    + z(0, 'fio', _otoczka)
    + z(1, 'fio', *(f'<path class="l" style="stroke-width:1.4" d="M{pt(*J, 85, a - 5)[0]} {pt(*J, 85, a - 5)[1]} L{pt(*J, 97, a - 5)[0]} {pt(*J, 97, a - 5)[1]} M{pt(*J, 85, a + 5)[0]} {pt(*J, 85, a + 5)[1]} L{pt(*J, 97, a + 5)[0]} {pt(*J, 97, a + 5)[1]}"/>' for a in _pory))
    + z(3, 'fio', *(f'<path class="l" style="stroke-width:2.2;opacity:.85" d="M{x} {y} q6 -8 12 0 t12 0 t12 0"/>' for x, y in ((112, 118), (120, 196), (196, 196), (100, 156), (210, 100))))
    + z(2, 'fio', '<circle class="p" cx="186" cy="142" r="22"/>')
)
NOWE['Jądro komórkowe'] = dict(svg=_jad, znaczniki=zn(
    (*pt(*J, 91, -70), 'Otoczka jądrowa', 'podwójna błona'),
    (*pt(*J, 91, 135), 'Por jądrowy', 'transport mRNA i białek'),
    (186, 142, 'Jąderko', 'synteza rRNA, składanie podjednostek rybosomów'),
    (124, 118, 'Chromatyna', 'DNA z białkami histonowymi'),
    (150, 170, 'Kariolimfa (nukleoplazma)', 'wypełnia wnętrze jądra'),
    (*pt(*J, 118, 0), 'Siateczka śródplazmatyczna szorstka', 'łączy się z otoczką jądrową')))

# ---------- mitochondrium ----------
_kr = ''.join(f'<path class="w" style="stroke-width:1.8" d="M{x} 80 L{x} 138 Q{x + 6} 148 {x + 12} 138 L{x + 12} 80"/>' for x in (82, 142, 202, 262, 316)) \
    + ''.join(f'<path class="w" style="stroke-width:1.8" d="M{x} 220 L{x} 162 Q{x + 6} 152 {x + 12} 162 L{x + 12} 220"/>' for x in (112, 172, 232, 290))
_mit = (
    z(4, 'pom', '<rect class="w" style="stroke:none" x="30" y="70" width="340" height="160" rx="80"/>')
    + z(3, 'neu', '<rect class="c" x="42" y="82" width="316" height="136" rx="68"/>')
    + z(2, 'pom', _kr)
    + z(1, 'pom', '<rect class="l" style="stroke-width:1.8;fill:none" x="42" y="82" width="316" height="136" rx="68"/>')
    + z(0, 'pom', '<rect class="l" style="stroke-width:2.6;fill:none" x="30" y="70" width="340" height="160" rx="80"/>')
    + z(5, 'fio', '<path class="l" style="stroke-width:1.8" d="M70 160 c0 -10 16 -12 18 -2 c2 10 -6 16 -12 12 c-6 -4 -6 -6 -6 -10 Z"/>')
    + z(6, 'neu', *(f'<circle class="p" cx="{x}" cy="{y}" r="2.2"/>' for x, y in ((256, 190), (266, 198), (262, 182), (206, 108), (196, 116))))
)
NOWE['Mitochondrium'] = dict(svg=_mit, znaczniki=zn(
    (250, 70, 'Błona zewnętrzna', 'gładka, przepuszczalna dla małych cząsteczek'),
    (300, 82, 'Błona wewnętrzna', 'łańcuch oddechowy i syntaza ATP'),
    (148, 112, 'Grzebień mitochondrialny', 'fałd błony wewnętrznej — większa powierzchnia'),
    (200, 196, 'Macierz (matriks)', 'cykl Krebsa, reakcja pomostowa'),
    (150, 76, 'Przestrzeń międzybłonowa', 'gromadzą się tu protony (H⁺)'),
    (79, 160, 'DNA mitochondrialne', 'koliste, dziedziczone po matce'),
    (262, 190, 'Rybosomy 70S', 'synteza części białek mitochondrium')))

# ---------- chloroplast ----------
_gr = ''.join(f'<rect class="p" x="{x - 15}" y="{110 + i * 13}" width="30" height="9" rx="4.5"/>' for x in (90, 160, 240, 310) for i in range(6))
_lam = ''.join(f'<path class="l" style="stroke-width:2" d="M{a + 15} {y} L{b - 15} {y}"/>' for a, b in ((90, 160), (160, 240), (240, 310)) for y in (127, 153, 166))
_chl = (
    z(4, 'zie', '<ellipse class="w" style="stroke:none;opacity:.7" cx="200" cy="150" rx="168" ry="98"/>')
    + z(0, 'zie', '<ellipse class="l" style="stroke-width:2.6;fill:none" cx="200" cy="150" rx="176" ry="106"/>')
    + z(1, 'zie', '<ellipse class="l" style="stroke-width:1.6;fill:none" cx="200" cy="150" rx="168" ry="98"/>')
    + z(3, 'zie', _lam) + z(2, 'zie', _gr)
    + z(5, 'neu', '<ellipse class="w" style="fill:var(--surface)" cx="200" cy="214" rx="22" ry="12"/>')
    + z(6, 'fio', '<path class="l" style="stroke-width:1.8" d="M126 212 c0 -10 16 -12 18 -2 c2 10 -6 16 -12 12 c-6 -4 -6 -6 -6 -10 Z"/>')
    + z(7, 'neu', *(f'<circle class="p" cx="{x}" cy="{y}" r="2.2"/>' for x, y in ((276, 208), (286, 214), (280, 222), (200, 84), (212, 90))))
)
NOWE['Chloroplast'] = dict(svg=_chl, znaczniki=zn(
    (26, 150, 'Błona zewnętrzna', 'gładka, otacza cały chloroplast'),
    (200, 52, 'Błona wewnętrzna', 'kontroluje transport do stromy'),
    (90, 136, 'Granum', 'stos tylakoidów — faza zależna od światła'),
    (125, 153, 'Tylakoid stromy', 'łączy grana'),
    (150, 230, 'Stroma', 'cykl Calvina (faza niezależna od światła)'),
    (200, 214, 'Ziarno skrobi', 'materiał zapasowy'),
    (134, 212, 'DNA chloroplastowe', 'koliste'),
    (280, 214, 'Rybosomy 70S', 'synteza części białek chloroplastu')))

# ---------- model płynnej mozaiki ----------
_bialka = [(92, 148), (222, 300)]  # zakresy x zajęte przez białka przezbłonowe
_wolne = lambda x: not any(a <= x <= b for a, b in _bialka)
_glowy = ''.join(f'<circle class="w" cx="{x}" cy="{y}" r="6"/>' for x in range(10, 400, 14) if _wolne(x) for y in (110, 190))
_ogony = ''.join(f'<path class="l" style="stroke-width:1.4" d="M{x - 2} {y + s * 6} L{x - 3} {y + s * 34} M{x + 2} {y + s * 6} L{x + 3} {y + s * 32}"/>' for x in range(10, 400, 14) if _wolne(x) for y, s in ((110, 1), (190, -1)))
_bl = (
    z(1, 'zol', _ogony) + z(0, 'pom', _glowy)
    + z(6, 'fio', *(f'<rect class="p" x="{x - 2.5}" y="{y}" width="5" height="22" rx="2"/>' for x, y in ((185, 118), (339, 118), (73, 160))))
    + z(2, 'nie', '<path class="w" d="M96 100 C96 84 144 84 144 100 L148 196 C148 216 94 216 94 196 Z"/>')
    + z(4, 'zie', '<rect class="w" x="226" y="94" width="26" height="112" rx="12"/>', '<rect class="w" x="270" y="94" width="26" height="112" rx="12"/>')
    + z(3, 'pom', '<ellipse class="w" style="fill:var(--sch-pom-s)" cx="346" cy="212" rx="28" ry="14"/>')
    + z(5, 'zol', '<path class="l" style="stroke-width:1.6" d="M120 88 L120 74 L130 62 L126 48 L138 36 M130 62 L146 58"/>',
        *(f'<polygon class="w" points="{x},{y - 5} {x + 5},{y - 2} {x + 5},{y + 3} {x},{y + 6} {x - 5},{y + 3} {x - 5},{y - 2}"/>' for x, y in ((120, 74), (130, 62), (126, 48), (138, 36), (146, 58))))
)
NOWE['Model płynnej mozaiki'] = dict(svg=_bl, znaczniki=zn(
    (38, 110, 'Hydrofilowa główka fosfolipidu', 'zwrócona do wody'),
    (38, 140, 'Hydrofobowe ogony kwasów tłuszczowych', 'wnętrze dwuwarstwy'),
    (120, 160, 'Białko integralne (przezbłonowe)', 'przechodzi przez całą błonę'),
    (346, 212, 'Białko powierzchniowe', 'związane z powierzchnią błony'),
    (261, 150, 'Białko kanałowe', 'transport jonów i wody'),
    (138, 36, 'Glikokaliks (łańcuch cukrowy)', 'rozpoznawanie komórek'),
    (185, 129, 'Cholesterol', 'reguluje płynność błony')))


# =================== porcja 4: rośliny ===================
def lustro(d):
    """Odbicie ścieżki (tylko komendy M/L/Q/C/Z z liczbami bezwzględnymi) względem x = 200."""
    import re
    out, i = [], 0
    for tok in re.findall(r'[MLQCZ]|-?\d+\.?\d*', d):
        if tok.isalpha():
            out.append(tok); i = 0
        else:
            v = float(tok)
            out.append(f'{400 - v:g}' if i % 2 == 0 else f'{v:g}'); i += 1
    return ' '.join(out)


_dz = 'M164 232 Q120 232 100 204 Q140 210 170 224 Z'
_pl = 'M172 224 Q96 204 78 118 Q132 146 180 216 Z'
_kw = (
    z(9, 'zie', '<path class="l" style="stroke-width:10" d="M200 300 L200 236"/>')
    + z(7, 'zie', f'<path class="w" d="{_dz}"/>', f'<path class="w" d="{lustro(_dz)}"/>')
    + z(6, 'cze', f'<path class="w" d="{_pl}"/>', f'<path class="w" d="{lustro(_pl)}"/>')
    + z(8, 'zie', '<ellipse class="w" cx="200" cy="232" rx="40" ry="11"/>')
    + z(5, 'neu', '<path class="l" style="stroke-width:2.2" d="M184 224 Q172 170 150 124 M216 224 Q228 170 250 124"/>')
    + z(4, 'zol', '<ellipse class="w" transform="rotate(-20 148 114)" cx="148" cy="114" rx="8" ry="14"/>', '<ellipse class="w" transform="rotate(20 252 114)" cx="252" cy="114" rx="8" ry="14"/>')
    + z(1, 'pom', '<path class="l" style="stroke-width:6" d="M200 172 L200 98"/>')
    + z(2, 'pom', '<ellipse class="w" cx="200" cy="200" rx="25" ry="31"/>')
    + z(3, 'zol', '<ellipse class="w" cx="193" cy="196" rx="6" ry="8"/>', '<ellipse class="w" cx="207" cy="212" rx="6" ry="8"/>')
    + z(0, 'pom', '<ellipse class="w" cx="200" cy="92" rx="15" ry="6"/>')
)
NOWE['Budowa kwiatu'] = dict(svg=_kw, znaczniki=zn(
    (200, 92, 'Znamię słupka', 'przyjmuje pyłek'),
    (200, 134, 'Szyjka słupka', 'przez nią rośnie łagiewka pyłkowa'),
    (189, 180, 'Zalążnia', 'przekształca się w owoc'),
    (207, 212, 'Zalążek', 'przekształca się w nasienie'),
    (148, 114, 'Pylnik', 'wytwarza ziarna pyłku'),
    (166, 172, 'Nitka pręcika', 'unosi pylnik'),
    (110, 166, 'Płatek korony', 'zwabia zapylaczy'),
    (126, 220, 'Działka kielicha', 'chroni pąk kwiatowy'),
    (232, 233, 'Dno kwiatowe', 'rozszerzony koniec szypułki, na którym osadzone są części kwiatu'),
    (200, 276, 'Szypułka', 'łączy kwiat z pędem')))

# ---------- zalążek ----------
Z0 = (200, 142)
_zal = (
    z(7, 'zie', '<path class="l" style="stroke-width:12" d="M200 236 L200 298"/>')
    + z(0, 'zie', f'<path class="w" style="stroke-width:1.6" d="M208 44 A110 98 0 1 1 192 44 L194 56 A98 86 0 1 0 206 56 Z"/>')
    + z(6, 'zol', f'<ellipse class="w" cx="{Z0[0]}" cy="{Z0[1] + 6}" rx="94" ry="80"/>')
    + z(4, 'neu', '<ellipse class="c" style="stroke:var(--text-2);stroke-width:1.4" cx="200" cy="146" rx="36" ry="66"/>', '<circle class="p" style="opacity:.7" cx="194" cy="146" r="5"/><circle class="p" style="opacity:.7" cx="206" cy="146" r="5"/>')
    + z(3, 'fio', '<circle class="w" style="opacity:.75" cx="186" cy="92" r="9"/><circle class="w" style="opacity:.75" cx="214" cy="92" r="9"/>')
    + z(2, 'fio', '<circle class="w" cx="200" cy="104" r="11"/><circle class="p" cx="200" cy="106" r="3.5"/>')
    + z(5, 'neu', *(f'<circle class="w" cx="{x}" cy="{y}" r="7"/>' for x, y in ((190, 198), (210, 198), (200, 208))))
    + z(1, 'neu', '<rect x="188" y="34" width="24" height="26" style="fill:transparent"/>')
)
NOWE['Budowa zalążka'] = dict(svg=_zal, znaczniki=zn(
    (96, 142, 'Osłonki zalążka', 'przekształcają się w łupinę nasienną'),
    (200, 46, 'Okienko (mikropyle)', 'tędy wnika łagiewka pyłkowa'),
    (200, 104, 'Komórka jajowa', 'po zapłodnieniu — zygota'),
    (214, 90, 'Synergidy', 'kierują łagiewkę pyłkową'),
    (186, 166, 'Komórka centralna z jądrami biegunowymi', 'po zapłodnieniu — bielmo (3n)'),
    (200, 205, 'Antypody', 'komórki na przeciwległym biegunie woreczka'),
    (140, 200, 'Ośrodek (nucellus)', 'tkanka, w której rozwija się woreczek zalążkowy'),
    (200, 272, 'Sznureczek', 'łączy zalążek z łożyskiem')))

# ---------- nasienie fasoli ----------
_fas = 'M70 160 C60 80 160 40 240 60 C320 80 350 150 320 200 C300 236 250 236 230 214 C214 196 190 196 170 214 C140 240 80 230 70 160 Z'
_nas = (
    z(0, 'pom', f'<path class="w" d="{_fas}"/>')
    + z(1, 'zol', f'<path class="w" transform="translate(200 145) scale(.88) translate(-200 -145)" d="{_fas}"/>')
    + z(2, 'zie', '<path class="l" style="stroke-width:9" d="M226 182 Q244 200 266 200"/>')
    + z(3, 'zie', '<ellipse class="w" transform="rotate(-30 214 172)" cx="214" cy="172" rx="9" ry="5"/>', '<ellipse class="w" transform="rotate(30 226 166)" cx="226" cy="166" rx="9" ry="5"/>')
    + z(4, 'neu', '<ellipse class="w" style="fill:var(--surface)" cx="200" cy="203" rx="14" ry="5"/>')
)
NOWE['Budowa nasienia fasoli'] = dict(svg=_nas, znaczniki=zn(
    (75, 160, 'Łupina nasienna', 'ochrona zarodka'),
    (150, 120, 'Liścień', 'magazynuje materiały zapasowe'),
    (258, 199, 'Korzeń zarodkowy', 'pierwszy wyrasta przy kiełkowaniu'),
    (220, 168, 'Pąk (zawiązek pędu)', 'rozwija się w pęd z liśćmi'),
    (200, 204, 'Znaczek', 'ślad po sznureczku')))

# ---------- przekrój liścia ----------
_ep_g = ''.join(f'<rect class="c" style="stroke:var(--k);stroke-width:1.2" x="{x}" y="26" width="24" height="22" rx="3"/>' for x in range(8, 392, 24))
_pal = ''.join(f'<rect class="w" x="{x}" y="50" width="18" height="68" rx="6"/>' + ''.join(f'<circle class="p" style="opacity:.6" cx="{x + 9}" cy="{58 + 12 * j}" r="2.4"/>' for j in range(5)) for x in range(10, 388, 22))
_gab = ''.join(f'<circle class="w" style="fill:color-mix(in srgb,var(--sch-zie-s) 70%,var(--surface))" cx="{x}" cy="{y}" r="12"/>' for y in (136, 164, 192) for x in range(20, 392, 30) if math.hypot(x - 200, y - 164) > 46 and not (284 <= x <= 320 and y == 192))
_ep_d = ''.join(f'<rect class="c" style="stroke:var(--k);stroke-width:1.2" x="{x}" y="210" width="24" height="22" rx="3"/>' for x in range(8, 392, 24) if not 272 <= x <= 316)
_li = (
    z(0, 'zol', '<rect class="w" x="6" y="20" width="388" height="7" rx="3"/>')
    + z(1, 'neu', _ep_g) + z(2, 'zie', _pal)
    + z(4, 'neu', '<rect x="6" y="120" width="388" height="88" style="fill:transparent"/>')
    + z(3, 'zie', _gab)
    + z(7, 'neu', '<circle class="w" style="fill:var(--sch-neu-s)" cx="200" cy="164" r="38"/>')
    + z(5, 'nie', *(f'<circle class="w" cx="{x}" cy="{y}" r="7"/>' for x, y in ((186, 150), (200, 146), (214, 150), (193, 162), (207, 162))))
    + z(6, 'pom', *(f'<circle class="w" cx="{x}" cy="{y}" r="4.5"/>' for x, y in ((186, 180), (196, 184), (206, 184), (216, 180), (201, 192))))
    + z(8, 'neu', _ep_d)
    + z(9, 'zie', '<ellipse class="w" cx="290" cy="221" rx="9" ry="10"/><ellipse class="w" cx="310" cy="221" rx="9" ry="10"/>')
)
NOWE['Przekrój poprzeczny liścia'] = dict(svg=_li, znaczniki=zn(
    (60, 23, 'Kutykula', 'ogranicza parowanie'),
    (128, 37, 'Skórka górna', 'okrywa liść od góry, bez chloroplastów'),
    (65, 84, 'Miękisz palisadowy', 'najwięcej chloroplastów — główne miejsce fotosyntezy'),
    (50, 164, 'Miękisz gąbczasty', 'luźno ułożone komórki z chloroplastami'),
    (95, 150, 'Przestwory międzykomórkowe', 'wymiana gazowa'),
    (200, 148, 'Drewno', 'woda i sole mineralne'),
    (201, 184, 'Łyko', 'produkty fotosyntezy'),
    (200, 130, 'Wiązka przewodząca (nerw liścia)', 'transport wody i asymilatów'),
    (120, 221, 'Skórka dolna', 'okrywa liść od dołu, z aparatami szparkowymi'),
    (300, 221, 'Aparat szparkowy', 'wymiana gazowa i transpiracja')))

# ---------- strefy korzenia ----------
_kor = 'M172 0 L172 258 Q172 294 200 294 Q228 294 228 258 L228 0'
_w = ''.join(f'<path class="l" style="stroke-width:1.2" d="M172 {y} l-{dl} -{dl // 3} M228 {y} l{dl} -{dl // 3}"/>' for y, dl in ((78, 30), (92, 40), (106, 36), (120, 44), (134, 38), (148, 30), (160, 22)))
_ko = (
    z(5, 'neu', '<path class="w" style="fill:var(--sch-neu-s)" d="M172 52 C140 36 110 18 84 10 L80 22 C108 30 138 48 172 70 Z"/>')
    + z(3, 'zie', '<rect class="w" x="172" y="0" width="56" height="168"/>', ''.join(f'<path class="l" style="stroke-width:.9;opacity:.6" d="M172 {y} L228 {y}"/>' for y in range(18, 168, 18)), '<path class="l" style="stroke-width:.9;opacity:.6" d="M200 0 L200 168"/>')
    + z(4, 'neu', _w)
    + z(2, 'zie', '<rect class="w" style="fill:color-mix(in srgb,var(--sch-zie-s) 60%,var(--surface))" x="172" y="168" width="56" height="62"/>', ''.join(f'<path class="l" style="stroke-width:.9;opacity:.6" d="M172 {y} L228 {y}"/>' for y in range(180, 230, 12)), '<path class="l" style="stroke-width:.9;opacity:.6" d="M186 168 L186 230 M200 168 L200 230 M214 168 L214 230"/>')
    + z(1, 'fio', '<rect class="w" x="172" y="230" width="56" height="28"/>', ''.join(f'<path class="l" style="stroke-width:.8;opacity:.6" d="M172 {y} L228 {y}"/>' for y in range(236, 258, 6)), ''.join(f'<path class="l" style="stroke-width:.8;opacity:.6" d="M{x} 230 L{x} 258"/>' for x in range(180, 228, 8)))
    + z(0, 'pom', '<path class="w" d="M168 250 L232 250 L232 262 Q232 298 200 298 Q168 298 168 262 Z"/>')
)
NOWE['Strefy korzenia'] = dict(svg=_ko, znaczniki=zn(
    (200, 282, 'Czapeczka', 'chroni stożek wzrostu, odbiera grawitację'),
    (200, 240, 'Stożek wzrostu (merystem wierzchołkowy)', 'podziały komórek'),
    (200, 199, 'Strefa wydłużania', 'wzrost komórek na długość'),
    (214, 100, 'Strefa włośnikowa', 'pobieranie wody i soli'),
    (140, 110, 'Włośnik', 'wypustka komórki skórki'),
    (120, 28, 'Korzeń boczny', 'wyrasta z okolnicy')))

# ---------- łodyga dwuliścienna i jednoliścienna ----------
D, M_ = (100, 142), (300, 142)
_wiaz = lambda cx, cy, a, s=1: (f'<g transform="rotate({a} {cx} {cy})"><ellipse class="w" style="fill:var(--sch-pom-s);stroke:var(--sch-pom)" cx="{cx}" cy="{cy - 7 * s}" rx="{7 * s}" ry="{6 * s}"/>'
                                 f'<ellipse class="w" style="fill:var(--sch-nie-s);stroke:var(--sch-nie)" cx="{cx}" cy="{cy + 5 * s}" rx="{8 * s}" ry="{7 * s}"/></g>')
_rozpr = [(300, 142), (270, 110), (330, 108), (262, 170), (338, 176), (300, 92), (300, 196), (248, 136), (352, 140), (282, 224), (322, 66), (276, 72), (232, 108), (362, 104), (240, 190), (358, 190), (300, 226)]
_lo = (
    z(1, 'zie', f'<circle class="w" style="stroke:none" cx="{D[0]}" cy="{D[1]}" r="84"/>', f'<circle class="w" style="stroke:none" cx="{M_[0]}" cy="{M_[1]}" r="84"/>')
    + z(0, 'zie', f'<circle class="l" style="stroke-width:3;fill:none" cx="{D[0]}" cy="{D[1]}" r="85"/>', f'<circle class="l" style="stroke-width:3;fill:none" cx="{M_[0]}" cy="{M_[1]}" r="85"/>')
    + z(4, 'neu', f'<circle class="c" cx="{D[0]}" cy="{D[1]}" r="36"/>')
    + z(3, 'pom', f'<circle class="l" style="stroke-width:1.6;stroke-dasharray:4 3;fill:none" cx="{D[0]}" cy="{D[1]}" r="50"/>')
    + z(2, 'neu', *(_wiaz(*pt(*D, 50, a), a + 90) for a in range(0, 360, 45)))
    + z(5, 'neu', *(_wiaz(x, y, 0, .75) for x, y in _rozpr))
    + tekst(100, 252, 'dwuliścienna', 'tx-m') + tekst(300, 252, 'jednoliścienna', 'tx-m')
)
NOWE['Przekrój łodygi dwuliściennej i jednoliściennej'] = dict(viewBox='0 0 400 262', svg=_lo, znaczniki=zn(
    (100, 57, 'Skórka', 'okrywa łodygę'),
    (30, 142, 'Kora pierwotna', 'miękisz pod skórką'),
    (*pt(*D, 50, -90), 'Wiązka przewodząca w pierścieniu', 'typowa dla dwuliściennych'),
    (*pt(*D, 50, 22), 'Kambium', 'merystem boczny — przyrost na grubość'),
    (100, 142, 'Rdzeń', 'miękisz'),
    (300, 142, 'Wiązki rozproszone', 'typowe dla jednoliściennych, brak kambium')))

# ---------- aparat szparkowy ----------
_ks = [[(16, 16), (130, 16), (150, 78), (110, 120), (16, 108)], [(130, 16), (270, 16), (250, 78), (150, 78)], [(270, 16), (384, 16), (384, 108), (290, 120), (250, 78)],
       [(16, 108), (110, 120), (134, 222), (16, 200)], [(290, 120), (384, 108), (384, 200), (266, 222)], [(16, 200), (134, 222), (150, 284), (16, 284)],
       [(134, 222), (266, 222), (250, 284), (150, 284)], [(266, 222), (384, 200), (384, 284), (250, 284)]]
_gL = 'M200 84 C128 84 126 216 200 216 C168 196 168 104 200 84 Z'
_as = (
    k('neu', *(f'<polygon class="c" style="stroke:var(--text-2);stroke-width:1.4" points="{" ".join(f"{x},{y}" for x, y in p)}"/>' for p in _ks[1:]))
    + z(5, 'neu', f'<polygon class="c" style="stroke:var(--text-2);stroke-width:1.4" points="{" ".join(f"{x},{y}" for x, y in _ks[0])}"/>')
    + z(1, 'neu', '<path style="fill:color-mix(in srgb,var(--text) 18%,var(--surface))" d="M200 84 C168 104 168 196 200 216 C232 196 232 104 200 84 Z"/>')
    + z(0, 'zie', f'<path class="w" d="{_gL}"/>', f'<path class="w" d="{lustro(_gL)}"/>')
    + z(2, 'zie', '<path class="l" style="stroke-width:5" d="M200 88 C172 106 172 194 200 212 M200 88 C228 106 228 194 200 212"/>')
    + z(3, 'zie', *(f'<ellipse class="p" style="opacity:.8" cx="{x}" cy="{y}" rx="5" ry="3.5"/>' for x, y in ((162, 112), (158, 188), (166, 176), (238, 112), (242, 188), (234, 124))))
    + z(4, 'fio', '<circle class="w" cx="160" cy="150" r="8"/>', '<circle class="w" cx="240" cy="150" r="8"/>')
)
NOWE['Aparat szparkowy'] = dict(svg=_as, znaczniki=zn(
    (170, 128, 'Komórka szparkowa', 'ma chloroplasty, reguluje otwarcie szparki'),
    (200, 150, 'Szparka', 'otwór, przez który zachodzi wymiana gazów'),
    (180, 112, 'Zgrubiała ściana od strony szparki', 'decyduje o wyginaniu komórek'),
    (158, 188, 'Chloroplast', 'fotosynteza w komórkach szparkowych'),
    (160, 150, 'Jądro komórkowe', 'steruje pracą komórki'),
    (64, 62, 'Komórka skórki', 'brak chloroplastów')))


# =================== porcja 5: wirusy, protisty, molekuły ===================
def hexa(cx, cy, r, rot=0):
    return ' '.join(f'{pt(cx, cy, r, rot + 60 * i)[0]},{pt(cx, cy, r, rot + 60 * i)[1]}' for i in range(6))


# ---------- bakteriofag ----------
_fag = (
    z(4, 'neu', *(f'<path class="l" style="stroke-width:2.2" d="{d}"/>' for d in ('M174 222 L132 250 L124 292', 'M186 222 L162 258 L168 296', 'M226 222 L268 250 L276 292', 'M214 222 L238 258 L232 296')))
    + z(2, 'neu', '<rect class="w" style="fill:var(--sch-neu-s)" x="186" y="124" width="28" height="88" rx="4"/>', ''.join(f'<path class="l" style="stroke-width:1" d="M186 {y} L214 {y}"/>' for y in range(134, 212, 10)))
    + z(3, 'pom', '<rect class="w" x="168" y="210" width="64" height="12" rx="3"/>')
    + k('neu', '<rect class="w" x="190" y="116" width="20" height="10"/>')
    + z(0, 'fio', f'<polygon class="w" points="{hexa(200, 66, 52, 30)}"/>', '<path class="l" style="stroke-width:1;opacity:.5" d="M155 40 L200 66 L245 40 M200 66 L200 118"/>')
    + z(1, 'fio', '<path class="l" style="stroke-width:2.2" d="M180 60 C170 44 200 40 206 52 C214 68 180 72 184 86 C188 100 222 96 222 80 C222 66 196 70 196 82"/>')
)
NOWE['Budowa bakteriofaga'] = dict(svg=_fag, znaczniki=zn(
    (234, 96, 'Główka (kapsyd)', 'białkowa osłona materiału genetycznego'),
    (206, 52, 'DNA', 'materiał genetyczny wstrzykiwany do bakterii'),
    (200, 170, 'Kurczliwa pochewka ogonka', 'wprowadza DNA do komórki'),
    (222, 216, 'Płytka podstawowa', 'przylega do powierzchni bakterii'),
    (126, 272, 'Włókienka ogonka', 'przyczepianie do receptorów bakterii')))

# ---------- HIV ----------
V = (200, 150)
_kolce = ''.join(f'<path class="l" style="stroke-width:2.4" d="M{pt(*V, 100, a)[0]} {pt(*V, 100, a)[1]} L{pt(*V, 116, a)[0]} {pt(*V, 116, a)[1]}"/><circle class="w" cx="{pt(*V, 122, a)[0]}" cy="{pt(*V, 122, a)[1]}" r="7"/>' for a in range(-72, 288, 36))
_hiv = (
    z(1, 'zie', _kolce)
    + z(0, 'zol', f'<circle class="w" style="stroke-width:2" cx="{V[0]}" cy="{V[1]}" r="100"/>', f'<circle class="l" style="stroke-width:1;fill:none" cx="{V[0]}" cy="{V[1]}" r="94"/>')
    + z(5, 'pom', f'<circle class="l" style="stroke-width:3.5;fill:none" cx="{V[0]}" cy="{V[1]}" r="86"/>')
    + k('neu', f'<circle class="c" cx="{V[0]}" cy="{V[1]}" r="82"/>')
    + z(2, 'fio', '<path class="w" d="M162 96 L238 96 L218 212 L182 212 Z"/>')
    + z(3, 'cze', '<path class="l" style="stroke-width:2.2" d="M190 112 q8 10 0 20 t0 20 t0 20 t0 20 t0 20 M206 112 q8 10 0 20 t0 20 t0 20 t0 20 t0 20"/>')
    + z(4, 'nie', *(f'<circle class="p" cx="{x}" cy="{y}" r="5"/>' for x, y in ((220, 130), (182, 190), (224, 176))))
)
NOWE['Budowa wirusa z osłonką (HIV)'] = dict(svg=_hiv, znaczniki=zn(
    (*pt(*V, 97, 0), 'Osłonka lipidowa', 'pochodzi z błony komórki gospodarza'),
    (*pt(*V, 122, -72), 'Glikoproteiny powierzchniowe', 'wiążą się z receptorem CD4 limfocytu'),
    (228, 104, 'Kapsyd', 'białkowa osłona RNA wirusa'),
    (190, 152, 'RNA wirusa', 'dwie kopie jednoniciowego RNA'),
    (224, 176, 'Odwrotna transkryptaza', 'przepisuje RNA na DNA'),
    (*pt(*V, 86, 135), 'Macierz białkowa', 'warstwa białek pod osłonką')))

# ---------- pantofelek ----------
P0, PRX, PRY = (205, 150), 166, 74
_rz = ''.join(f'<path class="l" style="stroke-width:1.1" d="M{P0[0] + PRX * math.cos(t):.1f} {P0[1] + PRY * math.sin(t):.1f} l{9 * math.cos(t):.1f} {9 * math.sin(t):.1f}"/>' for t in [i * 2 * math.pi / 64 for i in range(64)])
_wt = lambda x, y: f'<circle class="w" cx="{x}" cy="{y}" r="8"/>' + ''.join(f'<path class="l" style="stroke-width:1.6" d="M{pt(x, y, 9, a)[0]} {pt(x, y, 9, a)[1]} L{pt(x, y, 22, a)[0]} {pt(x, y, 22, a)[1]}"/>' for a in range(0, 360, 60))
_pan = (
    z(0, 'neu', _rz)
    + k('neu', f'<ellipse class="w" style="fill:var(--sch-cyto)" cx="{P0[0]}" cy="{P0[1]}" rx="{PRX}" ry="{PRY}"/>')
    + z(3, 'neu', '<path class="l" style="stroke-width:2.4" d="M130 220 Q160 196 186 180 M146 222 Q172 202 192 186"/>', '<circle class="w" style="fill:var(--surface)" cx="192" cy="182" r="6"/>')
    + z(4, 'pom', *(f'<circle class="w" cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((128, 120, 11), (154, 102, 9), (276, 176, 10), (300, 116, 8))))
    + z(5, 'nie', _wt(90, 150), _wt(330, 146))
    + z(1, 'fio', '<path class="w" d="M168 140 C168 118 214 114 236 124 C252 132 246 162 228 162 C206 162 194 150 180 158 C168 164 168 150 168 140 Z"/>')
    + z(2, 'fio', '<circle class="p" cx="252" cy="118" r="6"/>')
    + z(6, 'neu', '<rect x="252" y="214" width="24" height="16" style="fill:transparent"/>', '<path class="l" style="stroke-width:2.4" d="M256 222 L272 222"/>')
)
NOWE['Budowa pantofelka'] = dict(svg=_pan, znaczniki=zn(
    (*[round(v, 1) for v in (P0[0] + (PRX + 5) * math.cos(math.pi * 1.1), P0[1] + (PRY + 5) * math.sin(math.pi * 1.1))], 'Rzęski', 'ruch i napędzanie pokarmu'),
    (206, 136, 'Makronukleus', 'steruje metabolizmem'),
    (252, 118, 'Mikronukleus', 'udział w procesie płciowym (koniugacji)'),
    (172, 196, 'Cytostom (gardziel)', 'pobieranie pokarmu'),
    (128, 120, 'Wodniczka pokarmowa', 'trawienie'),
    (90, 150, 'Wodniczka tętniąca', 'usuwanie nadmiaru wody'),
    (264, 222, 'Cytopyge', 'usuwanie niestrawionych resztek')))

# ---------- klejnotka ----------
_cial = 'M40 150 C80 108 260 98 364 150 C260 202 80 192 40 150 Z'
_eug = (
    z(0, 'neu', '<path class="l" style="stroke-width:2.2" d="M46 146 Q34 120 22 128 T4 88"/>')
    + k('zie', f'<path class="w" style="fill:var(--sch-cyto);stroke:none" d="{_cial}"/>')
    + z(6, 'neu', f'<path class="l" style="stroke-width:2.4;fill:none" d="{_cial}"/>', ''.join(f'<path class="l" style="stroke-width:.8;opacity:.4" d="M{x} {y0} L{x + 16} {y1}"/>' for x, y0, y1 in ((110, 124, 176), (170, 116, 184), (230, 114, 186), (290, 124, 176))))
    + z(2, 'zie', *(f'<ellipse class="w" transform="rotate({r} {x} {y})" cx="{x}" cy="{y}" rx="14" ry="6"/>' for x, y, r in ((140, 130, -15), (170, 168, 10), (290, 132, 15), (310, 164, -10), (130, 164, 5), (262, 172, 0))))
    + z(5, 'neu', *(f'<ellipse class="w" style="fill:var(--surface)" cx="{x}" cy="{y}" rx="6" ry="3.5"/>' for x, y in ((200, 128), (186, 178), (276, 150), (334, 150))))
    + z(3, 'fio', '<circle class="w" cx="230" cy="152" r="18"/>', '<circle class="p" cx="232" cy="150" r="5"/>')
    + z(4, 'nie', '<circle class="w" cx="80" cy="154" r="8"/>')
    + z(1, 'cze', '<circle class="p" cx="62" cy="138" r="5"/>')
)
NOWE['Budowa klejnotki (eugleny)'] = dict(svg=_eug, znaczniki=zn(
    (20, 110, 'Wić', 'ruch'),
    (62, 138, 'Plamka oczna (stigma)', 'odbiór kierunku światła'),
    (140, 130, 'Chloroplast', 'fotosynteza — odżywianie autotroficzne'),
    (230, 152, 'Jądro komórkowe', 'steruje życiem komórki'),
    (82, 158, 'Wodniczka tętniąca', 'osmoregulacja'),
    (276, 150, 'Ziarna paramylonu', 'materiał zapasowy'),
    (362, 150, 'Pellikula', 'elastyczna osłonka białkowa')))

# ---------- fragment DNA ----------
_rows = [(70, 'A', 'T'), (130, 'G', 'C'), (190, 'C', 'G'), (250, 'T', 'A')]
_kol = {'A': 'zie', 'T': 'cze', 'G': 'nie', 'C': 'pom'}
_cuk = lambda x, y: f'<polygon class="w" points="{hexa(x, y, 11, -90).rsplit(" ", 1)[0]}"/>'
_dna = (
    z(1, 'neu', *(_cuk(x, y) for y, *_ in _rows for x in (86, 314)))
    + k('neu', *(f'<path class="l" style="stroke-width:1.6" d="M{x} {y - 11} L{x} {y - 22} M{x} {y + 11} L{x} {y + 22}"/>' for y, *_ in _rows for x in (86, 314)))
    + z(0, 'zol', *(f'<circle class="w" cx="{x}" cy="{y}" r="9"/>' for y in (40, 100, 160, 220, 280) for x in (86, 314)))
    + z(2, 'neu', *(f'<g class="k-{_kol[a]}"><rect class="w" x="98" y="{y - 10}" width="96" height="20" rx="4"/></g><g class="k-{_kol[b]}"><rect class="w" x="206" y="{y - 10}" width="96" height="20" rx="4"/></g>' for y, a, b in _rows))
    + k('neu', *(tekst(118, y + 5, a, 'tx-b') + tekst(282, y + 5, b, 'tx-b') for y, a, b in _rows))
    + z(3, 'neu', *(f'<path class="l" style="stroke-width:1.6;stroke-dasharray:3 2" d="M194 {y + dy} L206 {y + dy}"/>' for y in (130, 190) for dy in (-6, 0, 6)), '<rect x="192" y="118" width="16" height="84" style="fill:transparent"/>')
    + z(4, 'neu', *(f'<path class="l" style="stroke-width:1.6;stroke-dasharray:3 2" d="M194 {y + dy} L206 {y + dy}"/>' for y in (70, 250) for dy in (-4, 4)), '<rect x="192" y="58" width="16" height="24" style="fill:transparent"/>', '<rect x="192" y="238" width="16" height="24" style="fill:transparent"/>')
    + z(5, 'neu', '<rect x="66" y="208" width="134" height="58" rx="10" style="fill:transparent;stroke:var(--text-2);stroke-width:1.4;stroke-dasharray:5 4"/>')
    + tekst(60, 26, '5′', 'tx-m') + tekst(60, 292, '3′', 'tx-m') + tekst(340, 26, '3′', 'tx-m') + tekst(340, 292, '5′', 'tx-m')
)
NOWE['Fragment cząsteczki DNA'] = dict(svg=_dna, znaczniki=zn(
    (86, 100, 'Reszta fosforanowa', 'łączy cukry sąsiednich nukleotydów'),
    (314, 130, 'Deoksyryboza', 'cukier pięciowęglowy'),
    (150, 130, 'Zasada azotowa', 'A, T, G lub C — łączy się z komplementarną'),
    (200, 130, 'Wiązania wodorowe (para G–C: 3)', 'trzy wiązania — para trwalsza'),
    (200, 70, 'Wiązania wodorowe (para A–T: 2)', 'dwa wiązania'),
    (180, 262, 'Nukleotyd', 'cukier + fosforan + zasada')))

# ---------- tRNA ----------
_t_stem = ('M190 26 L190 120 L142 120 M210 26 L210 120 L258 120 M142 142 L190 142 L190 200 M258 142 L210 142 L210 200')
_szczeble = ([(f'M192 {y} L208 {y}') for y in range(34, 112, 12)] + [f'M{x} 122 L{x} 140' for x in (152, 164, 176)]
             + [f'M{x} 122 L{x} 140' for x in (224, 236, 248)] + [f'M192 {y} L208 {y}' for y in (156, 170, 184)])
_trna = (
    z(1, 'nie', '<path class="l" style="stroke-width:3.2" d="M190 26 L190 120 M210 26 L210 120"/>')
    + k('nie', f'<path class="l" style="stroke-width:3.2" d="{_t_stem}"/>')
    + z(5, 'neu', *(f'<path class="l" style="stroke-width:1.4;opacity:.7" d="{d}"/>' for d in _szczeble))
    + z(3, 'zie', '<circle class="l" style="stroke-width:3.2;fill:none" cx="116" cy="131" r="26"/>')
    + z(4, 'pom', '<circle class="l" style="stroke-width:3.2;fill:none" cx="284" cy="131" r="26"/>')
    + k('nie', '<circle class="l" style="stroke-width:3.2;fill:none" cx="200" cy="228" r="28"/>')
    + z(2, 'cze', *(f'<rect class="w" x="{x - 6}" y="250" width="12" height="12" rx="2"/>' for x in (186, 200, 214)))
    + z(0, 'zol', *(f'<circle class="p" cx="{x}" cy="{y}" r="5"/>' for x, y in ((214, 18), (222, 10), (232, 6))))
    + tekst(250, 14, '3′', 'tx-m', 'start') + tekst(178, 30, '5′', 'tx-m', 'end')
)
NOWE['Budowa tRNA'] = dict(svg=_trna, znaczniki=zn(
    (222, 10, 'Miejsce przyłączenia aminokwasu (koniec 3′)', 'sekwencja CCA, tu wiąże się aminokwas'),
    (190, 70, 'Ramię akceptorowe', 'oba końce cząsteczki połączone w trzon'),
    (200, 256, 'Antykodon', 'komplementarny do kodonu w mRNA'),
    (116, 131, 'Pętla D', 'pętla po stronie końca 5′'),
    (284, 131, 'Pętla T', 'pętla po stronie końca 3′'),
    (164, 131, 'Wiązania wodorowe między zasadami', 'utrzymują kształt „liścia koniczyny”')))

# ---------- chromosom metafazowy ----------
_chL = 'M178 28 C186 70 192 96 194 110 C192 130 182 200 170 272'
_chr = (
    z(0, 'fio', f'<path class="l" style="stroke-width:34" d="{_chL}"/>', f'<path class="l" style="stroke-width:34" d="{lustro(_chL)}"/>',
      f'<path class="l" style="stroke:var(--kk);stroke-width:28" d="{_chL}"/>', f'<path class="l" style="stroke:var(--kk);stroke-width:28" d="{lustro(_chL)}"/>')
    + z(3, 'fio', *(f'<circle class="p" cx="{x}" cy="{y}" r="13"/>' for x, y in ((178, 28), (222, 28), (170, 272), (230, 272))))
    + z(1, 'neu', '<ellipse cx="200" cy="110" rx="12" ry="12" style="fill:transparent"/>')
    + z(2, 'pom', '<rect class="w" x="168" y="100" width="7" height="20" rx="2"/>', '<rect class="w" x="225" y="100" width="7" height="20" rx="2"/>')
    + z(4, 'neu', '<path class="l" style="stroke-width:1.8" d="M118 16 L110 16 L110 100 L118 100"/>')
    + z(5, 'neu', '<path class="l" style="stroke-width:1.8" d="M118 120 L110 120 L110 284 L118 284"/>')
)
NOWE['Chromosom metafazowy'] = dict(svg=_chr, znaczniki=zn(
    (183, 200, 'Chromatyda', 'jedna cząsteczka DNA'),
    (200, 110, 'Centromer (przewężenie pierwotne)', 'łączy chromatydy siostrzane'),
    (228, 110, 'Kinetochor', 'miejsce przyczepu włókien wrzeciona'),
    (230, 272, 'Telomer', 'chroni końce chromosomu'),
    (110, 58, 'Ramię krótkie (p)', 'część chromosomu nad centromerem'),
    (110, 200, 'Ramię długie (q)', 'część chromosomu pod centromerem')))

# ---------- widełki replikacyjne ----------
_wid = (
    z(1, 'neu', '<path class="l" style="stroke-width:3" d="M392 140 L262 140 M392 160 L262 160"/>', ''.join(f'<path class="l" style="stroke-width:1;opacity:.6" d="M{x} 142 L{x} 158"/>' for x in range(276, 392, 10)))
    + k('neu', '<path class="l" style="stroke-width:3" d="M262 140 C232 140 222 90 182 90 L10 90 M262 160 C232 160 222 210 182 210 L10 210"/>')
    + z(2, 'zie', strzalka([(14, 102), (160, 102)], 'zie', 3))
    + z(7, 'zie', strzalka([(98, 198), (26, 198)], 'zie', 3), strzalka([(196, 198), (174, 198)], 'zie', 3))
    + z(3, 'zie', strzalka([(162, 198), (112, 198)], 'zie', 3))
    + z(4, 'cze', *(f'<path class="l" style="stroke-width:5" d="M{a} 198 L{b} 198"/>' for a, b in ((86, 98), (150, 162), (186, 196))))
    + z(5, 'nie', '<ellipse class="w" cx="174" cy="102" rx="14" ry="10"/>', '<ellipse class="w" cx="22" cy="198" rx="12" ry="9"/>')
    + z(6, 'fio', *(f'<circle class="w" cx="{x}" cy="{y}" r="5"/>' for x, y in ((238, 174), (226, 190), (212, 202))))
    + z(0, 'pom', '<ellipse class="w" cx="258" cy="150" rx="13" ry="22"/>')
    + tekst(390, 132, '5′', 'tx-m', 'end') + tekst(390, 178, '3′', 'tx-m', 'end')
)
NOWE['Widełki replikacyjne'] = dict(svg=_wid, znaczniki=zn(
    (258, 150, 'Helikaza', 'rozplata podwójną helisę'),
    (330, 150, 'Nić macierzysta (podwójna helisa)', 'jeszcze nierozplecione DNA'),
    (90, 102, 'Nić wiodąca', 'synteza ciągła'),
    (130, 198, 'Fragment Okazakiego', 'odcinek nici opóźnionej'),
    (156, 198, 'Starter RNA', 'synteza przez prymazę'),
    (174, 102, 'Polimeraza DNA', 'dobudowuje nukleotydy do końca 3′'),
    (238, 174, 'Białka SSB', 'stabilizują pojedyncze nici'),
    (60, 198, 'Nić opóźniona', 'synteza nieciągła')))


# =================== porcja 6: wykresy i biochemia ===================
def bez(p0, p1, p2, p3, t):
    return tuple(round((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t ** 2 * c + t ** 3 * d, 1) for a, b, c, d in zip(p0, p1, p2, p3))


def osie(xl='czas', yl='liczebność', x0=50, y0=262, x1=384, y1=22):
    return (k('neu', f'<path class="l" style="stroke-width:1.6" d="M{x0} {y1} L{x0} {y0} L{x1} {y0}"/>', f'<polygon class="p" points="{x0},{y1 - 6} {x0 - 4},{y1 + 3} {x0 + 4},{y1 + 3}"/>', f'<polygon class="p" points="{x1 + 6},{y0} {x1 - 3},{y0 - 4} {x1 - 3},{y0 + 4}"/>')
            + tekst(x1, y0 + 22, xl, 'tx-m', 'end') + tekst(x0 + 8, y1 + 4, yl, 'tx-m', 'start'))


# ---------- krzywe wzrostu ----------
_J = ((50, 256), (200, 254), (290, 200), (330, 34))
_S = ((50, 256), (150, 252), (160, 88), (260, 84))
_kw2 = (
    osie()
    + z(3, 'nie', '<rect class="w" style="stroke:none;opacity:.55" x="122" y="40" width="64" height="222"/>')
    + z(2, 'neu', '<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M50 82 L384 82"/>')
    + z(0, 'cze', f'<path class="l" style="stroke-width:3" d="M{_J[0][0]} {_J[0][1]} C{_J[1][0]} {_J[1][1]} {_J[2][0]} {_J[2][1]} {_J[3][0]} {_J[3][1]}"/>')
    + z(1, 'nie', f'<path class="l" style="stroke-width:3" d="M{_S[0][0]} {_S[0][1]} C{_S[1][0]} {_S[1][1]} {_S[2][0]} {_S[2][1]} {_S[3][0]} {_S[3][1]} L384 83"/>')
)
NOWE['Krzywe wzrostu populacji'] = dict(svg=_kw2, znaczniki=zn(
    (*bez(*_J, .82), 'Wzrost wykładniczy (krzywa J)', 'nieograniczone zasoby'),
    (330, 84, 'Wzrost logistyczny (krzywa S)', 'opór środowiska'),
    (370, 82, 'Pojemność środowiska (K)', 'maksymalna liczebność możliwa do utrzymania'),
    (154, 240, 'Faza szybkiego wzrostu', 'największy przyrost liczebności w krótkim czasie')))

# ---------- krzywe przeżywania ----------
_t1 = ((50, 40), (250, 44), (330, 60), (350, 258))
_t3 = ((50, 40), (64, 200), (100, 246), (350, 252))
_kp = (
    osie('wiek', 'liczba osobników (log)')
    + z(0, 'cze', f'<path class="l" style="stroke-width:3" d="M{_t1[0][0]} {_t1[0][1]} C{_t1[1][0]} {_t1[1][1]} {_t1[2][0]} {_t1[2][1]} {_t1[3][0]} {_t1[3][1]}"/>')
    + z(1, 'nie', '<path class="l" style="stroke-width:3" d="M50 40 L350 256"/>')
    + z(2, 'zie', f'<path class="l" style="stroke-width:3" d="M{_t3[0][0]} {_t3[0][1]} C{_t3[1][0]} {_t3[1][1]} {_t3[2][0]} {_t3[2][1]} {_t3[3][0]} {_t3[3][1]}"/>')
)
NOWE['Krzywe przeżywania'] = dict(svg=_kp, znaczniki=zn(
    (*bez(*_t1, .55), 'Typ I', 'wysoka przeżywalność do starości — np. człowiek, słoń'),
    (230, 170, 'Typ II', 'stałe ryzyko śmierci — np. wiele ptaków'),
    (*bez(*_t3, .45), 'Typ III', 'ogromna śmiertelność młodych — np. ryby, ostrygi')))


# ---------- typy doboru ----------
def dzwon(x0, x1, mus, s, h, base=228):
    pts = []
    for i in range(61):
        x = x0 + (x1 - x0) * i / 60
        y = base - sum(hh * math.exp(-((x - m) / s) ** 2 / 2) for m, hh in zip(mus, h if isinstance(h, list) else [h] * len(mus)))
        pts.append(f'{x:.1f} {y:.1f}')
    return 'M' + ' L'.join(pts)


_pan = [(14, 128), (142, 256), (270, 386)]
_przed = ''.join(f'<path class="l" style="stroke-width:1.8;stroke-dasharray:5 4" d="{dzwon(a, b, [(a + b) / 2], 20, 90)}"/>' for a, b in _pan)
_do = (
    k('neu', *(f'<path class="l" style="stroke-width:1.4" d="M{a} 228 L{b} 228"/>' for a, b in _pan))
    + z(3, 'neu', _przed)
    + z(0, 'zie', f'<path class="l" style="stroke-width:3" d="{dzwon(14, 128, [71], 11, 150)}"/>')
    + z(1, 'nie', f'<path class="l" style="stroke-width:3" d="{dzwon(142, 256, [222], 18, 96)}"/>')
    + z(2, 'pom', f'<path class="l" style="stroke-width:3" d="{dzwon(270, 386, [298, 358], 11, 82)}"/>')
    + tekst(71, 254, 'A', 'tx-b') + tekst(199, 254, 'B', 'tx-b') + tekst(328, 254, 'C', 'tx-b')
)
NOWE['Typy doboru naturalnego'] = dict(svg=_do, znaczniki=zn(
    (71, 78, 'Dobór stabilizujący', 'eliminuje skrajne fenotypy'),
    (222, 132, 'Dobór kierunkowy', 'przesuwa średnią wartość cechy'),
    (298, 146, 'Dobór rozrywający', 'faworyzuje oba skrajne fenotypy'),
    (176, 186, 'Rozkład cechy przed doborem', 'linia przerywana')))

# ---------- piramida ekologiczna ----------
_poz = [('zie', 360, 216), ('zol', 264, 166), ('pom', 168, 116), ('cze', 80, 66)]
_pir = ''.join(z(i, kol, f'<rect class="w" x="{200 - w / 2}" y="{y}" width="{w}" height="42" rx="6"/>') for i, (kol, w, y) in enumerate(_poz))
_pir += z(4, 'neu', strzalka([(372, 214), (372, 187), (338, 187)], 'neu', 2.2), strzalka([(324, 164), (324, 137), (290, 137)], 'neu', 2.2), strzalka([(276, 114), (276, 87), (246, 87)], 'neu', 2.2))
NOWE['Piramida ekologiczna'] = dict(viewBox='0 50 400 220', svg=_pir, znaczniki=zn(
    (200, 237, 'Producenci', 'rośliny, glony, sinice'),
    (200, 187, 'Konsumenci I rzędu', 'roślinożercy'),
    (200, 137, 'Konsumenci II rzędu', 'drapieżniki'),
    (200, 87, 'Konsumenci III rzędu', 'drapieżniki szczytowe'),
    (372, 200, 'Przekazanie energii na wyższy poziom', 'ok. 10%, reszta to ciepło z oddychania')))


# ---------- woda ----------
def czasteczka(ox, oy, a):
    """Cząsteczka H2O: tlen w (ox, oy), wodory pod kątem a ± 52°, wiązanie 40."""
    hs = [pt(ox, oy, 40, a - 52), pt(ox, oy, 40, a + 52)]
    return hs


_mol = [(200, 146, 90), (284, 226, 40), (116, 226, 140), (200, 50, 60)]
_H = [czasteczka(*m) for m in _mol]


def _do_o(h, j):
    o = _mol[j][:2]
    d = math.dist(h, o)
    return (h, (round(o[0] + (h[0] - o[0]) * 21 / d, 1), round(o[1] + (h[1] - o[1]) * 21 / d, 1)))


_hb = [_do_o(_H[0][0], 1), _do_o(_H[0][1], 2), _do_o(_H[3][1], 0)]
_wod = (
    z(2, 'nie', *(f'<path class="l" style="stroke-width:2;stroke-dasharray:4 4" d="M{a[0]} {a[1]} L{b[0]} {b[1]}"/>' for a, b in _hb))
    + z(3, 'neu', *(f'<path class="l" style="stroke-width:4" d="M{ox} {oy} L{h[0]} {h[1]}"/>' for (ox, oy, _), hs in zip(_mol, _H) for h in hs))
    + z(0, 'cze', *(f'<circle class="w" cx="{ox}" cy="{oy}" r="18"/>' for ox, oy, _ in _mol))
    + z(1, 'neu', *(f'<circle class="w" style="fill:var(--surface)" cx="{h[0]}" cy="{h[1]}" r="10"/>' for hs in _H for h in hs))
    + k('neu', *(tekst(ox, oy + 5, 'O', 'tx-b') for ox, oy, _ in _mol), *(tekst(h[0], h[1] + 5, 'H', 'tx-b') for hs in _H for h in hs))
)
_cov = pt(_mol[3][0], _mol[3][1], 24, _mol[3][2] - 52)
NOWE['Wiązania wodorowe między cząsteczkami wody'] = dict(viewBox='0 0 400 280', svg=_wod, znaczniki=zn(
    (284, 226, 'Atom tlenu', 'częściowy ładunek ujemny (δ−)'),
    (*_H[2][1], 'Atom wodoru', 'częściowy ładunek dodatni (δ+)'),
    (round((_hb[0][0][0] + _hb[0][1][0]) / 2, 1), round((_hb[0][0][1] + _hb[0][1][1]) / 2, 1), 'Wiązanie wodorowe', 'słabe, ale liczne — kohezja, wysokie ciepło właściwe'),
    (*_cov, 'Wiązanie kowalencyjne spolaryzowane', 'łączy O i H w cząsteczce')))

# ---------- poziomy struktury białka ----------
_I = ''.join(f'<circle class="w" cx="{30 + 22 * i}" cy="{70 + (8 if i % 2 else -8)}" r="9"/>' for i in range(8))
_II = '<path class="l" style="stroke-width:4" d="M224 110 ' + ' '.join(f'C{240 + 22 * i} 30 {250 + 22 * i} 30 {252 + 22 * i} 70 S{262 + 22 * i} 110 {268 + 22 * i} 110' for i in range(6)) + '"/>'
_II = '<path class="l" style="stroke-width:4" d="M224 70 ' + ''.join(f' c6 -40 16 -40 16 0 s10 40 16 0' for i in range(5)) + '"/>' + ''.join(f'<path class="l" style="stroke-width:1.2;stroke-dasharray:2 2;opacity:.7" d="M{232 + 32 * i} 52 L{232 + 32 * i} 88"/>' for i in range(5))
_III = '<path class="l" style="stroke-width:4" d="M40 168 C20 200 60 240 100 222 C140 204 90 180 120 164 C150 148 170 200 150 230 C130 260 70 260 54 236 M120 164 C110 140 70 140 64 170"/>'
_pod = lambda x, y, r: f'<path class="w" d="M{x - 30} {y} C{x - 34} {y - 30} {x + 4} {y - 34} {x + 18} {y - 22} C{x + 34} {y - 8} {x + 28} {y + 24} {x + 6} {y + 26} C{x - 14} {y + 28} {x - 28} {y + 18} {x - 30} {y} Z" transform="rotate({r} {x} {y})"/>'
_bia = (
    z(0, 'nie', _I) + z(1, 'zie', _II) + z(2, 'pom', _III)
    + z(3, 'neu', f'<g class="k-pom">{_pod(266, 172, 0)}{_pod(330, 230, 180)}</g><g class="k-fio">{_pod(330, 172, 90)}{_pod(266, 230, -90)}</g>')
    + z(4, 'cze', *(f'<rect class="p" x="{x - 5}" y="{y - 5}" width="10" height="10" rx="2"/>' for x, y in ((266, 172), (330, 172), (266, 230), (330, 230))))
    + k('neu', '<path class="l" style="stroke-width:1;opacity:.35" d="M200 20 L200 262 M10 134 L390 134"/>')
)
NOWE['Poziomy struktury białka'] = dict(viewBox='0 0 400 270', svg=_bia, znaczniki=zn(
    (96, 62, 'Struktura I-rzędowa', 'sekwencja aminokwasów'),
    (296, 70, 'Struktura II-rzędowa (α-helisa)', 'wiązania wodorowe w szkielecie łańcucha'),
    (100, 222, 'Struktura III-rzędowa', 'przestrzenne pofałdowanie łańcucha'),
    (298, 200, 'Struktura IV-rzędowa', 'kilka łańcuchów, np. hemoglobina'),
    (330, 230, 'Grupa prostetyczna (hem)', 'niebiałkowa część białka złożonego')))


# ---------- tłuszcz i fosfolipid ----------
def zyg(x0, y, n, kink=None, dx=12, a=6):
    pts, x, yy, kier = [], x0, y, 0
    for i in range(n + 1):
        if kink is not None and i == kink:
            kier = 1
        pts.append((x, yy + (a if i % 2 else -a)))
        x += dx
        yy += kier * 7
    return 'M' + ' L'.join(f'{p[0]} {p[1]}' for p in pts)


def zygv(x, y0, n, kink=None, dy=12, a=6):
    pts, y, xx, kier = [], y0, x, 0
    for i in range(n + 1):
        if kink is not None and i == kink:
            kier = 1
        pts.append((xx + (a if i % 2 else -a), y))
        y += dy
        xx += kier * 7
    return 'M' + ' L'.join(f'{p[0]} {p[1]}' for p in pts)


_lip = (
    z(0, 'zol', '<rect class="w" x="30" y="48" width="26" height="160" rx="8"/>')
    + z(2, 'nie', f'<path class="l" style="stroke-width:2.6" d="{zyg(76, 70, 12)}"/>', f'<path class="l" style="stroke-width:2.6" d="{zyg(76, 128, 12)}"/>')
    + z(3, 'pom', f'<path class="l" style="stroke-width:2.6" d="{zyg(76, 186, 12, kink=6)}"/>', '<circle class="p" cx="148" cy="192" r="4"/>')
    + z(1, 'cze', *(f'<circle class="w" cx="66" cy="{y}" r="7"/>' for y in (70, 128, 186)))
    + z(4, 'fio', '<circle class="w" cx="300" cy="60" r="28"/>', '<rect class="w" x="290" y="86" width="20" height="18" rx="4"/>')
    + z(5, 'zol', f'<path class="l" style="stroke-width:2.6" d="{zygv(286, 110, 10)}"/>', f'<path class="l" style="stroke-width:2.6" d="{zygv(314, 110, 10, kink=5)}"/>')
    + tekst(110, 240, 'tłuszcz właściwy', 'tx-m') + tekst(300, 240, 'fosfolipid', 'tx-m')
)
NOWE['Tłuszcz właściwy i fosfolipid'] = dict(viewBox='0 0 400 250', svg=_lip, znaczniki=zn(
    (43, 100, 'Glicerol', 'trójwęglowy alkohol — szkielet cząsteczki'),
    (66, 128, 'Wiązanie estrowe', 'łączy glicerol z kwasem tłuszczowym'),
    (130, 70, 'Kwas tłuszczowy nasycony', 'proste łańcuchy'),
    (148, 192, 'Kwas tłuszczowy nienasycony', 'wiązanie podwójne — zagięcie łańcucha'),
    (300, 60, 'Hydrofilowa główka', 'reszta fosforanowa z grupą polarną'),
    (286, 170, 'Hydrofobowe ogony', 'dwa kwasy tłuszczowe')))

# ---------- hamowanie enzymów ----------
_enz = 'M30 180 L30 112 Q30 92 50 92 L80 92 L90 114 L110 114 L120 92 L150 92 Q170 92 170 112 L170 180 Z'
_enz2 = 'M230 180 L230 112 Q230 92 250 92 L278 92 L296 108 L304 100 L322 92 L350 92 Q370 92 370 112 L370 128 L360 140 L370 152 L370 180 Z'
_sub = lambda dx, dy: f'<polygon class="w" points="{82 + dx},{32 + dy} {118 + dx},{32 + dy} {108 + dx},{54 + dy} {92 + dx},{54 + dy}"/>'
_ham = (
    z(0, 'nie', f'<path class="w" d="{_enz}"/>', f'<path class="w" d="{_enz2}"/>')
    + z(1, 'cze', '<path class="w" d="M80 74 Q100 62 120 74 L118 92 L108 112 L92 112 L82 92 Z"/>')
    + z(2, 'zie', _sub(0, 0), _sub(200, 0))
    + z(3, 'pom', '<circle class="w" cx="370" cy="140" r="12"/>')
    + z(4, 'neu', '<rect x="274" y="86" width="52" height="26" style="fill:transparent;stroke:var(--text-2);stroke-width:1.2;stroke-dasharray:3 3"/>')
    + tekst(100, 206, 'kompetycyjne', 'tx-m') + tekst(300, 206, 'niekompetycyjne', 'tx-m')
)
NOWE['Hamowanie kompetycyjne i niekompetycyjne'] = dict(viewBox='0 10 400 210', svg=_ham, znaczniki=zn(
    (100, 150, 'Enzym', 'białko katalizujące reakcję'),
    (100, 92, 'Inhibitor kompetycyjny w centrum aktywnym', 'podobny do substratu'),
    (100, 42, 'Substrat', 'nie może wejść do centrum aktywnego'),
    (370, 140, 'Inhibitor niekompetycyjny', 'wiąże się poza centrum aktywnym'),
    (300, 99, 'Zmienione centrum aktywne', 'substrat do niego nie pasuje')))
