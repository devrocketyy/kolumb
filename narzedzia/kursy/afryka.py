#!/usr/bin/env python3
"""IndexLab Kursy — składa treści kursu OZA (Olimpiada Znajomości Afryki) z plików modułów NN.json.

  python3 -I narzedzia/kursy/afryka.py <folder z 01.json … 23.json> <folder wyjściowy POZA repozytorium>

Każdy NN.json to gotowy wiersz {plik, kurs, dane, demo} (fiszki + pytania ABCD z 3 odpowiedziami).
Wynik: <folder>/kurs_tresci.json — wgrywa go narzedzia/kursy/wgraj-kurs.mjs.
Repozytorium jest publiczne: wynik NIE może trafić do repo (skrypt odmawia zapisu wewnątrz repo).
"""
import json, os, re, sys

KURS = 'afryka'
DEMO_MODULY = {1}                 # darmowa próbka: moduł 1 (fiszki i pytania) + Moduł 0 (PDF)
ETAP_I = '2026-12-01'             # orientacyjnie — popraw według harmonogramu organizatora
WSZYSTKIE_KURSY = ['owopc.json', 'afryka.json']   # wspólny index.json (taki sam w owopc.py)

src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
repo = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if out == repo or out.startswith(repo + os.sep):
    sys.exit('Folder wyjściowy musi być POZA repozytorium (repo jest publiczne).')

rows, dzialy, ids = [], [], set()
nF = nR = nP = 0
for f in sorted(x for x in os.listdir(src) if re.fullmatch(r'\d{2}\.json', x)):
    r = json.load(open(os.path.join(src, f), encoding='utf8'))
    n = int(f[:2])
    assert r['kurs'] == KURS and r['plik'] == f'{KURS}/{n:02d}.json', f
    d = r['dane']
    for u in d['poddzialy']:
        for x in u.get('fiszki', []) + u.get('pytania', []):
            assert x['id'] not in ids, x['id']; ids.add(x['id'])
        for q in u.get('pytania', []):
            assert 0 <= q['poprawna'] < len(q['odpowiedzi']) and len(set(q['odpowiedzi'])) == len(q['odpowiedzi']), q['id']
        nF += len(u.get('fiszki', [])); nR += sum(1 for x in u.get('fiszki', []) if x.get('rdzen')); nP += len(u.get('pytania', []))
    rows.append({'plik': r['plik'], 'kurs': KURS, 'dane': d, 'demo': n in DEMO_MODULY})
    dzialy.append({'id': d['id'], 'nazwa': d['nazwa'], 'plik': r['plik'],
                   'zarys': {'nazwa': d['nazwa'], 'poddzialy': [{'id': u['id'], 'nazwa': u['nazwa'],
                             'liczbaFiszek': len(u.get('fiszki', [])), 'liczbaPytan': len(u.get('pytania', []))} for u in d['poddzialy']]}})

pdf = lambda nazwa, plik, demo=False, opis='': {'nazwa': nazwa, 'plik': f'{KURS}/{plik}', 'demo': demo, **({'opis': opis} if opis else {})}
moduly = [
    {'nazwa': 'Zacznij tutaj', 'pliki': [pdf('Moduł 0 — jak korzystać z kursu', 'moduly/00.pdf', True, 'Jak działa olimpiada, lektury, plan nauki')]},
    {'nazwa': f'Moduły 1–{len(dzialy)}', 'opis': 'Teoria, pytania po każdym bloku, testy końcowe i ściągi.',
     'pliki': [pdf('Moduł ' + x['nazwa'], f"moduly/{int(x['id'][-2:]):02d}.pdf") for x in dzialy]},
]
rows.append({'plik': f'{KURS}.json', 'kurs': KURS, 'demo': True, 'dane': {
    'id': KURS, 'nazwa': 'Afryka (OZA)', 'skrot': 'OZA', 'ikona': '🌍',
    'opis': 'Olimpiada Znajomości Afryki — kurs IndexLab', 'egzamin': ETAP_I, 'dzialy': dzialy, 'moduly': moduly}})
rows.append({'plik': 'index.json', 'kurs': 'wspolne', 'demo': True, 'dane': {'przedmioty': WSZYSTKIE_KURSY}})

os.makedirs(out, exist_ok=True)
json.dump(rows, open(os.path.join(out, 'kurs_tresci.json'), 'w', encoding='utf8'), ensure_ascii=False)
print(f'{len(dzialy)} modułów, {nF} fiszek ({nR} ★), {nP} pytań, {len(rows)} plików → {out}/kurs_tresci.json')
