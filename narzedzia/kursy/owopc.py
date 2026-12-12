#!/usr/bin/env python3
"""IndexLab Kursy — buduje treści kursu OWoPC z dotychczasowej aplikacji fiszek (fiszki-netlify/.../prawa-czlowieka/index.html).

  python3 -I narzedzia/kursy/owopc.py <ścieżka do index.html z Dysku> <folder wyjściowy POZA repozytorium>

Wynik: <folder>/kurs_tresci.json — wiersze tabeli kurs_tresci (plik, kurs, dane, demo). Wgrywa je narzedzia/kursy/wgraj-kurs.mjs.
Repozytorium jest publiczne: wynik NIE może trafić do repo (skrypt odmawia zapisu wewnątrz repo).
"""
import json, re, sys, os

KURS = 'owopc'
DEMO_TEMATY = {1}                 # darmowa próbka: temat 1 (fiszki) + Moduł 0 i arkusz szkolny 1 (PDF)
ETAP_SZKOLNY = '2027-11-04'       # orientacyjnie (XV edycja) — popraw, gdy organizator ogłosi harmonogram

src, out = sys.argv[1], os.path.abspath(sys.argv[2])
repo = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if out == repo or out.startswith(repo + os.sep):
    sys.exit('Folder wyjściowy musi być POZA repozytorium (repo jest publiczne).')

h = open(src, encoding='utf8').read()
TOPICS = json.loads(re.search(r'const TOPICS=(\[.*?\]);\n', h).group(1))
CARDS = json.loads(re.search(r'const CARDS=(\[.*?\]);\n', h).group(1))

rows = []
def add(plik, dane, demo): rows.append({'plik': plik, 'kurs': KURS, 'dane': dane, 'demo': demo})

dzialy, ids = [], set()
for t in TOPICS:
    n = t['n']
    pod = []
    for b, bn in t['blocks'].items():
        fiszki = []
        for c in CARDS:
            if c['t'] != n or c['b'] != b: continue
            fid = f"owopc-{c['id']}"
            assert fid not in ids, fid; ids.add(fid)
            fiszki.append({'id': fid, 'przod': c['q'], 'tyl': c['a'], 'rdzen': bool(c.get('s')),
                           'zrodlo': f"Kurs OWoPC, moduł {n}{' · ★ rdzeń na etap szkolny' if c.get('s') else ''}"})
        if fiszki: pod.append({'id': f'owopc-{n:02d}-{b}', 'nazwa': bn, 'fiszki': fiszki})
    plik = f'owopc/{n:02d}.json'
    d = {'id': f'owopc-{n:02d}', 'nazwa': f"{n}. {t['name']}", 'poddzialy': pod}
    add(plik, d, n in DEMO_TEMATY)
    dzialy.append({'id': d['id'], 'nazwa': d['nazwa'], 'plik': plik,
                   'zarys': {'nazwa': d['nazwa'], 'poddzialy': [{'id': u['id'], 'nazwa': u['nazwa'], 'liczbaFiszek': len(u['fiszki'])} for u in pod]}})
assert len(ids) == len(CARDS), (len(ids), len(CARDS))

pdf = lambda nazwa, plik, demo=False, opis='': {'nazwa': nazwa, 'plik': f'{KURS}/{plik}', 'demo': demo, **({'opis': opis} if opis else {})}
moduly = [
    {'nazwa': 'Zacznij tutaj', 'pliki': [pdf('Moduł 0 — kompendium olimpijczyka', 'moduly/00.pdf', True, 'Jak działa olimpiada, plany nauki, techniki pamięci')]},
    {'nazwa': 'Moduły 1–19', 'opis': 'Teoria, pytania po każdym bloku, testy końcowe i ściągi.',
     'pliki': [pdf(f"Moduł {t['n']}. {t['name']}", f"moduly/{t['n']:02d}.pdf") for t in TOPICS]},
    {'nazwa': 'Arkusze próbne — etap szkolny', 'opis': '40–42 zadania zamknięte, 75 minut.',
     'pliki': [pdf(f'Arkusz szkolny {i}', f'arkusze/szkolny-{i}.pdf', i == 1) for i in range(1, 5)] + [pdf('Odpowiedzi do arkuszy szkolnych', 'arkusze/szkolne-odpowiedzi.pdf')]},
    {'nazwa': 'Arkusze próbne — etap okręgowy', 'opis': '21 zadań, 94 pkt, 120 minut.',
     'pliki': [pdf(f'Arkusz okręgowy {i}', f'arkusze/okregowy-{i}.pdf') for i in range(1, 5)] + [pdf('Odpowiedzi do arkuszy okręgowych', 'arkusze/okregowe-odpowiedzi.pdf')]},
]
add(f'{KURS}.json', {'id': KURS, 'nazwa': 'Prawa człowieka (OWoPC)', 'skrot': 'OWoPC', 'ikona': '⚖️',
                     'opis': 'Olimpiada Wiedzy o Prawach Człowieka w Świecie Współczesnym — XV edycja 2027/28',
                     'egzamin': ETAP_SZKOLNY, 'dzialy': dzialy, 'moduly': moduly}, True)
rows.append({'plik': 'index.json', 'kurs': 'wspolne', 'demo': True, 'dane': {'przedmioty': ['owopc.json', 'afryka.json']}})  # wspólny dla kursów (jak w afryka.py)

os.makedirs(out, exist_ok=True)
json.dump(rows, open(os.path.join(out, 'kurs_tresci.json'), 'w', encoding='utf8'), ensure_ascii=False)
print(f'{len(TOPICS)} tematów, {len(CARDS)} fiszek ({sum(1 for c in CARDS if c.get("s"))} ★), {len(rows)} plików → {out}/kurs_tresci.json')
for r in rows: print(('DEMO   ' if r['demo'] else 'premium'), r['plik'])
