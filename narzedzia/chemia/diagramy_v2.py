# Rysunki chemii w stylu v2 (wspólny styl z biologią: narzedzia/biologia/styl_schematow.py).
# NOWE[tytuł] = dict(svg, znaczniki=[(x, y, x, y, nazwa, opis)], viewBox) — numer znacznika = data-z struktury.
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'biologia'))
from styl_schematow import strzalka, tekst  # noqa: E402
from diagramy_anatomia import z, k, zn, pt, bez, osie  # noqa: E402

NOWE = {}


def dwustr(x, y0, y1, kol):
    """Strzałka dwukierunkowa pionowa."""
    return strzalka([(x, (y0 + y1) / 2), (x, y0)], kol, 2.2) + strzalka([(x, (y0 + y1) / 2), (x, y1)], kol, 2.2)


def kropka(x, y, kol, r=6):
    return f'<g class="k-{kol}"><circle class="p" cx="{x}" cy="{y}" r="{r}"/></g>'


# ---------- orbitale ----------
_orb = (
    k('neu', '<path class="l" style="stroke-width:1;opacity:.4" d="M20 150 L120 150 M70 100 L70 200 M150 150 L250 150 M200 90 L200 210 M280 150 L380 150 M330 100 L330 200"/>')
    + z(0, 'nie', '<circle class="w" cx="70" cy="150" r="38"/>')
    + z(1, 'zie', '<ellipse class="w" cx="200" cy="114" rx="19" ry="34"/>', '<ellipse class="w" cx="200" cy="186" rx="19" ry="34"/>')
    + z(3, 'neu', '<path class="l" style="stroke-width:2;stroke-dasharray:6 4" d="M156 150 L244 150"/>')
    + z(2, 'pom', *(f'<ellipse class="w" transform="rotate({a} {pt(330, 150, 26, a)[0]} {pt(330, 150, 26, a)[1]})" cx="{pt(330, 150, 26, a)[0]}" cy="{pt(330, 150, 26, a)[1]}" rx="24" ry="12"/>' for a in (45, 135, 225, 315)))
)
NOWE['Kształty orbitali s, p i d'] = dict(svg=_orb, znaczniki=zn(
    (70, 150, 'Orbital s', 'kulisty; l = 0, jeden na powłokę'),
    (200, 108, 'Orbital p', 'dwa „płaty”; l = 1, trzy orbitale px, py, pz'),
    (*pt(330, 150, 30, 315), 'Orbital d', 'cztery płaty (większość); l = 2, pięć orbitali'),
    (234, 150, 'Płaszczyzna węzłowa', 'prawdopodobieństwo znalezienia elektronu równe zeru')))

# ---------- trendy w układzie okresowym ----------
_kom = ''.join(f'<rect class="c" style="stroke:var(--border-2);stroke-width:1" x="{70 + 34 * c}" y="{64 + 28 * r}" width="32" height="26" rx="4"/>' for r in range(6) for c in range(8))
_uo = (
    k('neu', _kom)
    + z(0, 'nie', strzalka([(70, 44), (340, 44)], 'nie', 3))
    + z(1, 'cze', strzalka([(48, 64), (48, 230)], 'cze', 3))
    + z(2, 'zol', *(f'<circle class="w" cx="{87 + 34 * c}" cy="272" r="{14 - 1.4 * c:.1f}"/>' for c in range(8)))
    + z(3, 'zol', *(f'<circle class="w" cx="370" cy="{77 + 28 * r}" r="{5 + 1.6 * r:.1f}"/>' for r in range(6)))
)
NOWE['Zmiany właściwości w układzie okresowym'] = dict(svg=_uo, znaczniki=zn(
    (205, 44, 'W okresie (w prawo)', 'rośnie elektroujemność i energia jonizacji, maleje promień'),
    (48, 147, 'W grupie (w dół)', 'rośnie promień i charakter metaliczny, maleje energia jonizacji'),
    (87, 272, 'Promień w okresie', 'największy w grupie 1 (lewa strona)'),
    (370, 217, 'Promień w grupie', 'rośnie w dół — przybywa powłok')))


# ---------- wykresy energetyczne ----------
def poziom(x0, x1, y, kol):
    return f'<g class="k-{kol}"><path class="l" style="stroke-width:5" d="M{x0} {y} L{x1} {y}"/></g>'


_eg = (
    osie('przebieg reakcji', 'energia')
    + k('neu', '<path class="l" style="stroke-width:2.4" d="M60 120 L110 120 C160 120 170 50 200 50 C230 50 240 200 290 200 L364 200"/>',
        '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M110 120 L384 120 M200 50 L132 50"/>')
    + z(0, 'zie', poziom(60, 110, 120, 'zie'))
    + z(3, 'pom', poziom(290, 364, 200, 'pom'))
    + z(1, 'cze', kropka(200, 50, 'cze'))
    + z(2, 'cze', dwustr(132, 120, 50, 'cze'))
    + z(4, 'fio', dwustr(374, 120, 200, 'fio'))
)
NOWE['Wykres energetyczny reakcji egzotermicznej'] = dict(svg=_eg, znaczniki=zn(
    (84, 120, 'Substraty', 'wyższa entalpia'),
    (200, 50, 'Kompleks aktywny', 'stan przejściowy na szczycie bariery'),
    (132, 85, 'Energia aktywacji Eₐ', 'katalizator ją obniża, ΔH się nie zmienia'),
    (326, 200, 'Produkty', 'niższa entalpia'),
    (374, 160, 'ΔH < 0', 'reakcja egzotermiczna — ciepło oddawane do otoczenia')))

_kat = (
    osie('przebieg reakcji', 'energia')
    + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M110 200 L384 200"/>')
    + z(1, 'cze', '<path class="l" style="stroke-width:2.6" d="M110 200 C160 200 170 50 200 50 C230 50 240 130 290 130"/>')
    + z(2, 'zie', '<path class="l" style="stroke-width:2.6;stroke-dasharray:7 4" d="M110 200 C160 200 170 104 200 104 C230 104 240 130 290 130"/>')
    + z(0, 'nie', poziom(60, 110, 200, 'nie'))
    + z(3, 'pom', poziom(290, 364, 130, 'pom'))
    + z(4, 'fio', dwustr(374, 200, 130, 'fio'))
)
NOWE['Działanie katalizatora na wykresie energetycznym'] = dict(svg=_kat, znaczniki=zn(
    (84, 200, 'Substraty', 'niższa entalpia'),
    (200, 50, 'Bariera bez katalizatora', 'wyższa energia aktywacji'),
    (200, 104, 'Bariera z katalizatorem', 'niższa energia aktywacji, inna droga reakcji'),
    (326, 130, 'Produkty', 'wyższa entalpia'),
    (374, 165, 'ΔH > 0', 'reakcja endotermiczna — ciepło pobierane')))

# ---------- dochodzenie do równowagi ----------
_s = ((60, 60), (120, 160), (180, 180), (230, 182))
_p = ((60, 250), (120, 160), (180, 130), (230, 128))
_row = (
    osie('czas', 'stężenie')
    + z(3, 'zie', '<rect class="w" style="stroke:none;opacity:.6" x="230" y="30" width="150" height="232"/>')
    + z(2, 'neu', '<path class="l" style="stroke-width:1.8;stroke-dasharray:6 4" d="M230 30 L230 262"/>')
    + z(0, 'nie', f'<path class="l" style="stroke-width:3" d="M60 60 C120 160 180 180 230 182 L380 182"/>')
    + z(1, 'pom', f'<path class="l" style="stroke-width:3" d="M60 250 C120 160 180 130 230 128 L380 128"/>')
)
NOWE['Dochodzenie do stanu równowagi'] = dict(svg=_row, znaczniki=zn(
    (*bez(*_s, .3), 'Substrat', 'stężenie maleje, coraz wolniej'),
    (*bez(*_p, .3), 'Produkt', 'stężenie rośnie, coraz wolniej'),
    (230, 236, 'Osiągnięcie stanu równowagi', 'od tej chwili stężenia są stałe'),
    (320, 236, 'Stan równowagi dynamicznej', 'v reakcji w prawo = v reakcji w lewo')))


# ---------- ogniwo Daniella ----------
def zlewka(x0, x1, y0=150, y1=264, kol='neu', fill='var(--sch-cyto)'):
    return (f'<rect style="fill:{fill}" x="{x0 + 2}" y="{y0 + 22}" width="{x1 - x0 - 4}" height="{y1 - y0 - 24}"/>'
            f'<g class="k-neu"><path class="l" style="stroke-width:2.4" d="M{x0} {y0} L{x0} {y1} L{x1} {y1} L{x1} {y0}"/></g>')


_dan = (
    k('neu', '<path class="l" style="stroke-width:1.8" d="M108 120 L108 50 L180 50 M220 50 L292 50 L292 120"/>')
    + tekst(140, 40, 'e⁻ →', 'tx-m')
    + z(1, 'neu', zlewka(50, 170))
    + z(3, 'nie', zlewka(230, 350, fill='var(--sch-nie-s)'))
    + z(4, 'zol', '<path class="l" style="stroke-width:16;fill:none" d="M150 196 L150 110 L250 110 L250 196"/>', '<path class="l" style="stroke:var(--kk);stroke-width:11;fill:none" d="M150 196 L150 110 L250 110 L250 196"/>')
    + z(0, 'neu', '<rect class="w" style="fill:color-mix(in srgb,var(--text) 35%,var(--surface))" x="100" y="118" width="16" height="124" rx="2"/>')
    + z(2, 'pom', '<rect class="w" style="fill:var(--sch-pom)" x="284" y="118" width="16" height="124" rx="2"/>')
    + z(5, 'neu', '<circle class="w" style="fill:var(--surface)" cx="200" cy="50" r="20"/>') + tekst(200, 55, 'V', 'tx-b')
)
NOWE['Ogniwo Daniella'] = dict(svg=_dan, znaczniki=zn(
    (108, 210, 'Anoda: Zn', 'utlenianie: Zn → Zn²⁺ + 2e⁻; masa maleje'),
    (72, 236, 'Roztwór ZnSO₄', 'rośnie stężenie Zn²⁺'),
    (292, 210, 'Katoda: Cu', 'redukcja: Cu²⁺ + 2e⁻ → Cu; masa rośnie'),
    (328, 236, 'Roztwór CuSO₄', 'maleje stężenie Cu²⁺, barwa słabnie'),
    (200, 110, 'Klucz elektrolityczny', 'np. KNO₃ — zamyka obwód, wyrównuje ładunki'),
    (200, 50, 'Woltomierz', 'SEM = E°(katody) − E°(anody) = 0,34 − (−0,76) = 1,10 V')))

# ---------- elektroliza NaCl ----------
_ele = (
    k('neu', '<path class="l" style="stroke-width:1.8" d="M147 120 L147 50 L188 50 M212 50 L253 50 L253 120"/>')
    + z(3, 'neu', '<path class="l" style="stroke-width:3" d="M188 34 L188 66 M212 42 L212 58"/>', '<rect x="180" y="30" width="40" height="40" style="fill:transparent"/>')
    + tekst(176, 30, '−', 'tx-b') + tekst(224, 30, '+', 'tx-b')
    + z(2, 'neu', zlewka(90, 310))
    + z(0, 'neu', '<rect class="w" style="fill:color-mix(in srgb,var(--text) 55%,var(--surface))" x="140" y="118" width="14" height="124" rx="2"/>')
    + z(1, 'neu', '<rect class="w" style="fill:color-mix(in srgb,var(--text) 55%,var(--surface))" x="246" y="118" width="14" height="124" rx="2"/>')
    + k('neu', *(f'<circle class="l" style="stroke-width:1.2;fill:none" cx="{x}" cy="{y}" r="3.5"/>' for x, y in ((162, 226), (166, 206), (160, 188), (164, 176))))
    + k('zie', *(f'<circle class="l" style="stroke-width:1.4;fill:var(--kk)" cx="{x}" cy="{y}" r="4"/>' for x, y in ((238, 224), (236, 204), (240, 186), (234, 176))))
)
NOWE['Elektroliza wodnego roztworu NaCl'] = dict(svg=_ele, znaczniki=zn(
    (147, 214, 'Katoda (−)', 'redukcja; w roztworze NaCl: 2H₂O + 2e⁻ → H₂ + 2OH⁻'),
    (253, 214, 'Anoda (+)', 'utlenianie; 2Cl⁻ → Cl₂ + 2e⁻'),
    (200, 236, 'Elektrolit', 'wodny roztwór NaCl; przy katodzie odczyn zasadowy'),
    (200, 50, 'Źródło prądu stałego', 'wymusza reakcję niesamorzutną')))

# ---------- miareczkowanie ----------
_ph7 = k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M50 150 L384 150"/>') + tekst(42, 155, '7', 'tx-m', 'end')
_m1 = (
    osie('objętość NaOH', 'pH') + _ph7
    + z(0, 'cze', '<path class="l" style="stroke-width:3" d="M60 250 C140 248 180 242 192 226"/>')
    + z(2, 'fio', '<path class="l" style="stroke-width:3" d="M192 226 C200 200 200 100 208 74"/>')
    + z(3, 'nie', '<path class="l" style="stroke-width:3" d="M208 74 C220 56 260 52 360 50"/>')
    + z(1, 'neu', kropka(200, 150, 'neu'))
)
NOWE['Krzywa miareczkowania mocnego kwasu mocną zasadą'] = dict(svg=_m1, znaczniki=zn(
    (120, 247, 'Nadmiar kwasu', 'pH rośnie powoli'),
    (200, 150, 'Punkt równoważnikowy', 'mocny kwas + mocna zasada: pH = 7'),
    (204, 104, 'Skok pH', 'wskaźnik musi zmieniać barwę w tym zakresie (np. fenoloftaleina)'),
    (300, 51, 'Nadmiar zasady', 'pH dąży do pH titranta')))

_m2 = (
    osie('objętość NaOH', 'pH') + _ph7
    + z(0, 'zie', '<rect class="w" style="stroke:none;opacity:.6" x="80" y="30" width="96" height="232"/>')
    + k('nie', '<path class="l" style="stroke-width:3" d="M60 200 C72 176 100 170 128 166 C158 162 180 156 190 132 C198 110 200 70 210 60 C230 48 290 44 360 42"/>')
    + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:3 3;opacity:.7" d="M128 166 L128 262 M128 166 L50 166"/>')
    + z(1, 'pom', kropka(128, 166, 'pom'))
    + z(2, 'cze', kropka(197, 100, 'cze'))
    + z(3, 'nie', kropka(60, 200, 'nie'))
)
NOWE['Krzywa miareczkowania słabego kwasu mocną zasadą'] = dict(svg=_m2, znaczniki=zn(
    (100, 236, 'Obszar buforowy', 'mieszanina CH₃COOH/CH₃COO⁻ — pH zmienia się wolno'),
    (128, 166, 'Połowa zobojętnienia', 'pH = pKa'),
    (197, 100, 'Punkt równoważnikowy', 'pH > 7 — hydroliza anionu słabego kwasu'),
    (60, 200, 'Początek', 'pH słabego kwasu wyższe niż mocnego o tym samym stężeniu')))

# ---------- krzywe rozpuszczalności ----------
_K = ((60, 240), (160, 220), (260, 140), (360, 40))
_kr = (
    osie('temperatura', 'rozpuszczalność')
    + z(0, 'nie', '<path class="l" style="stroke-width:3" d="M60 240 C160 220 260 140 360 40"/>')
    + z(1, 'zie', '<path class="l" style="stroke-width:3" d="M60 190 L360 180"/>')
    + z(2, 'cze', '<path class="l" style="stroke-width:3" d="M60 150 C140 210 240 240 360 252"/>')
    + z(3, 'neu', kropka(*bez(*_K, .7), 'neu'))
    + z(4, 'neu', '<circle class="l" style="stroke-width:2.2;fill:var(--surface)" cx="300" cy="150" r="6"/>')
)
NOWE['Krzywe rozpuszczalności'] = dict(svg=_kr, znaczniki=zn(
    (*bez(*_K, .88), 'KNO₃', 'rozpuszczalność silnie rośnie z temperaturą'),
    (110, 188, 'NaCl', 'rozpuszczalność prawie stała'),
    (*bez((60, 150), (140, 210), (240, 240), (360, 252), .3), 'Gaz (np. CO₂)', 'rozpuszczalność gazów maleje z temperaturą'),
    (*bez(*_K, .7), 'Punkt na krzywej', 'roztwór nasycony'),
    (300, 150, 'Punkt pod krzywą', 'roztwór nienasycony')))


# ---------- VSEPR ----------
def czast(i, cx, cy, ligandy, wolne=(), klin=None):
    o = ''.join(f'<path class="l" style="stroke-width:{3 if j != klin else 1.5};{"stroke-dasharray:3 3" if j == klin else ""}" d="M{cx} {cy} L{x} {y}"/>' for j, (x, y) in enumerate(ligandy))
    o += ''.join(f'<ellipse class="w" style="fill:var(--sch-zol-s);stroke:var(--sch-zol)" transform="rotate({a + 90} {pt(cx, cy, 24, a)[0]} {pt(cx, cy, 24, a)[1]})" cx="{pt(cx, cy, 24, a)[0]}" cy="{pt(cx, cy, 24, a)[1]}" rx="7" ry="12"/>' for a in wolne)
    o += ''.join(f'<circle class="w" style="fill:var(--surface)" cx="{x}" cy="{y}" r="9"/>' for x, y in ligandy)
    o += f'<circle class="w" cx="{cx}" cy="{cy}" r="13"/>'
    return z(i, 'fio', o)


_vs = (
    czast(0, 70, 80, [(26, 80), (114, 80)])
    + czast(1, 200, 84, [pt(200, 84, 42, a) for a in (-90, 30, 150)])
    + czast(2, 330, 84, [(330, 40), (296, 108), (366, 108), (340, 116)], klin=3)
    + czast(3, 120, 220, [pt(120, 216, 42, a) for a in (60, 120, 160)], wolne=(-90,))
    + czast(4, 280, 220, [pt(280, 220, 42, a) for a in (38, 142)], wolne=(-60, -120))
)
NOWE['Kształty cząsteczek (VSEPR)'] = dict(svg=_vs, znaczniki=zn(
    (70, 80, 'Liniowa (CO₂)', 'sp, kąt 180°, 2 obszary elektronowe'),
    (200, 84, 'Trójkątna płaska (BF₃)', 'sp², kąt 120°'),
    (330, 84, 'Tetraedryczna (CH₄)', 'sp³, kąt 109,5°'),
    (120, 220, 'Piramida trygonalna (NH₃)', 'sp³ z 1 wolną parą, kąt ok. 107°'),
    (280, 220, 'Kątowa (H₂O)', 'sp³ z 2 wolnymi parami, kąt ok. 104,5°')))

# ---------- diagram fazowy ----------
_df = (
    osie('temperatura', 'ciśnienie')
    + z(2, 'nie', '<path class="l" style="stroke-width:3" d="M60 250 C140 240 170 220 190 190"/>')
    + z(3, 'zie', '<path class="l" style="stroke-width:3" d="M190 190 L214 36"/>')
    + z(4, 'cze', '<path class="l" style="stroke-width:3" d="M190 190 C240 150 290 112 330 80"/>')
    + z(0, 'neu', kropka(190, 190, 'neu'))
    + z(1, 'neu', kropka(330, 80, 'neu'))
    + tekst(110, 130, 'ciało stałe', 'tx-m') + tekst(282, 56, 'ciecz', 'tx-m') + tekst(300, 214, 'gaz', 'tx-m')
)
NOWE['Diagram fazowy'] = dict(svg=_df, znaczniki=zn(
    (190, 190, 'Punkt potrójny', 'współistnieją wszystkie trzy fazy'),
    (330, 80, 'Punkt krytyczny', 'powyżej niego nie da się odróżnić cieczy od gazu'),
    (*bez((60, 250), (140, 240), (170, 220), (190, 190), .4), 'Krzywa sublimacji', 'równowaga ciało stałe ⇄ gaz'),
    (204, 100, 'Krzywa topnienia', 'równowaga ciało stałe ⇄ ciecz'),
    (*bez((190, 190), (240, 150), (290, 112), (330, 80), .5), 'Krzywa wrzenia', 'równowaga ciecz ⇄ gaz')))

# ---------- krzywa ogrzewania ----------
_og = (
    osie('czas', 'temperatura')
    + k('neu', '<path class="l" style="stroke-width:1;stroke-dasharray:4 4;opacity:.6" d="M50 200 L384 200 M50 100 L384 100"/>')
    + tekst(44, 205, '0°C', 'tx-m', 'end') + tekst(44, 105, '100°C', 'tx-m', 'end')
    + z(0, 'nie', '<path class="l" style="stroke-width:3" d="M60 250 L100 200"/>')
    + z(1, 'zie', '<path class="l" style="stroke-width:4" d="M100 200 L150 200"/>')
    + z(2, 'cze', '<path class="l" style="stroke-width:3" d="M150 200 L220 100"/>')
    + z(3, 'zie', '<path class="l" style="stroke-width:4" d="M220 100 L330 100"/>')
    + z(4, 'fio', '<path class="l" style="stroke-width:3" d="M330 100 L370 56"/>')
)
NOWE['Krzywa ogrzewania wody'] = dict(svg=_og, znaczniki=zn(
    (80, 225, 'Ogrzewanie lodu', 'rośnie temperatura ciała stałego'),
    (125, 200, 'Topnienie', 'temperatura stała — energia idzie na zrywanie sieci'),
    (185, 150, 'Ogrzewanie wody', 'rośnie temperatura cieczy'),
    (275, 100, 'Wrzenie', 'temperatura stała — dłuższy odcinek niż topnienie'),
    (350, 78, 'Ogrzewanie pary', 'rośnie temperatura gazu')))
