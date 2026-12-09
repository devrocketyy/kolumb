# Rysunki geografii w stylu v2 (wspólny styl: narzedzia/biologia/styl_schematow.py).
# NOWE[tytuł] = dict(svg, piny=[(x, y), ...]) — kolejność pinów = kolejność znaczników w JSON (nazwy i opisy zostają);
# numer pinu = data-z struktury. Wstawianie: python3 narzedzia/geografia/wstaw_v2.py
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'biologia'))
from styl_schematow import strzalka, tekst  # noqa: E402
from diagramy_anatomia import z, k, pt, bez, osie  # noqa: E402

NOWE = {}


def S(t, svg, *piny):
    NOWE[t] = dict(svg=svg, piny=list(piny))


def ar(pts, kol='neu', gr=2.6, flow=False):
    return strzalka(pts, kol, gr, False, flow)


def niebo(y1=300):
    return f'<rect style="fill:var(--sch-cyto)" x="0" y="0" width="400" height="{y1}"/>'


def grunt(d, kol='zie'):
    return k(kol, f'<path class="w" d="{d}"/>')


def chmura(cx, cy, s=1.0, kol='neu'):
    d = (f'M{cx - 30 * s:.1f} {cy + 16 * s:.1f} a{11 * s:.1f} {11 * s:.1f} 0 0 1 {2 * s:.1f} {-21 * s:.1f} '
         f'a{16 * s:.1f} {16 * s:.1f} 0 0 1 {29 * s:.1f} {-9 * s:.1f} a{12 * s:.1f} {12 * s:.1f} 0 0 1 {23 * s:.1f} {12 * s:.1f} '
         f'a{9 * s:.1f} {9 * s:.1f} 0 0 1 {6 * s:.1f} {18 * s:.1f}Z')
    return f'<g class="k-{kol}"><path class="l" style="fill:var(--surface);stroke-width:2;stroke-linejoin:round" d="{d}"/></g>'


def deszcz(x0, x1, y0, y1, kol='nie', krok=10):
    return k(kol, ''.join(f'<path class="l" style="stroke-width:1.6" d="M{x} {y0} L{x - 5} {y1}"/>' for x in range(x0, x1 + 1, krok)))


def front(pts, typ, kol):
    """Linia frontu z sygnaturami: typ 'c' trójkąty, 'w' półkola (po lewej stronie kierunku pts)."""
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    o = f'<path class="l" style="stroke-width:3" d="{d}"/>'
    seg = list(zip(pts, pts[1:]))
    for (x0, y0), (x1, y1) in seg:
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        nx, ny = uy, -ux
        n = int(L // 34)
        for i in range(n):
            t = (i + .5) * L / n
            cx, cy = x0 + ux * t, y0 + uy * t
            if typ == 'c':
                o += f'<polygon class="p" style="stroke:none" points="{cx - ux * 7:.1f},{cy - uy * 7:.1f} {cx + ux * 7:.1f},{cy + uy * 7:.1f} {cx + nx * 10:.1f},{cy + ny * 10:.1f}"/>'
            else:
                o += f'<path class="p" style="stroke:none" d="M{cx - ux * 7:.1f} {cy - uy * 7:.1f} A7 7 0 0 1 {cx + ux * 7:.1f} {cy + uy * 7:.1f}Z"/>'
    return f'<g class="k-{kol}">{o}</g>'


def dom(x, y, h=18, w=16, komin=True):
    o = f'<path class="w" d="M{x} {y} L{x} {y - h} L{x + w / 2} {y - h - 8} L{x + w} {y - h} L{x + w} {y}Z"/>'
    if komin:
        o += f'<rect class="w" x="{x + w - 6}" y="{y - h - 12}" width="4" height="10"/>'
    return o


def slonce(x, y, r=16):
    return k('zol', f'<circle class="w" cx="{x}" cy="{y}" r="{r}"/>', ''.join(f'<path class="l" style="stroke-width:2" d="M{pt(x, y, r + 5, a)[0]:.1f} {pt(x, y, r + 5, a)[1]:.1f} L{pt(x, y, r + 11, a)[0]:.1f} {pt(x, y, r + 11, a)[1]:.1f}"/>' for a in range(0, 360, 45)))


def pas(y0, y1, kol, op=1):
    return k(kol, f'<rect class="w" style="stroke:none;opacity:{op}" x="0" y="{y0}" width="400" height="{y1 - y0}"/>')


def kres(y, kol='neu', x0=0, x1=400):
    return k(kol, f'<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M{x0} {y} L{x1} {y}"/>')


# ================= ATMOSFERA =================
S('Inwersja temperatury i smog w dolinie',
  niebo()
  + z(1, 'cze', '<rect class="w" style="stroke:none;opacity:.7" x="0" y="140" width="400" height="34"/>', '<path class="l" style="stroke-width:1.4;stroke-dasharray:6 4" d="M0 140 L400 140 M0 174 L400 174"/>')
  + z(0, 'pom', '<path class="w" style="stroke:none;opacity:.55" d="M96 176 L304 176 L262 250 L138 250Z"/>')
  + grunt('M0 120 L70 120 L150 250 L250 250 L330 120 L400 120 L400 300 L0 300Z')
  + z(2, 'neu', dom(160, 250), dom(184, 250, 22), dom(212, 250), '<path class="l" style="stroke-width:1.4;opacity:.6" d="M174 224 C170 210 182 200 176 186 M200 216 C196 202 208 192 202 178 M222 224 C218 210 230 200 224 186"/>')
  + k('neu', '<path class="l" style="stroke-width:1.4" d="M300 20 L300 108 L392 108"/>') + tekst(300, 14, 'wysokość', 'tx-m') + tekst(390, 100, 't', 'tx-m', 'end')
  + z(3, 'cze', '<path class="l" style="stroke-width:3;fill:none" d="M310 104 L360 72 L330 40 L318 22"/>'),
  (200, 214), (60, 157), (198, 234), (345, 66))

S('Bilans promieniowania słonecznego',
  niebo() + pas(250, 300, 'zie') + k('nie', '<rect class="w" style="stroke:none;opacity:.6" x="0" y="56" width="400" height="194"/>')
  + tekst(392, 72, 'atmosfera', 'tx-m', 'end')
  + slonce(40, 32)
  + z(0, 'zol', ar([(60, 50), (165, 246)], 'zol', 5))
  + chmura(268, 112, 1.4)
  + z(1, 'nie', ar([(250, 98), (300, 26)], 'nie', 3.2)) + tekst(314, 28, '20', 'tx-b', 'start')
  + z(2, 'fio', ar([(112, 146), (72, 116)], 'fio', 2), ar([(112, 146), (152, 120)], 'fio', 2), ar([(112, 146), (88, 176)], 'fio', 2)) + tekst(60, 176, '6', 'tx-b')
  + z(3, 'pom', ar([(190, 248), (232, 182)], 'pom', 2.2)) + tekst(242, 178, '4', 'tx-b', 'start')
  + z(4, 'cze', '<path class="l" style="stroke-width:2.4;fill:none" d="M120 262 q6 8 0 16 q-6 8 0 16 M150 262 q6 8 0 16 q-6 8 0 16 M180 262 q6 8 0 16 q-6 8 0 16"/>') + tekst(206, 286, '50', 'tx-b', 'start')
  + tekst(98, 34, '100', 'tx-b', 'start'),
  (80, 90), (276, 62), (112, 146), (212, 214), (150, 278))

S('Miejska wyspa ciepła (profil temperatury)',
  osie('odległość od centrum', 'temperatura')
  + z(2, 'zie', *(f'<circle class="w" cx="{x}" cy="248" r="9"/><path class="l" d="M{x} 257 L{x} 262"/>' for x in (70, 92, 336, 358)))
  + z(1, 'neu', *(f'<rect class="w" x="{x}" y="{262 - h}" width="18" height="{h}"/>' for x, h in ((126, 22), (148, 36), (170, 54), (192, 66), (214, 50), (236, 34), (258, 20))))
  + k('cze', '<path class="l" style="stroke-width:3;fill:none" d="M60 190 C110 188 140 150 170 110 C185 92 200 86 210 86"/>')
  + z(3, 'cze', '<path class="l" style="stroke-width:3;fill:none" d="M210 86 C230 86 250 110 270 150 C300 190 330 192 380 192"/>')
  + z(0, 'cze', '<circle class="p" cx="206" cy="86" r="7"/>'),
  (206, 86), (192, 214), (81, 248), (284, 170))

S('Cyrkulacja Walkera nad Pacyfikiem (warunki normalne)',
  niebo() + k('nie', '<rect class="w" style="stroke:none" x="0" y="200" width="400" height="100"/>')
  + k('cze', '<path class="w" style="stroke:none;opacity:.9" d="M0 200 L250 200 C200 214 120 226 0 236Z"/>')
  + grunt('M352 300 L352 196 L372 160 L400 150 L400 300Z', 'pom')
  + chmura(90, 56, 1.3) + deszcz(70, 116, 76, 100)
  + z(0, 'cze', ar([(90, 190), (90, 92)], 'cze', 3.2))
  + z(4, 'neu', ar([(108, 40), (300, 40)], 'neu', 2.6))
  + z(1, 'nie', ar([(320, 54), (320, 176)], 'nie', 3.2))
  + z(2, 'zie', ar([(300, 186), (116, 186)], 'zie', 3.2))
  + z(3, 'nie', ar([(300, 290), (330, 214)], 'nie', 2.6))
  + tekst(40, 30, 'niż', 'tx-b') + tekst(360, 30, 'wyż', 'tx-b') + tekst(60, 226, 'ciepła woda', 'tx-m') + tekst(290, 270, 'zimna', 'tx-m'),
  (90, 140), (320, 114), (208, 186), (316, 252), (204, 40))

S('Fen — przekrój przez góry',
  niebo() + grunt('M0 262 L40 262 L200 72 L360 262 L400 262 L400 300 L0 300Z')
  + kres(160, 'neu', 0, 120) + tekst(4, 154, '1200 m', 'tx-m', 'start')
  + z(0, 'nie', ar([(30, 244), (104, 168)], 'nie', 3))
  + z(1, 'neu', chmura(140, 134, 1), chmura(170, 100, .9), deszcz(118, 150, 150, 178))
  + z(2, 'neu', '<circle class="p" cx="200" cy="72" r="6"/>')
  + z(3, 'pom', ar([(214, 82), (338, 230)], 'pom', 3))
  + z(4, 'cze', ar([(312, 278), (396, 278)], 'cze', 3.6))
  + tekst(30, 280, '10°C', 'tx-b') + tekst(78, 154, '5°C', 'tx-b', 'end'),
  (67, 206), (150, 120), (200, 72), (276, 156), (354, 278))

S('Warstwy atmosfery i zmiana temperatury',
  pas(22, 70, 'fio', .35) + pas(70, 130, 'nie', .25) + pas(130, 200, 'nie', .55) + pas(200, 262, 'zie', .5)
  + z(2, 'fio', '<rect class="w" style="stroke:none" x="50" y="150" width="334" height="26"/>')
  + osie('temperatura', 'wysokość')
  + tekst(380, 236, 'troposfera', 'tx-m', 'end') + tekst(380, 196, 'stratosfera', 'tx-m', 'end') + tekst(380, 124, 'mezosfera', 'tx-m', 'end') + tekst(380, 64, 'termosfera', 'tx-m', 'end')
  + z(1, 'neu', '<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M50 200 L384 200"/>')
  + z(3, 'neu', '<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M50 130 L384 130"/>')
  + z(4, 'neu', '<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M50 70 L384 70"/>')
  + k('cze', '<path class="l" style="stroke-width:3;fill:none" d="M170 262 L90 200 L170 130 L70 70 L230 24"/>')
  + z(0, 'cze', '<circle class="p" cx="170" cy="262" r="6"/>')
  + z(5, 'zie', '<path class="l" style="stroke-width:3;fill:none;opacity:.85" d="M280 56 q8 -14 0 -26 M296 58 q8 -14 0 -28 M312 56 q8 -14 0 -26"/>'),
  (170, 262), (90, 200), (200, 163), (170, 130), (70, 70), (296, 42))

S('Cyrkulacja atmosferyczna',
  k('nie', '<circle class="w" cx="200" cy="150" r="128"/>')
  + z(2, 'cze', '<rect class="w" style="stroke:none" x="74" y="140" width="252" height="20"/>')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.7" d="M88 86 L312 86 M88 214 L312 214 M138 40 L262 40 M138 260 L262 260"/>')
  + k('nie', '<circle class="l" style="fill:none;stroke-width:2" cx="200" cy="150" r="128"/>')
  + z(0, 'nie', ar([(186, 100), (154, 130)], 'nie', 2.6), ar([(280, 100), (248, 130)], 'nie', 2.6))
  + z(1, 'nie', ar([(186, 200), (154, 170)], 'nie', 2.6), ar([(280, 200), (248, 170)], 'nie', 2.6))
  + z(3, 'zie', ar([(140, 76), (178, 54)], 'zie', 2.6), ar([(220, 76), (258, 54)], 'zie', 2.6))
  + z(4, 'fio', ar([(232, 34), (182, 34)], 'fio', 2.4))
  + tekst(340, 154, 'N 0°', 'tx-m', 'start') + tekst(318, 90, 'W 30°', 'tx-m', 'start') + tekst(270, 44, 'N 60°', 'tx-m', 'start') + tekst(318, 218, 'W 30°', 'tx-m', 'start'),
  (170, 115), (170, 185), (110, 150), (198, 64), (206, 34))

S('Wiatr a izobary: siły kształtujące kierunek wiatru (półkula N)',
  niebo()
  + k('neu', '<path class="l" style="stroke-width:2" d="M20 70 L380 70 M20 230 L380 230"/>') + tekst(380, 62, '1000 hPa', 'tx-m', 'end') + tekst(380, 252, '1010 hPa', 'tx-m', 'end')
  + tekst(40, 40, 'NIŻ', 'tx-b', 'start') + tekst(40, 280, 'WYŻ', 'tx-b', 'start')
  + z(0, 'cze', ar([(80, 214), (80, 92)], 'cze', 3, False))
  + k('neu', '<circle class="p" cx="80" cy="214" r="5"/>')
  + z(1, 'fio', ar([(80, 160), (150, 160)], 'fio', 3, False))
  + z(2, 'nie', ar([(190, 222), (248, 82)], 'nie', 3.4))
  + z(3, 'zie', ar([(276, 150), (384, 150)], 'zie', 3.4)),
  (80, 120), (124, 160), (219, 152), (330, 150))

S('Ruch powietrza w niżu i wyżu (przekrój pionowy)',
  niebo() + pas(248, 300, 'zie') + chmura(110, 92, 1.2)
  + z(0, 'cze', ar([(110, 236), (110, 112)], 'cze', 3.4))
  + z(1, 'nie', ar([(20, 236), (90, 236)], 'nie', 2.8), ar([(200, 236), (130, 236)], 'nie', 2.8))
  + z(2, 'nie', ar([(290, 70), (290, 230)], 'nie', 3.4))
  + z(3, 'zie', ar([(276, 238), (210, 238)], 'zie', 2.8), ar([(304, 238), (380, 238)], 'zie', 2.8))
  + z(4, 'neu', ar([(134, 48), (270, 48)], 'neu', 2.6))
  + tekst(110, 278, 'NIŻ', 'tx-b') + tekst(290, 278, 'WYŻ', 'tx-b'),
  (110, 176), (52, 236), (290, 150), (344, 238), (202, 48))

S('Chmura burzowa Cumulonimbus (przekrój)',
  niebo() + pas(270, 300, 'zie')
  + kres(34, 'neu', 0, 400) + tekst(6, 28, 'tropopauza', 'tx-m', 'start')
  + z(1, 'neu', '<path class="w" d="M150 76 L104 44 L340 40 L262 76Z"/>')
  + k('neu', '<path class="w" d="M120 240 C96 214 114 186 138 182 C126 150 144 112 166 92 L160 74 L262 74 C252 104 270 138 280 168 C306 180 304 226 286 240Z"/>')
  + z(0, 'cze', ar([(186, 262), (186, 92)], 'cze', 3.4))
  + z(2, 'nie', ar([(244, 100), (244, 232)], 'nie', 3.4))
  + z(3, 'nie', deszcz(224, 286, 246, 268, 'nie', 8), *(f'<circle class="w" cx="{x}" cy="{y}" r="3"/>' for x, y in ((232, 258), (256, 262), (276, 254))))
  + z(4, 'zol', '<path class="w" style="stroke-linejoin:round" d="M122 200 L104 232 L118 232 L100 268 L132 226 L118 226 L132 200Z"/>'),
  (186, 176), (222, 54), (244, 166), (256, 258), (116, 234))

S('Bryza dzienna i nocna',
  k('neu', '<rect style="fill:var(--sch-cyto)" x="0" y="0" width="400" height="146"/>', '<rect style="fill:color-mix(in srgb,var(--text) 12%,var(--surface))" x="0" y="154" width="400" height="146"/>')
  + grunt('M0 120 L210 120 L210 146 L0 146Z') + k('nie', '<rect class="w" x="210" y="126" width="190" height="20"/>')
  + grunt('M0 274 L210 274 L210 300 L0 300Z') + k('nie', '<rect class="w" x="210" y="280" width="190" height="20"/>')
  + slonce(370, 28, 12) + k('zol', '<path class="w" d="M372 168 A16 16 0 1 0 386 190 A12 12 0 1 1 372 168Z"/>')
  + tekst(12, 22, 'dzień', 'tx-b', 'start') + tekst(12, 176, 'noc', 'tx-b', 'start')
  + z(0, 'cze', ar([(100, 108), (100, 40)], 'cze', 3))
  + k('neu', ar([(110, 30), (290, 30)], 'neu', 2), ar([(300, 40), (300, 104)], 'neu', 2))
  + z(1, 'nie', ar([(290, 112), (120, 112)], 'nie', 3.2))
  + z(2, 'cze', ar([(300, 262), (300, 196)], 'cze', 3))
  + k('neu', ar([(290, 186), (110, 186)], 'neu', 2), ar([(100, 196), (100, 258)], 'neu', 2))
  + z(3, 'zie', ar([(110, 266), (290, 266)], 'zie', 3.2)),
  (100, 74), (205, 112), (300, 229), (200, 266))

S('Komórka Hadleya (przekrój pionowy)',
  niebo() + pas(250, 300, 'pom') + k('zie', '<rect class="w" style="stroke:none" x="0" y="250" width="130" height="50"/>')
  + chmura(60, 96, 1.2) + deszcz(40, 84, 114, 140)
  + z(0, 'cze', ar([(60, 236), (60, 120)], 'cze', 3.4))
  + z(1, 'neu', ar([(84, 44), (318, 44)], 'neu', 3))
  + z(2, 'pom', ar([(340, 64), (340, 222)], 'pom', 3.4))
  + z(3, 'nie', ar([(318, 236), (86, 236)], 'nie', 3.4))
  + tekst(60, 284, '0°', 'tx-b') + tekst(340, 284, '30°N', 'tx-b') + slonce(370, 110, 10),
  (60, 180), (200, 44), (340, 146), (200, 236))

S('Front ciepły i front chłodny',
  niebo()
  + z(5, 'cze', '<path class="w" style="stroke:none;opacity:.8" d="M140 262 Q70 150 10 120 L10 40 L400 40 L400 100 L180 262Z"/>')
  + k('nie', '<path class="w" style="stroke:none" d="M0 262 L0 116 Q70 150 140 262Z"/>', '<path class="w" style="stroke:none" d="M400 262 L400 100 L180 262Z"/>')
  + z(0, 'nie', '<path class="l" style="stroke-width:3.4;fill:none" d="M4 116 Q70 150 140 262"/>')
  + z(2, 'cze', '<path class="l" style="stroke-width:3.4" d="M180 262 L400 100"/>')
  + z(1, 'neu', '<path class="w" d="M90 140 C80 110 96 92 108 84 L96 66 L176 64 L140 84 C160 100 166 124 150 140Z"/>')
  + z(3, 'neu', '<path class="w" d="M214 196 C226 170 280 140 330 128 C356 124 360 144 340 150 C300 164 262 190 240 206Z"/>')
  + z(4, 'neu', '<path class="l" style="stroke-width:2;fill:none" d="M330 66 q14 -10 30 -6 M344 78 q14 -10 30 -6 M318 56 q10 -8 22 -6"/>')
  + deszcz(96, 140, 146, 170) + deszcz(220, 300, 208, 236, 'nie', 12) + grunt('M0 262 L400 262 L400 300 L0 300Z')
  + k('neu', ar([(22, 280), (56, 280)], 'neu', 2), ar([(310, 280), (344, 280)], 'neu', 2)),
  (60, 160), (124, 104), (232, 224), (280, 160), (346, 66), (170, 180))

S('Cyklon tropikalny w przekroju',
  niebo() + k('nie', '<rect class="w" x="0" y="256" width="400" height="44"/>')
  + z(0, 'neu', '<path class="l" style="stroke-width:1.4;stroke-dasharray:4 4;fill:none" d="M186 60 L192 250 M214 60 L208 250"/>')
  + z(1, 'neu', '<path class="w" d="M184 250 C176 200 178 120 168 66 L140 66 C150 120 140 200 140 250Z"/>', '<path class="w" d="M216 250 C224 200 222 120 232 66 L260 66 C250 120 260 200 260 250Z"/>')
  + z(4, 'neu', chmura(90, 170, 1), chmura(310, 170, 1), chmura(40, 200, .8), chmura(360, 200, .8))
  + z(2, 'nie', ar([(16, 244), (126, 244)], 'nie', 3), ar([(384, 244), (274, 244)], 'nie', 3))
  + z(3, 'pom', ar([(150, 44), (30, 44)], 'pom', 3), ar([(250, 44), (370, 44)], 'pom', 3)),
  (200, 156), (154, 150), (70, 244), (90, 44), (310, 170))

S('Front zokludowany (przekrój)',
  niebo() + k('cze', '<rect class="w" style="stroke:none;opacity:.8" x="0" y="30" width="400" height="232"/>')
  + z(1, 'nie', '<path class="w" style="stroke:none" d="M0 262 L0 92 Q120 100 200 142 Q186 200 200 262Z"/>')
  + z(3, 'fio', '<path class="w" style="stroke:none" d="M400 262 L400 110 Q290 116 200 142 Q186 200 200 262Z"/>')
  + k('neu', '<path class="l" style="stroke-width:2;fill:none" d="M0 92 Q120 100 200 142 Q290 116 400 110 M200 142 Q186 200 200 262"/>')
  + z(2, 'neu', chmura(160, 90, 1.2), chmura(236, 84, 1.3), deszcz(140, 260, 110, 136, 'nie', 14))
  + z(0, 'neu', '<circle class="p" cx="200" cy="142" r="6"/>')
  + grunt('M0 262 L400 262 L400 300 L0 300Z')
  + k('neu', ar([(40, 200), (110, 200)], 'neu', 2.4)) + tekst(300, 54, 'ciepłe powietrze', 'tx-m'),
  (200, 142), (70, 220), (200, 92), (320, 214))

S('Model stacji na mapie synoptycznej',
  niebo()
  + z(4, 'neu', '<path class="l" style="stroke-width:3" d="M222 128 L300 50 M300 50 L320 70 M286 64 L306 84"/>')
  + z(3, 'neu', '<circle class="l" style="stroke-width:3;fill:var(--surface)" cx="200" cy="150" r="30"/>', '<path class="p" d="M200 150 L200 120 A30 30 0 0 1 230 150Z"/>')
  + z(0, 'cze', '<text class="tx-b" style="font-size:30px;fill:var(--k)" x="142" y="122" text-anchor="end">12</text>')
  + z(1, 'nie', '<text class="tx-b" style="font-size:30px;fill:var(--k)" x="142" y="208" text-anchor="end">8</text>')
  + z(2, 'fio', '<text class="tx-b" style="font-size:30px;fill:var(--k)" x="246" y="208" text-anchor="start">1013</text>')
  + z(5, 'zol', '<path class="l" style="stroke-width:3" d="M56 146 L88 146 M56 156 L88 156 M56 166 L88 166"/>'),
  (90, 112), (110, 198), (338, 198), (200, 150), (276, 74), (72, 184))

S('Powstawanie niżu na froncie polarnym (widok z góry)',
  niebo() + k('neu', '<path class="l" style="stroke-width:1;opacity:.4" d="M133 20 L133 280 M266 20 L266 280"/>')
  + tekst(66, 30, '1', 'tx-b') + tekst(200, 30, '2', 'tx-b') + tekst(333, 30, '3', 'tx-b')
  + z(3, 'cze', '<path class="w" style="stroke:none;opacity:.8" d="M140 250 L170 160 L200 120 L240 160 L262 250Z"/>')
  + z(0, 'neu', '<path class="l" style="stroke-width:3.2" d="M14 160 L120 160"/>', ar([(100, 140), (40, 140)], 'nie', 2), ar([(40, 182), (100, 182)], 'cze', 2))
  + z(1, 'neu', front([(200, 120), (170, 160), (146, 220)], 'c', 'nie'), front([(200, 120), (240, 160), (262, 200)], 'w', 'cze'))
  + z(2, 'fio', '<path class="l" style="stroke-width:3.4;fill:none" d="M330 110 C350 110 356 130 340 140 C320 150 300 132 310 116"/>', front([(340, 140), (316, 190), (296, 240)], 'c', 'nie'), front([(340, 140), (370, 180), (384, 220)], 'w', 'cze')),
  (66, 160), (190, 146), (330, 126), (206, 210))

S('Przemiany adiabatyczne — sucha i wilgotna',
  niebo() + grunt('M0 270 L30 270 L330 60 L400 120 L400 300 L0 300Z')
  + z(1, 'neu', '<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M0 168 L200 168"/>', chmura(180, 150, 1))
  + z(0, 'nie', ar([(40, 250), (140, 182)], 'nie', 3.4))
  + z(2, 'zie', ar([(196, 140), (300, 70)], 'zie', 3.4))
  + z(3, 'neu', '<circle class="p" cx="330" cy="60" r="6"/>')
  + deszcz(230, 290, 108, 132, 'nie', 12)
  + tekst(6, 186, 'poziom kondensacji', 'tx-m', 'start') + tekst(110, 240, '−1°C/100 m', 'tx-m', 'start') + tekst(252, 150, '−0,6°C/100 m', 'tx-m', 'start'),
  (90, 216), (110, 168), (248, 106), (330, 60))

S('Niż baryczny w planie',
  niebo()
  + z(3, 'cze', '<path class="w" style="stroke:none;opacity:.8" d="M190 150 L330 206 C300 250 200 280 110 270Z"/>')
  + k('neu', *(f'<ellipse class="l" style="fill:none;stroke-width:1.4" cx="190" cy="150" rx="{a}" ry="{b}"/>' for a, b in ((60, 44), (120, 86))))
  + z(4, 'neu', '<ellipse class="l" style="fill:none;stroke-width:2.6" cx="190" cy="150" rx="180" ry="128"/>')
  + z(1, 'cze', front([(190, 150), (260, 176), (330, 206)], 'w', 'cze'))
  + z(2, 'nie', front([(190, 150), (150, 210), (110, 270)], 'c', 'nie'))
  + z(0, 'neu', '<circle class="p" cx="190" cy="150" r="7"/>') + tekst(190, 132, 'N', 'tx-b')
  + z(5, 'neu', ar([(260, 54), (150, 66)], 'neu', 2.6)),
  (190, 150), (290, 190), (130, 240), (206, 226), (370, 150), (206, 60))
