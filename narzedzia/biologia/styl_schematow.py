# Wspólny styl schematów IndexLab (v2). Kolory wyłącznie przez klasy -> tokeny CSS (css/style.css, sekcja „schematy v2”),
# więc ten sam SVG działa w jasnym i ciemnym motywie.
# Grupa koloru: <g class="k-zie|k-cze|k-nie|k-pom|k-fio|k-zol|k-neu"> ustawia --k (kontur) i --kk (wypełnienie).
# Kształty w grupie: w — wypełnione, l — sama linia, p — pełny kolor, c — cytoplazma/tło, m — błona (gruba linia).
# Tekst: tx (podpis, 14 px w viewBox 400 = ok. 11 px na telefonie 360 px), tx-b (pogrubiony), tx-m (wyciszony).
import math


def g(kolor, *el):
    return f'<g class="k-{kolor}">' + ''.join(el) + '</g>'


def strzalka(pts, kolor='neu', gr=2.2, halo=False, flow=False):
    """Łamana przez punkty pts z grotem na końcu. halo=True — podkład w kolorze tła (przy skrzyżowaniach)."""
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    L, W = 9, 5
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    head = (f'{x2:.1f},{y2:.1f} {bx - W * math.sin(a):.1f},{by + W * math.cos(a):.1f} '
            f'{bx + W * math.sin(a):.1f},{by - W * math.cos(a):.1f}')
    # linia kończy się u nasady grota, żeby grot był ostry
    d_line = 'M' + ' L'.join(f'{x} {y}' for x, y in pts[:-1]) + f' L{bx:.1f} {by:.1f}'
    out = f'<path class="halo" d="{d}"/>' if halo else ''
    out += f'<path class="l" style="stroke-width:{gr}" d="{d_line}"/><polygon class="p" points="{head}"/>'
    if flow:
        out += f'<path class="flow thin" d="{d_line}"/>'
    return g(kolor, out)


def tekst(x, y, s, kl='tx', anchor='middle'):
    return f'<text class="{kl}" x="{x}" y="{y}" text-anchor="{anchor}">{s}</text>'
