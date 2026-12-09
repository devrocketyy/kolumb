#!/usr/bin/env python3
"""Dopisuje nowe rysunki z diagramy_nowe.py do JSON-ów biologii (lub podmienia, gdy tytuł już jest)."""
import glob, hashlib, json, os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
NOWE = runpy.run_path(os.path.join(D, 'diagramy_nowe.py'))['NOWE_RYS']
for f in sorted(glob.glob(os.path.join(D, '..', '..', 'przedmioty', 'biologia', '*.json'))):
    d = json.load(open(f)); zm = False
    if not isinstance(d, dict):
        continue
    for p in d.get('poddzialy', []):
        for x in [x for x in NOWE if x['uid'] == p['id']]:
            y = dict(id='s' + hashlib.sha1(x['tytul'].strip().lower().encode()).hexdigest()[:8], typ='rysunek', tytul=x['tytul'], opis=x['opis'], uwaga=x['uwaga'],
                     svg=' '.join(x['svg'].split()), viewBox=x['viewBox'],
                     znaczniki=[{'x': m[0], 'y': m[1], 'lx': m[2], 'ly': m[3], 'n': m[4], 'd': m[5]} for m in x['znaczniki']])
            L = p.setdefault('schematy', [])
            i = next((j for j, s in enumerate(L) if s['tytul'] == x['tytul']), None)
            if i is None:
                L.insert(sum(s['typ'] == 'rysunek' for s in L), y)
            else:
                L[i] = y
            zm = True
    if zm:
        with open(f, 'w') as h:
            h.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
print(len(NOWE), 'rysunków')
