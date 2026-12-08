import math
from styl_schematow import g, strzalka, tekst


def fotosynteza_svg():
    o = g('zie', '<ellipse class="w" cx="200" cy="160" rx="172" ry="104"/>',
          '<ellipse class="l" cx="200" cy="160" rx="165" ry="97" style="stroke-width:1.4"/>')
    # dwa grana połączone lamellami
    gr = ''
    for x0 in (66, 118):
        for k in range(6):
            gr += f'<rect class="p" x="{x0}" y="{122 + k * 13}" width="38" height="9" rx="4.5"/>'
    gr += ''.join(f'<line class="l" x1="104" y1="{y}" x2="118" y2="{y}" style="stroke-width:2"/>' for y in (139, 165, 191))
    o += g('zie', gr)
    o += tekst(122, 222, 'tylakoidy', 'tx-m') + tekst(122, 238, 'faza jasna', 'tx-b')
    # cykl Calvina: okrąg ze strzałką
    a0, a1 = math.radians(-70), math.radians(235)
    r, cx, cy = 40, 282, 162
    pts = [(round(cx + r * math.cos(a0 + (a1 - a0) * t / 20), 1), round(cy + r * math.sin(a0 + (a1 - a0) * t / 20), 1)) for t in range(21)]
    o += strzalka(pts, 'pom', 3)
    o += tekst(cx, cy - 2, 'cykl', 'tx-b') + tekst(cx, cy + 15, 'Calvina', 'tx-b')
    o += tekst(250, 240, 'stroma', 'tx-m')
    # wymiana między fazami
    o += strzalka([(162, 134), (232, 134)], 'neu') + tekst(197, 124, 'ATP, NADPH')
    o += strzalka([(232, 190), (162, 190)], 'neu') + tekst(197, 210, 'ADP, NADP⁺')
    # wejścia i wyjścia
    o += strzalka([(40, 34), (78, 112)], 'zol', 2.6) + strzalka([(66, 30), (96, 112)], 'zol', 2.6) + tekst(14, 22, 'światło', 'tx-b', 'start')
    o += strzalka([(152, 30), (130, 112)], 'nie') + tekst(158, 26, 'H₂O', 'tx-b', 'start')
    o += strzalka([(70, 206), (44, 278)], 'nie') + tekst(54, 293, 'O₂', 'tx-b', 'start')
    o += strzalka([(328, 30), (300, 114)], 'neu') + tekst(334, 26, 'CO₂', 'tx-b', 'start')
    o += strzalka([(312, 200), (338, 278)], 'pom') + tekst(334, 293, 'glukoza', 'tx-b', 'end')
    return o


def krwiobieg_svg():
    o = ''
    # gradient naczyń włosowatych (id unikalne, na stronie jest jeden schemat)
    o += ('<defs><linearGradient id="kw-pl"><stop offset="0" style="stop-color:var(--sch-nie)"/><stop offset="1" style="stop-color:var(--sch-cze)"/></linearGradient>'
          '<linearGradient id="kw-ci"><stop offset="0" style="stop-color:var(--sch-nie)"/><stop offset="1" style="stop-color:var(--sch-cze)"/></linearGradient></defs>')

    def siec(y, grad):
        d = ''.join(f'<path class="kap" style="stroke:url(#{grad})" d="M125 {y + dy} ' + ' '.join(f'q9 {(-1) ** k * 7} 18.75 0' for k in range(8)) + '"/>' for dy in (0, 26))
        return g('neu', f'<rect class="c" x="118" y="{y - 12}" width="164" height="50" rx="14" style="stroke:var(--border-2);stroke-width:1.2"/>') + d
    o += siec(24, 'kw-pl') + tekst(200, 42, 'płuca', 'tx-b')
    o += siec(244, 'kw-ci') + tekst(200, 262, 'narządy ciała', 'tx-b')
    # serce: prawa połowa (z lewej strony rysunku) odtlenowana, lewa natleniona
    o += g('nie', '<rect class="w" x="150" y="112" width="48" height="38" rx="8"/><rect class="w" x="150" y="154" width="48" height="44" rx="8"/>')
    o += g('cze', '<rect class="w" x="202" y="112" width="48" height="38" rx="8"/><rect class="w" x="202" y="154" width="48" height="44" rx="8"/>')
    o += tekst(174, 136, 'PP', 'tx-b') + tekst(174, 181, 'PK', 'tx-b') + tekst(226, 136, 'LP', 'tx-b') + tekst(226, 181, 'LK', 'tx-b')
    # naczynia
    o += strzalka([(118, 262), (70, 262), (70, 131), (148, 131)], 'nie', 3, flow=True)           # żyły główne
    o += strzalka([(150, 178), (100, 178), (100, 36), (123, 36)], 'nie', 3, halo=True, flow=True)  # pień płucny
    o += strzalka([(282, 36), (304, 36), (304, 131), (252, 131)], 'cze', 3, flow=True)          # żyły płucne
    o += strzalka([(250, 178), (334, 178), (334, 262), (284, 262)], 'cze', 3, flow=True)         # aorta
    o += tekst(108, 96, 'pień płucny', 'tx', 'start') + tekst(296, 96, 'żyły płucne', 'tx', 'end')
    o += tekst(78, 222, 'żyły główne', 'tx', 'start') + tekst(326, 222, 'aorta', 'tx', 'end')
    o += tekst(12, 292, '■', 'tx k-nie-t', 'start') + tekst(26, 292, 'odtlenowana', 'tx-m', 'start')
    o += tekst(300, 292, '■', 'tx k-cze-t', 'start') + tekst(314, 292, 'natleniona', 'tx-m', 'start')
    return o


def _rura(kolor, d, w=20, z=None):
    """Naczynie krwionośne: kontur, wypełnienie i animowany przepływ (kierunek = kierunek ścieżki)."""
    attr = f' data-z="{z}"' if z is not None else ''
    return (f'<g class="k-{kolor}"{attr}><path class="l" style="stroke-width:{w}" d="{d}"/><path class="l" style="stroke:var(--kk);stroke-width:{w - 6}" d="{d}"/>'
            f'<path class="flow" d="{d}"/></g>')


def serce_svg():
    # data-z = numer znacznika (od 0): struktura podświetla się w całości i jest celem w trybie „Wskaż”
    o = _rura('cze', 'M228 160 C226 80 236 42 270 28 C302 16 332 28 338 56', z=4)                  # aorta
    o += _rura('nie', 'M78 6 L78 104', z=6)                                                         # żyła główna górna
    o += f'<g data-z="7">{_rura("cze", "M394 110 L330 116", 14)}{_rura("cze", "M394 142 L330 140", 14)}</g>'  # żyły płucne
    o += g('neu', '<path class="w" style="fill:var(--sch-neu-s)" d="M48 160 C40 110 60 84 100 84 L300 84 C340 84 360 110 352 160 C348 240 262 288 200 292 C138 288 52 240 48 160 Z"/>')
    o += f'<g class="k-neu" data-z="10"><path class="w" style="fill:var(--sch-neu-s)" d="M190 178 L228 186 L228 262 C214 272 204 282 200 290 C196 280 192 270 190 262 Z"/></g>'
    o += f'<g class="k-nie" data-z="0"><rect class="w" x="62" y="96" width="118" height="60" rx="22"/></g>'
    o += f'<g class="k-nie" data-z="1"><path class="w" d="M66 176 L188 176 L188 262 C130 252 72 222 66 176 Z"/></g>'
    o += f'<g class="k-cze" data-z="2"><rect class="w" x="220" y="96" width="118" height="60" rx="22"/></g>'
    o += f'<g class="k-cze" data-z="3"><path class="w" d="M230 184 L324 184 C320 226 272 254 230 262 Z"/></g>'
    o += '<g class="k-neu" data-z="8"><path class="l" style="stroke-width:3.4" d="M96 156 L114 178 M154 156 L136 178"/><rect x="90" y="152" width="70" height="30" style="fill:transparent"/></g>'
    o += '<g class="k-neu" data-z="9"><path class="l" style="stroke-width:3.4" d="M256 156 L272 180 M318 156 L300 180"/><rect x="250" y="152" width="74" height="30" style="fill:transparent"/></g>'
    o += _rura('nie', 'M196 172 C196 110 192 72 160 48 L136 38', z=5)                                # pień płucny (z przodu)
    return o
