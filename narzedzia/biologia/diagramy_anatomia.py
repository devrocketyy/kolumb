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
