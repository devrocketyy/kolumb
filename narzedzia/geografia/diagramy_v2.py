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


# ================= KLIMATY =================
MIES = 'IFMAMJJASOND'


def klimatogram(tyt, T, P, tz, pz, opis, piny):
    """T, P — 12 wartości; tz=(min,max) skali temperatury, pz=max opadów. piny: ('t', m) | ('p', m) | ('y', temp)."""
    X0, X1, Y0, Y1 = 50, 330, 250, 40
    W = (X1 - X0) / 12
    ty = lambda t: Y0 - (t - tz[0]) * (Y0 - Y1) / (tz[1] - tz[0])
    py = lambda p: Y0 - p * (Y0 - Y1) / pz
    mx = lambda m: X0 + W * (m + .5)
    o = k('neu', ''.join(f'<path class="l" style="stroke-width:1;opacity:.25" d="M{X0} {Y0 - i * (Y0 - Y1) / 4:.1f} L{X1} {Y0 - i * (Y0 - Y1) / 4:.1f}"/>' for i in range(1, 5)))
    zz = [p for p in piny]
    for m in range(12):
        i = zz.index(('p', m)) if ('p', m) in zz else None
        r = f'<rect class="w" x="{X0 + W * m + 2:.1f}" y="{py(P[m]):.1f}" width="{W - 4:.1f}" height="{Y0 - py(P[m]):.1f}" rx="2"/>'
        o += z(i, 'nie', r) if i is not None else k('nie', r)
    if tz[0] < 0 < tz[1]:
        i = zz.index(('y', 0)) if ('y', 0) in zz else None
        l = f'<path class="l" style="stroke-width:1.6;stroke-dasharray:6 4" d="M{X0} {ty(0):.1f} L{X1} {ty(0):.1f}"/>'
        o += z(i, 'neu', l) if i is not None else k('neu', l)
    o += k('cze', '<path class="l" style="stroke-width:3;fill:none;stroke-linejoin:round" d="M' + ' L'.join(f'{mx(m):.1f} {ty(T[m]):.1f}' for m in range(12)) + '"/>')
    for m in range(12):
        i = zz.index(('t', m)) if ('t', m) in zz else None
        c = f'<circle class="p" style="stroke:var(--surface);stroke-width:1.5" cx="{mx(m):.1f}" cy="{ty(T[m]):.1f}" r="{5 if i is not None else 3.5}"/>'
        o += z(i, 'cze', c) if i is not None else k('cze', c)
    o += k('neu', f'<path class="l" style="stroke-width:1.6" d="M{X0} {Y1} L{X0} {Y0} L{X1} {Y0} L{X1} {Y1}"/>')
    for i in range(5):
        t = tz[0] + i * (tz[1] - tz[0]) / 4
        o += tekst(X0 - 6, ty(t) + 4, f'{t:g}'.replace('-', '−'), 'tx-m', 'end') + tekst(X1 + 6, py(i * pz / 4) + 4, f'{i * pz / 4:g}', 'tx-m', 'start')
    o += ''.join(tekst(mx(m), Y0 + 15, MIES[m], 'tx-m') for m in range(12))
    o += tekst(X0 - 6, Y1 - 10, '°C', 'tx-m', 'end') + tekst(X1 + 6, Y1 - 10, 'mm', 'tx-m', 'start') + tekst(190, 290, opis, 'tx-m')
    pos = []
    for a, b in piny:
        pos.append((mx(b), ty(T[b])) if a == 't' else (mx(b), py(P[b]) - 2) if a == 'p' else (X0 + 30, ty(b)))
    S(tyt, o, *pos)


klimatogram('Klimatogram: klimat umiarkowany przejściowy (Warszawa)', [-2, -1, 3, 9, 14, 17, 19, 18, 14, 9, 4, 0], [30, 28, 33, 38, 55, 65, 75, 60, 45, 38, 38, 40],
            (-10, 30), 100, 'średnia 8,7°C · amplituda 21°C · opady 545 mm', [('t', 0), ('t', 6), ('p', 6), ('p', 1)])
klimatogram('Klimatogram: klimat umiarkowany morski (Brest)', [7, 7, 8, 10, 13, 15, 17, 17, 16, 13, 10, 8], [130, 100, 90, 70, 70, 50, 50, 60, 80, 110, 120, 140],
            (0, 40), 160, 'średnia 11,8°C · amplituda 10°C · opady 1070 mm', [('t', 0), ('t', 7), ('p', 11), ('p', 5)])
klimatogram('Klimatogram: klimat równikowy wilgotny', [27, 27, 27, 27, 27, 26, 26, 26, 27, 27, 27, 27], [250, 230, 260, 280, 240, 180, 170, 180, 200, 240, 260, 270],
            (-10, 30), 400, 'średnia 26,8°C · amplituda 1°C · opady 2760 mm', [('t', 1), ('p', 3), ('p', 6), ('y', 0)])
klimatogram('Klimatogram: klimat śródziemnomorski', [10, 11, 13, 15, 19, 23, 26, 26, 23, 19, 14, 11], [80, 70, 55, 40, 25, 8, 2, 4, 25, 60, 85, 90],
            (0, 40), 120, 'średnia 17,5°C · amplituda 16°C · opady 544 mm', [('t', 6), ('p', 6), ('p', 11), ('t', 0)])
klimatogram('Klimatogram: klimat umiarkowany kontynentalny chłodny (tajga)', [-38, -33, -20, -5, 7, 16, 19, 15, 6, -8, -27, -36], [8, 6, 5, 8, 15, 30, 40, 38, 22, 15, 12, 9],
            (-40, 40), 80, 'średnia −8,7°C · amplituda 57°C · opady 208 mm', [('t', 0), ('t', 6), ('p', 7), ('y', 0)])
klimatogram('Klimatogram: klimat zwrotnikowy suchy (pustynia)', [13, 15, 19, 24, 28, 31, 32, 32, 29, 25, 19, 14], [3, 2, 2, 1, 0, 0, 0, 1, 0, 1, 2, 3],
            (0, 40), 20, 'średnia 23,4°C · amplituda 19°C · opady 15 mm', [('t', 6), ('t', 0), ('p', 5)])

_kont = 'M120 30 L300 30 C330 60 330 100 300 130 C290 170 270 200 250 240 C235 270 215 285 200 285 C185 270 170 240 160 200 C140 160 110 130 100 90 C95 60 105 40 120 30Z'
S('Strefy klimatyczne na kontynencie modelowym',
  k('nie', '<rect class="w" style="stroke:none;opacity:.7" x="0" y="0" width="400" height="300"/>')
  + f'<clipPath id="g-kont"><path d="{_kont}"/></clipPath><g clip-path="url(#g-kont)">'
  + k('zie', '<rect style="fill:var(--sch-cyto)" x="0" y="0" width="400" height="300"/>')
  + z(4, 'nie', '<rect class="w" style="stroke:none" x="0" y="0" width="400" height="82"/>')
  + z(1, 'pom', '<path class="w" style="stroke:none" d="M0 82 L290 82 L270 128 L0 128Z"/>', '<path class="w" style="stroke:none" d="M0 182 L240 182 L230 225 L0 225Z"/>')
  + z(3, 'zie', '<path class="w" style="stroke:none" d="M290 82 L400 82 L400 128 L270 128Z"/>', '<path class="w" style="stroke:none" d="M240 182 L400 182 L400 240 L230 225Z"/>')
  + k('nie', '<rect class="w" style="stroke:none" x="0" y="240" width="400" height="60"/>')
  + z(0, 'zie', '<rect class="p" style="stroke:none;opacity:.7" x="0" y="128" width="400" height="54"/>')
  + z(2, 'pom', '<path class="p" style="stroke:none;opacity:.8" d="M150 182 L186 182 L196 250 L170 250Z"/>')
  + '</g>' + k('neu', f'<path class="l" style="stroke-width:2;fill:none" d="{_kont}"/>', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.7" d="M0 155 L400 155"/>')
  + tekst(392, 150, '0°', 'tx-m', 'end'),
  (220, 155), (190, 105), (176, 214), (306, 104), (220, 56))

S('Wiatry lokalne basenu Morza Śródziemnego (schemat)',
  k('pom', '<rect class="w" style="stroke:none;opacity:.6" x="0" y="0" width="400" height="300"/>')
  + k('nie', '<path class="w" d="M10 176 C80 150 140 168 180 156 C196 128 214 104 240 110 C250 138 262 160 300 156 C340 152 370 160 392 176 C392 210 340 226 270 222 C200 232 120 236 40 226 C16 220 6 196 10 176Z"/>')
  + tekst(80, 60, 'Francja', 'tx-m') + tekst(300, 60, 'Bałkany', 'tx-m') + tekst(200, 276, 'Sahara', 'tx-m') + tekst(130, 200, 'Morze Śródziemne', 'tx-m')
  + z(0, 'nie', ar([(110, 40), (110, 82), (124, 150)], 'nie', 4))
  + z(1, 'fio', ar([(300, 80), (246, 128)], 'fio', 4))
  + z(2, 'cze', ar([(220, 290), (220, 240), (200, 176)], 'cze', 4)),
  (112, 100), (276, 102), (216, 222))

S('Monsun letni i zimowy w Azji Południowej',
  k('nie', '<rect class="w" style="stroke:none;opacity:.8" x="0" y="0" width="400" height="300"/>')
  + k('neu', '<path class="l" style="stroke-width:1;opacity:.5" d="M200 0 L200 300"/>')
  + ''.join(grunt(f'M{o} 0 L{o + 196} 0 L{o + 196} 110 L{o + 130} 120 L{o + 98} 196 L{o + 66} 120 L{o} 112Z', 'pom') for o in (2, 202))
  + tekst(16, 290, 'lato', 'tx-b', 'start') + tekst(216, 290, 'zima', 'tx-b', 'start')
  + z(0, 'cze', '<circle class="w" cx="100" cy="50" r="16"/>') + tekst(100, 56, 'N', 'tx-b')
  + z(1, 'nie', '<circle class="w" style="fill:var(--surface)" cx="100" cy="250" r="16"/>') + tekst(100, 256, 'W', 'tx-b')
  + k('nie', ar([(80, 236), (60, 140)], 'nie', 3), ar([(120, 236), (140, 140)], 'nie', 3))
  + z(2, 'nie', chmura(100, 96, .9), deszcz(82, 116, 116, 134))
  + z(3, 'nie', '<circle class="w" style="fill:var(--surface)" cx="300" cy="50" r="16"/>') + tekst(300, 56, 'W', 'tx-b')
  + k('pom', ar([(286, 70), (262, 160)], 'pom', 3), ar([(314, 70), (338, 160)], 'pom', 3)),
  (100, 50), (100, 250), (100, 100), (300, 50))


# ================= ŚRODOWISKO =================
S('Lej depresyjny wokół kopalni odkrywkowej',
  niebo(80) + k('zol', '<rect class="w" style="stroke:none" x="0" y="80" width="400" height="90"/>')
  + z(0, 'neu', '<rect class="p" style="stroke:none;opacity:.75" x="0" y="170" width="400" height="30"/>')
  + k('pom', '<rect class="w" style="stroke:none" x="0" y="200" width="400" height="100"/>')
  + k('neu', '<path style="fill:var(--sch-cyto);stroke:var(--k);stroke-width:2" d="M130 80 L160 176 L240 176 L270 80Z"/>')
  + z(4, 'nie', '<path class="l" style="stroke-width:2;stroke-dasharray:6 4" d="M0 100 L400 100"/>')
  + z(2, 'nie', '<path class="l" style="stroke-width:3;fill:none" d="M0 104 C80 108 130 150 158 192 M242 192 C270 150 320 108 400 104"/>')
  + z(1, 'neu', '<path class="l" style="stroke-width:3" d="M146 78 L146 196 M254 78 L254 196"/>', ar([(140, 190), (140, 100)], 'nie', 2), ar([(260, 190), (260, 100)], 'nie', 2))
  + z(3, 'neu', dom(40, 80, 16, 18, False), '<path class="l" style="stroke-width:2.4" d="M70 80 L70 118 M64 80 L76 80"/>')
  + tekst(200, 150, 'odkrywka', 'tx-m'),
  (200, 186), (146, 66), (110, 140), (70, 108), (340, 100))

S('Mała retencja w krajobrazie rolniczym',
  k('zol', '<rect class="w" style="stroke:none;opacity:.6" x="0" y="0" width="400" height="300"/>')
  + k('neu', '<path class="l" style="stroke-width:1;opacity:.35" d="M0 100 L400 100 M140 0 L140 300 M260 100 L260 300"/>')
  + z(0, 'zie', *(f'<circle class="w" cx="{x}" cy="40" r="12"/>' for x in range(160, 400, 28)))
  + z(1, 'neu', dom(30, 70, 26, 34, False), '<rect class="w" style="fill:var(--sch-nie-s)" x="70" y="54" width="16" height="16" rx="3"/>')
  + z(2, 'nie', '<ellipse class="w" cx="200" cy="170" rx="42" ry="24"/>')
  + z(3, 'nie', '<path class="l" style="stroke-width:4" d="M0 270 L400 270"/>', '<rect class="w" style="fill:var(--surface)" x="190" y="258" width="10" height="24"/>')
  + z(4, 'zie', '<path class="w" style="stroke-dasharray:4 3" d="M290 150 C320 130 380 140 384 180 C380 220 320 226 300 210 C280 196 276 166 290 150Z"/>', ''.join(f'<path class="l" style="stroke-width:1.4" d="M{x} 190 L{x} 176 M{x - 4} 192 L{x - 6} 180"/>' for x in (310, 330, 350, 366))),
  (220, 40), (78, 62), (200, 170), (195, 270), (336, 170))

_ik = {
    'gora': '<path class="w" d="M-14 10 L0 -12 L14 10Z"/>',
    'fabryka': '<path class="w" d="M-14 10 L-14 -4 L-6 2 L-6 -4 L2 2 L2 -12 L8 -12 L8 2 L14 2 L14 10Z"/>',
    'torba': '<path class="w" d="M-11 -6 L11 -6 L13 11 L-13 11Z M-5 -6 C-5 -14 5 -14 5 -6"/>',
    'smieci': '<path class="w" d="M-16 12 C-12 -6 -4 -12 2 -10 C8 -14 16 -2 16 12Z"/>',
    'olowek': '<path class="w" d="M-12 10 L-14 14 L-10 12 L10 -8 L6 -12 L-12 6Z"/>',
    'klucz': '<path class="w" d="M-12 12 L4 -4 A7 7 0 1 1 10 2 L-6 18Z"/>',
}


def ikona(nazwa, x, y, kol):
    return f'<g class="k-{kol}" transform="translate({x} {y})"><circle class="w" style="fill:var(--surface)" r="22"/>{_ik[nazwa]}</g>'


_rec = ''.join(f'<path class="l" style="stroke-width:3;fill:none" d="M{pt(0, 0, 11, a)[0]:.1f} {pt(0, 0, 11, a)[1]:.1f} A11 11 0 0 1 {pt(0, 0, 11, a + 90)[0]:.1f} {pt(0, 0, 11, a + 90)[1]:.1f}"/>' for a in (0, 120, 240))
S('Gospodarka liniowa a gospodarka o obiegu zamkniętym',
  tekst(10, 20, 'liniowa', 'tx-b', 'start') + tekst(10, 140, 'o obiegu zamkniętym', 'tx-b', 'start')
  + ikona('gora', 50, 70, 'neu') + ikona('fabryka', 150, 70, 'neu') + ikona('torba', 250, 70, 'neu')
  + k('neu', ar([(74, 70), (124, 70)], 'neu', 2), ar([(174, 70), (224, 70)], 'neu', 2), ar([(274, 70), (322, 70)], 'neu', 2))
  + z(0, 'cze', ikona('smieci', 350, 70, 'cze'))
  + k('zie', '<circle class="l" style="fill:none;stroke-width:2.4;stroke-dasharray:8 5" cx="250" cy="222" r="56"/>')
  + z(1, 'fio', ikona('olowek', 250, 166, 'fio'))
  + z(2, 'pom', ikona('klucz', 306, 222, 'pom'))
  + z(3, 'zie', f'<g class="k-zie" transform="translate(194 222)"><circle class="w" style="fill:var(--surface)" r="22"/>{_rec}</g>')
  + k('neu', ikona('torba', 250, 278, 'neu'))
  + z(4, 'nie', ikona('gora', 70, 222, 'nie'), ar([(94, 222), (168, 222)], 'nie', 1.6)),
  (350, 70), (250, 166), (306, 222), (194, 222), (70, 222))

S('Obieg węgla w przyrodzie',
  niebo(200) + grunt('M0 200 L260 200 L260 300 L0 300Z', 'pom') + k('nie', '<rect class="w" x="260" y="190" width="140" height="110"/>')
  + k('neu', '<rect class="p" style="stroke:none;opacity:.3" x="0" y="262" width="260" height="38"/>')
  + k('neu', '<rect class="w" style="fill:var(--surface)" x="150" y="20" width="100" height="34" rx="17"/>') + tekst(200, 43, 'CO₂', 'tx-b')
  + k('zie', '<path class="w" d="M44 200 L44 160 M44 160 m-26 0 a26 26 0 1 0 52 0 a26 26 0 1 0 -52 0"/>', '<rect class="p" x="40" y="168" width="8" height="32"/>')
  + z(0, 'zie', ar([(96, 52), (60, 120)], 'zie', 3))
  + z(1, 'pom', ar([(110, 190), (148, 66)], 'pom', 3))
  + z(2, 'neu', '<path class="w" d="M180 200 L180 160 L200 170 L200 160 L220 170 L220 140 L232 140 L232 200Z"/>', ar([(226, 132), (214, 66)], 'neu', 3))
  + z(3, 'nie', ar([(256, 52), (316, 180)], 'nie', 3), ar([(336, 180), (276, 50)], 'nie', 3))
  + z(4, 'neu', ar([(60, 216), (60, 258)], 'neu', 3)) + tekst(130, 286, 'węgiel, ropa, gaz', 'tx-m'),
  (78, 86), (129, 128), (220, 100), (296, 116), (60, 238))


# ================= OCEANY =================
S('Profil dna oceanu: szelf, stok, rów',
  niebo(60) + k('nie', '<rect class="w" style="stroke:none" x="0" y="60" width="400" height="240"/>')
  + k('neu', '<path class="l" style="stroke-width:1.4;stroke-dasharray:6 4" d="M0 60 L400 60"/>') + tekst(392, 54, 'poziom morza', 'tx-m', 'end')
  + k('pom', '<path class="w" d="M0 300 L0 40 L60 40 L66 75 L120 75 L150 85 L200 220 L240 240 L290 240 L305 290 L315 290 L330 200 L360 150 L400 130 L400 300Z"/>')
  + z(0, 'zie', '<path class="l" style="stroke-width:4" d="M66 75 L150 85"/>')
  + z(1, 'pom', '<path class="l" style="stroke-width:4" d="M150 85 L200 220"/>')
  + z(2, 'neu', '<path class="l" style="stroke-width:4" d="M240 240 L290 240"/>')
  + z(3, 'nie', '<path class="l" style="stroke-width:4" d="M290 240 L305 290 L315 290 L330 200"/>')
  + z(4, 'cze', '<path class="l" style="stroke-width:4" d="M330 200 L360 150 L400 130"/>') + grunt('M0 40 L60 40 L66 75 L0 75Z'),
  (104, 80), (175, 152), (265, 240), (310, 272), (360, 150))

S('Wiry prądów oceanicznych (model oceanu)',
  k('nie', '<rect class="w" style="stroke:none;opacity:.8" x="0" y="0" width="400" height="300"/>')
  + grunt('M0 0 L56 0 L56 300 L0 300Z') + grunt('M344 0 L400 0 L400 300 L344 300Z')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M56 150 L344 150"/>')
  + z(0, 'cze', ar([(84, 126), (84, 40)], 'cze', 3.4), ar([(84, 174), (84, 260)], 'cze', 3.4))
  + k('neu', ar([(100, 28), (300, 28)], 'neu', 2.6), ar([(100, 272), (300, 272)], 'neu', 2.6))
  + z(1, 'nie', ar([(316, 40), (316, 126)], 'nie', 3.4), ar([(316, 260), (316, 174)], 'nie', 3.4))
  + z(2, 'zie', ar([(300, 136), (100, 136)], 'zie', 3), ar([(300, 164), (100, 164)], 'zie', 3))
  + z(4, 'neu', '<path class="l" style="stroke-width:2;fill:none;stroke-dasharray:3 5" d="M240 82 A40 26 0 1 1 236 72"/>', '<polygon class="p" points="236,72 228,64 226,78"/>')
  + z(3, 'neu', '<path class="l" style="stroke-width:2;fill:none;stroke-dasharray:3 5" d="M240 218 A40 26 0 1 0 236 228"/>', '<polygon class="p" points="236,228 228,236 226,222"/>'),
  (84, 84), (316, 84), (200, 136), (200, 218), (200, 82))

_wulk = lambda x, h, w: f'M{x - w} 150 L{x - w * .3} {150 - h} L{x + w * .3} {150 - h} L{x + w} 150Z'
S('Powstawanie atolu (teoria Darwina)',
  niebo(150) + k('nie', '<rect class="w" style="stroke:none" x="0" y="150" width="400" height="150"/>')
  + k('neu', '<path class="l" style="stroke-width:1;opacity:.4" d="M133 20 L133 280 M266 20 L266 280"/>')
  + tekst(66, 30, '1', 'tx-b') + tekst(200, 30, '2', 'tx-b') + tekst(333, 30, '3', 'tx-b')
  + z(0, 'zie', f'<path class="w" d="{_wulk(66, 80, 56)}"/>') + k('pom', '<path class="w" d="M8 150 L16 142 L26 150Z M106 150 L116 142 L124 150Z"/>')
  + k('neu', f'<path class="w" style="opacity:.5" d="M140 260 L180 120 L220 120 L260 260Z"/>')
  + z(1, 'zie', f'<path class="w" d="M178 150 L192 124 L208 124 L222 150Z"/>') + k('pom', '<path class="w" d="M146 150 L152 134 L160 134 L166 150Z M234 150 L240 134 L248 134 L254 150Z"/>')
  + k('neu', '<path class="w" style="opacity:.5" d="M276 270 L312 170 L354 170 L390 270Z"/>')
  + z(2, 'nie', '<rect class="w" style="fill:var(--sch-cyto)" x="296" y="140" width="74" height="10"/>')
  + z(3, 'pom', '<path class="w" d="M276 152 L284 134 L296 134 L298 152Z M370 152 L372 134 L384 134 L392 152Z"/>'),
  (66, 100), (200, 130), (333, 145), (384, 130))

S('Pływy syzygijne i kwadraturowe',
  z(3, 'zol', '<circle class="w" cx="-10" cy="150" r="56"/>')
  + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 6;opacity:.6" d="M46 80 L360 80"/>')
  + z(2, 'nie', '<ellipse class="w" style="opacity:.9" cx="200" cy="80" rx="46" ry="30"/>') + k('zie', '<circle class="w" cx="200" cy="80" r="26"/>')
  + z(0, 'neu', '<circle class="w" cx="340" cy="80" r="12"/>')
  + k('nie', '<ellipse class="w" style="opacity:.9" cx="200" cy="216" rx="38" ry="32"/>') + k('zie', '<circle class="w" cx="200" cy="216" r="26"/>')
  + z(1, 'neu', '<circle class="w" cx="200" cy="284" r="12"/>')
  + tekst(390, 30, 'syzygia', 'tx-m', 'end') + tekst(390, 210, 'kwadratura', 'tx-m', 'end'),
  (340, 80), (200, 284), (252, 80), (36, 150))

S('Bałtyk w przekroju — haloklina i wlewy',
  niebo(60)
  + z(0, 'nie', '<rect class="w" style="stroke:none;opacity:.8" x="0" y="60" width="400" height="90"/>')
  + z(2, 'fio', '<rect class="w" style="stroke:none" x="0" y="150" width="400" height="150"/>')
  + z(1, 'fio', '<path class="l" style="stroke-width:2.4;stroke-dasharray:7 4" d="M120 150 L400 150"/>')
  + k('pom', '<path class="w" d="M0 300 L0 120 L60 128 L90 112 L130 150 L200 200 L260 262 L320 272 L360 232 L400 205 L400 300Z"/>')
  + z(3, 'zie', ar([(6, 104), (88, 104), (130, 150), (210, 212)], 'zie', 3.4))
  + z(4, 'nie', ar([(330, 76), (40, 76)], 'nie', 3.4))
  + tekst(6, 50, 'Cieśniny Duńskie', 'tx-m', 'start') + tekst(392, 50, 'Głębia Gotlandzka', 'tx-m', 'end'),
  (250, 110), (300, 150), (300, 220), (120, 136), (186, 76))

S('Upwelling u wybrzeży Peru (przekrój)',
  niebo(90) + k('nie', '<rect class="w" style="stroke:none" x="0" y="90" width="400" height="210"/>')
  + k('cze', '<path class="w" style="stroke:none;opacity:.9" d="M0 90 L300 90 L250 120 L0 130Z"/>')
  + grunt('M250 300 C280 260 296 200 300 90 L330 70 L360 30 L380 50 L400 40 L400 300Z', 'pom')
  + z(0, 'neu', ar([(330, 40), (150, 40)], 'neu', 3.4))
  + z(1, 'cze', ar([(240, 108), (60, 108)], 'cze', 3.4))
  + z(2, 'nie', ar([(120, 270), (230, 240), (280, 140)], 'nie', 3.4))
  + z(3, 'zie', *(f'<path class="w" d="M{x} {y} q10 -7 20 0 q-10 7 -20 0Z M{x + 20} {y} l6 -5 l0 10Z"/>' for x, y in ((236, 150), (250, 168), (220, 176)))),
  (230, 40), (130, 108), (196, 246), (246, 164))

S('Prądy morskie Atlantyku Północnego',
  k('nie', '<rect class="w" style="stroke:none;opacity:.8" x="0" y="0" width="400" height="300"/>')
  + grunt('M0 0 L140 0 L130 40 L110 90 L86 140 L80 200 L46 260 L0 260Z') + grunt('M150 0 L222 0 L204 30 L170 42Z')
  + grunt('M400 0 L330 0 L300 50 L320 100 L300 130 L290 170 L320 220 L350 300 L400 300Z')
  + z(0, 'cze', ar([(96, 220), (120, 140), (156, 112)], 'cze', 3.6))
  + z(1, 'cze', ar([(170, 104), (240, 80), (300, 40)], 'cze', 3.6))
  + z(2, 'nie', ar([(296, 140), (276, 210)], 'nie', 3.6))
  + z(3, 'nie', ar([(156, 46), (120, 104)], 'nie', 3.6))
  + z(4, 'cze', ar([(280, 240), (110, 236)], 'cze', 3.6)),
  (110, 170), (234, 82), (286, 176), (138, 74), (196, 238))

S('Warunki normalne i El Niño na Pacyfiku',
  k('neu', '<rect style="fill:var(--sch-cyto)" x="0" y="0" width="400" height="300"/>')
  + ''.join(k('nie', f'<rect class="w" style="stroke:none" x="0" y="{y}" width="400" height="60"/>') for y in (86, 236))
  + z(1, 'cze', '<path class="w" style="stroke:none" d="M30 86 L270 86 C200 100 110 116 30 130Z"/>')
  + k('cze', '<path class="w" style="stroke:none" d="M30 236 L370 236 L370 254 C260 262 120 262 30 256Z"/>')
  + ''.join(grunt(f'M0 {y} L30 {y} L30 {y + 60} L0 {y + 60}Z M370 {y} L400 {y} L400 {y + 60} L370 {y + 60}Z', 'pom') for y in (70, 220))
  + tekst(12, 22, 'warunki normalne', 'tx-b', 'start') + tekst(12, 172, 'El Niño', 'tx-b', 'start')
  + z(0, 'neu', ar([(330, 56), (90, 56)], 'neu', 3.4))
  + z(2, 'nie', ar([(310, 140), (350, 94)], 'nie', 3))
  + z(3, 'cze', ar([(110, 222), (300, 222)], 'cze', 3.4))
  + z(4, 'nie', chmura(350, 186, .9), deszcz(334, 366, 206, 220)),
  (210, 56), (100, 100), (330, 117), (205, 222), (350, 182))
